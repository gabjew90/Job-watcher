"""Coverage fixes from the Dec 2026 audit: product-leadership titles at
watched employers are never dropped on the title alone, whole-word domain
terms, and the stretch seniority policy. All gated by config keys that only
Job-watcher sets, so a board without them behaves as before.

Run: python -m pytest -q tests
"""
import json
import string
from pathlib import Path

import pytest

from src import filters, screen, triage
from src.models import Job

LIVE = json.loads(Path("config.json").read_text())


def job(title, company="Acme", description="", source="greenhouse"):
    return Job(title=title, company=company, location="US",
               url=f"https://x/{company}/{title}", source=source, description=description)


@pytest.fixture
def memory(tmp_path, monkeypatch):
    monkeypatch.setattr(screen, "FILE", tmp_path / "screened_out.json")


# Real titles from state/screened_out.json and the Workday cache, Dec 2026.
LEADERSHIP = [
    "Global Product Line Manager - Modular",
    "Global Product Line Manager - AI Pods",
    "3 Phase UPS Product Line Manager",
    "Director, Product Line Management -  Medium Voltage Switchgear and Assemblies",
    "Sr. Manager, Product Management (Chillers)",
    "VP Global Product & Marketing, Data Center (DIT)",
    "Vice President, BESS Business (North America)",
    "Product Management Leader, Data Center",
    "Global Solution Product Manager - Direct Current",
    "Head of Commercial Products",
    "Business Unit Leader",
    "Global Portfolio Leader",
    "Director, Advanced Technology Commercialization",
    "Product Director",
    "VP of Product",
    "General Manager, Energy Portfolio Management (EPM) Business Line",
    # Energy-strategy roles at AI factories, dropped by the title screen
    # as engineering ICs (NVIDIA JR2028854 and JR2031272, Dec 2026).
    "DSX Energy Engineer",
    "DSX Delivery Energy Engineer",
    "Data Center Energy Lead, EMEA",
]
NOT_LEADERSHIP = [
    "Head of Product Marketing",
    "Associate Portfolio Manager",
    "Senior Product Manager, Mobile Payments",
    "Staff Product Manager, Storage",
    "Production Scheduler",
    "Vice President, Business Development",
    "Engineering Manager, Product Development Engineering",
    "Product Marketing Analyst",
    "Chief Engineer, MV Switchgear",   # a domain-term pass instead (below)
    "Energy Engineer MA (Hybrid Schedule)",   # utility efficiency IC role
    "Building Energy Engineer",
]


@pytest.mark.parametrize("title", LEADERSHIP)
def test_leadership_titles_match_the_live_pattern(title):
    assert filters.leadership_title(title, LIVE)


@pytest.mark.parametrize("title", NOT_LEADERSHIP)
def test_other_titles_do_not(title):
    assert not filters.leadership_title(title, LIVE)


def test_no_pattern_means_no_protection():
    assert not filters.leadership_title("Global Product Line Manager - Modular", {})


def test_whole_word_terms():
    terms = ["UPS", "MV", "switchgear", "transformer"]
    assert filters.has_term("3 Phase UPS Product Line Manager", terms)
    assert filters.has_term("Chief Engineer, MV Switchgear", terms)
    assert filters.has_term("Controls Engineer, Transformers", terms)
    for title in ("Product Groups Lead", "Start-ups Advisor", "MVP Program Manager",
                  "Ups and downs", "Switchgearing"):
        assert not filters.has_term(title, terms), title


def test_benchmark_misses_now_pass_the_keyword_filter():
    """Titles the audit found lost to the keyword filter or the screen."""
    for title, company, desc in [
        ("Chief Engineer, MV Switchgear", "Fluidstack", ""),
        ("3 Phase UPS Product Line Manager", "Eaton", ""),
        ("Global Product Line Manager - Modular", "Axiom Solutions International",
         "modular power pods and medium voltage switchgear for AI data centers"),
        ("Staff Product Manager", "Tesla", "Powercore solid-state transformer, 800 VDC"),
        ("Product Director", "NewCo", "grid-to-chip power for AI factories"),
    ]:
        assert filters.apply_filters([job(title, company, desc)], LIVE), title


def test_negative_controls_still_fail_the_keyword_filter():
    for title, desc in [
        ("Senior Product Manager, Mobile Payments", "fintech checkout app"),
        ("Director of Marketing", "consumer goods brand"),
        ("Product Groups Lead", "ups and downs of retail"),
        ("Machine Learning Engineer", "transformer models and attention"),
    ]:
        assert not filters.apply_filters([job(title, description=desc)], LIVE), title


def test_new_terms_change_nothing_without_the_config_keys():
    plain = {k: v for k, v in LIVE.items()
             if k not in ("title_terms", "description_terms", "leadership_title_pattern")}
    assert not filters.apply_filters([job("Chief Engineer, MV Switchgear")], plain)


def cfg(**extra):
    return {"title_exclusions": [], "priority_topics": [], "title_keywords": ["power"],
            "description_keywords": [], "rescue_title_keywords": ["director"],
            "leadership_title_pattern": LIVE["leadership_title_pattern"],
            "indeed_company_watch": ["Eaton"],
            "workday_boards": [{"company": "Flex (Anord Mardix)"}], **extra}


def test_protected_keyword_pass_skips_the_screen_and_a_remembered_drop(memory, monkeypatch):
    role = job("Director, Product Line Management - Power", "Flex (Anord Mardix)")
    screen.save({role.job_id: "2099-01-01 | dropped"})
    monkeypatch.setattr(screen, "judge", lambda jobs: {j.job_id: False for j in jobs})
    kept, _, stats = screen.apply([role], [role], {}, cfg())
    assert kept == [role] and stats["held"] == 0


def test_protected_keyword_reject_goes_to_the_scorer_unjudged(memory, monkeypatch):
    """Eaton's "3 Phase UPS Product Line Manager" (dropped 2026-12-12)."""
    role = job("3 Phase UPS Product Line Manager", "Eaton")
    screen.save({role.job_id: "2099-01-01 | dropped"})
    asked = []
    monkeypatch.setattr(screen, "judge", lambda jobs: asked.extend(jobs) or {})
    kept, _, stats = screen.apply([role], [], {}, cfg())
    assert kept == [role] and not asked and stats["protected"] == 1


def test_leadership_title_at_an_unwatched_employer_is_still_judged(memory, monkeypatch):
    role = job("Global Product Line Manager", "Unknown Corp")
    monkeypatch.setattr(screen, "judge", lambda jobs: {j.job_id: False for j in jobs})
    kept, rejected, stats = screen.apply([role], [], {}, cfg())
    assert kept == [] and rejected == [role] and stats["protected"] == 0


def test_promotions_per_run_are_capped_targets_first(memory, monkeypatch):
    monkeypatch.setattr(screen, "MAX_PROMOTED_PER_RUN", 2)
    monkeypatch.setattr(screen, "judge", lambda jobs: {})
    others = [job(f"VP of Product {n}", "Eaton") for n in range(3)]
    target = job("VP of Product", "Flex (Anord Mardix)")
    kept, _, stats = screen.apply(others + [target], [], {}, cfg(target_employers=["Flex"]))
    assert stats["protected"] == 2 and kept[0] == target


def test_stretch_policy_is_off_by_default_and_changes_the_prompt(monkeypatch):
    monkeypatch.setattr(triage, "STRETCH", False)
    default_fp = triage.scoring_fingerprint("fb")["policy"]
    assert triage._seniority() == triage.SENIORITY_DEFAULT
    monkeypatch.setattr(triage, "STRETCH", True)
    assert "ONLY when the role is below" in triage._seniority()
    assert triage.scoring_fingerprint("fb")["policy"] != default_fp


def test_stretch_prompt_reaches_the_model(monkeypatch):
    monkeypatch.setattr(triage, "STRETCH", True)
    fields = {f for _, f, _, _ in string.Formatter().parse(triage.SCORE_PROMPT) if f}
    assert "seniority" in fields
    prompt = triage.SCORE_PROMPT.format(**{f: "" for f in fields} | {"seniority": triage._seniority()})
    assert "Stretch:" in prompt and "below (or far above)" not in prompt


@pytest.mark.parametrize("title", [
    "Associate Director, Product Line Management",
    "Assistant Vice President, Product Management",
])
def test_senior_associate_and_assistant_titles_stay_protected(title):
    assert filters.leadership_title(title, LIVE)


@pytest.mark.parametrize("title", [
    "Mission Director, Starlink Aviation - Business Jet",
    "Director of Product Finance",
    "Strategic Finance, Product & Commercialization",
    "Product Line Leader, Global Procurement",
    "Projects EHS Portfolio Leader",
    "Director, Credit Business Strategy",
])
def test_off_function_titles_found_in_review_are_not_protected(title):
    assert not filters.leadership_title(title, LIVE)


def test_a_term_only_pass_at_a_target_is_screened_unless_the_title_leads(memory, monkeypatch):
    """Code review, 2026-12-19: the term lists must not let every target
    posting that names a switchgear or an inverter skip the screen."""
    c = cfg(target_employers=["Tesla", "Fluidstack"], title_terms=["inverter", "MV", "switchgear"],
            rescue_title_keywords=["chief engineer"])
    line = job("Manufacturing Engineer, Inverter Soldering", "Tesla")
    chief = job("Chief Engineer, MV Switchgear", "Fluidstack")
    kept_in = filters.apply_filters([line, chief], c)
    assert kept_in == [line, chief]
    monkeypatch.setattr(screen, "judge", lambda jobs: {j.job_id: False for j in jobs})
    kept, rejected, _ = screen.apply([line, chief], kept_in, {}, c)
    assert kept == [chief] and rejected == [line]


def test_generic_rescue_words_do_not_shield_a_term_only_pass(memory, monkeypatch):
    """Review pass 2: "principal" or "development" in a title is not enough."""
    c = cfg(target_employers=["Amazon", "Microsoft"], title_terms=["transformer"],
            rescue_title_keywords=["principal", "development"])
    roles = [job("Software Development Engineer, Transformer Inference", "Amazon"),
             job("Principal Applied Scientist, Transformer Models", "Microsoft")]
    monkeypatch.setattr(screen, "judge", lambda jobs: {j.job_id: False for j in jobs})
    kept, rejected, _ = screen.apply(roles, filters.apply_filters(roles, c), {}, c)
    assert kept == [] and rejected == roles


# Real NVIDIA postings, Dec 2026: the screen dropped both energy roles on
# their "Engineer" titles; scored, they banded top.
DSX = ("DSX Delivery Energy Engineer",
       "Turn each AI factory into a flexible grid asset that adjusts its demand "
       "when the grid is under strain; set BESS contracting strategy.")
PARTNER = ("Global Energy Partner Ecosystem Manager",
           "Work with utilities to bring power to AI factories without straining the electric grid.")
CHIP = ("GPU Power Architect", "Reduce data center power consumption of our GPUs; the GRID vGPU stack.")
ASIC = ("ASIC Physical Design Engineer", "Own the on-chip power grid and power distribution network.")


def nvidia(title, desc):
    return job(title, "NVIDIA", desc, source="eightfold")


@pytest.mark.parametrize("title,desc", [DSX, PARTNER,
                         ("Datacenter Power Systems Modeling Engineer", "Model datacenter power systems end to end.")])
def test_live_nvidia_rule_protects_data_center_energy_and_grid_work(title, desc):
    assert screen.described(nvidia(title, desc), LIVE)


@pytest.mark.parametrize("title,desc", [CHIP, ASIC, ("Senior Firmware Engineer", "")])
def test_live_nvidia_rule_leaves_chip_power_and_bare_titles_to_the_screen(title, desc):
    assert not screen.described(nvidia(title, desc), LIVE)


def test_the_rule_names_its_employer_and_is_off_when_unset():
    title, desc = DSX
    assert not screen.described(job(title, "Microsoft", desc), LIVE)
    assert not screen.described(nvidia(title, desc), {})


def test_described_keyword_pass_skips_the_screen_and_a_remembered_drop(memory, monkeypatch):
    role, chip = nvidia(*DSX), nvidia(*CHIP)
    c = cfg(description_protected=LIVE["description_protected"])
    v = screen.verdict_version(c)
    screen.save({role.job_id: f"2099-01-01 | v:{v} | dropped", chip.job_id: f"2099-01-01 | v:{v} | dropped"})
    asked = []
    monkeypatch.setattr(screen, "judge", lambda jobs: asked.extend(jobs) or {})
    kept, _, stats = screen.apply([role, chip], [role, chip], {}, c)
    assert kept == [role] and stats["held"] == 1 and not asked


def test_workday_copies_are_not_described():
    title, desc = DSX
    assert not screen.described(job(title, "NVIDIA", desc, source="workday"), LIVE)


def test_described_keyword_reject_goes_to_the_scorer_unjudged(memory, monkeypatch):
    role = nvidia("Senior Engineer, DSX", "Work with grid operators so each AI factory flexes.")
    screen.save({role.job_id: "2099-01-01 | dropped"})
    asked = []
    monkeypatch.setattr(screen, "judge", lambda jobs: asked.extend(jobs) or {})
    c = cfg(description_protected=LIVE["description_protected"])
    kept, _, stats = screen.apply([role], [], {}, c)
    assert kept == [role] and not asked and stats["protected"] == 1
