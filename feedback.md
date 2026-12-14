# Job feedback & preferences

<!-- PLACEMENT RULE: this file holds CORRECTIONS from mis-scored postings,
each citing its GitHub issue and shipping an eval case for that issue
(enforced by eval_runner). The durable fit thesis and band definitions
live in profile.md. New entries are written in band vocabulary
(top / strong / possible / weak / misfit), not numeric scores. -->

Free-form notes that steer the daily scoring — this whole file is shown to
the scorer, so explain *why* and it will generalize. Lines starting with
`hide:` also hard-hide matching jobs (substring match on "title @ company",
case-insensitive) — they vanish from the dashboard and never appear in
digests, no LLM involved.

You can also file feedback from your phone: tap "feedback" on any dashboard
row — it opens pre-filled with how the posting was scored. Keep the issue
open while the preference should apply; close it to retire it.

## Active rules

- calibration: judge seniority from the DESCRIBED SCOPE, not the title
  alone. Read the description: owning strategy/programs/regions,
  cross-functional leadership, or executive-facing accountability reads
  senior even under a flat title ("Energy Manager" at Meta/Google/Amazon);
  stated pay ~$180k+ is a corroborating senior signal. Reserve
  seniority_match=false for roles whose described duties are genuinely
  junior, early-career, or trade-level. A flat-titled senior role with
  strong domain fit bands strong or top on its merits.
  (from Meta "Energy Manager, Power Delivery" — $202-273k, excellent
  domain fit, wrongly capped weak by title-based seniority)

hide: Staff Network Production Engineer @ Crusoe
hide: BESS Solutions Engineer @ EnerSys
hide: Underground Transmission Designer @ Westwood
hide: Lead Controls & Firmware Engineer @ Exowatt
hide: Solution Engineer - Structural Design @ Neara

- less-like: hands-on network/IT infrastructure engineering roles (network
  production engineer, site reliability, deployment engineering) — wrong
  field even at energy/datacenter companies. (from issue #19)
- less-like: deep technical design IC roles (transmission line designers,
  CAD/design engineers, protection & controls designers) — too far from
  product/strategy/commercial scope; score below 45. (from issue #21)
- calibration: commercial negotiation-LEAD roles (strategic negotiator,
  deal lead, PPA origination negotiator) should score 55-70, not 85+ —
  my negotiation experience is supporting/technical, not deal-lead.
  (from issue #22, re: Google Data Center Energy Strategic Negotiator)
- calibration: hardware/equipment development or equipment-procurement
  LEAD roles (e.g. power delivery equipment lead) score 55-65 — no direct
  equipment-development experience; product/strategy framing required for
  higher. (from issue #24, re: Anthropic Global Power Delivery Equipment
  Lead)
- more-like: product manager roles centered on BATTERY customer/product
  strategy are top fits (80+) — direct skillset match, even via staffing
  firms. (from issue #26, re: Product Manager – Battery Customer Strategy
  Lead)
- calibration: controls/firmware/embedded engineering and structural
  design engineering roles are out of skillset — below 35 even at
  mission-pure energy companies. (from issues #25, #28)
- calibration: technical interconnection STUDY/consulting roles at
  engineering firms (performing power-system studies, load flow, short
  circuit) should score 50-60 — too deep-technical. Interconnection
  strategy roles at the employers profile.md's HIGH strategy rule names,
  and interconnection product roles, remain high fits; interconnection
  PROGRAM roles follow the program-management rule in profile.md
  (possible). (from issue #23, re: Sargent & Lundy Senior Grid
  Interconnection Consultant)
- calibration: real-estate / site DEVELOPMENT execution leadership — owning
  the land-to-commissioning lifecycle (site selection, entitlements,
  municipal negotiations, construction delivery) at datacenter developers
  or utilities — bands possible, not strong/top. No direct development
  experience (I work alongside developers as a BESS PM). Employer or
  industry fit alone does not lift it; energy/power-strategy roles at the
  same employers remain high fits. (from issues #30, #50, re: Crusoe
  Senior Director, Development; NextEra Project Director - Data Center
  Development)
- calibration: preconstruction / construction-delivery leadership (VP or
  director of preconstruction, construction scheduling, delivery) bands
  weak even at hyperscale datacenter operators — too construction
  focused, whatever the power-feasibility framing. (from issue #51, re:
  Vantage Vice President, Preconstruction)
- calibration: battery/BESS ENGINEERING leadership whose deliverables are
  EMS, controls, or systems engineering bands possible — battery company
  and product-ownership framing are pluses, but the scope is engineering
  I am not expert in. Battery product / commercial strategy leadership
  stays top. (from issue #31, re: SK Battery America ESS - EMS
  Engineering, Director)
- calibration: pure business-development / sales-origination roles
  ("Director of Business Development") band possible at most, even in
  datacenter power — I have never held a BD or sales role. Roles where BD
  is one facet of a product or strategy job are unaffected. (from issue
  #32, re: NextEdge Networks Director of Business Development)
- calibration: "storage" in this profile means ENERGY storage. Data /
  compute storage product roles (block, file, object storage; storage for
  GPU clusters) band weak, even at energy-first AI infrastructure
  companies — an energy-first employer does not make a platform PM role
  energy work; score the role's actual scope. (from issue #52, re: Crusoe
  Staff Product Manager, AI Infrastructure (Storage))
- calibration (confirmed top): product line leadership for BESS or
  DC power at a prefab, modular or EMS supplier selling into AI data
  centers (Flex, Jabil peers, container integrators) is the core thesis,
  band top — strategy, commercialization, business cases and partner
  management for a storage product line, even when the posting leads
  with DC power architecture terms I have not worked in. (from issue
  #98, re: Flex Product Line Director, DC Power and BESS: "perfect fit")
- calibration (confirmed top): a director owning an AI data center
  operator's power infrastructure strategy — utility, transmission and
  regulatory engagement, interconnection and grid access, site power
  planning — is the core thesis, band top, including at Bitcoin-mining
  operators pivoting to AI compute (Bitdeer, Core Scientific, IREN
  peers). (from issue #99, re: Bitdeer Director, Power Infrastructure:
  "great fit")
- calibration (owner: very strong fit): product management for a BESS,
  UPS or power product line at a storage integrator or power-systems
  supplier (ON.energy, Flex, Delta, Vertiv peers) — market assessment,
  requirements, product development process, customer and engineering
  interface — bands top, even when the title says principal or senior
  rather than director and the posting leans engineering. (owner note
  2026-09-10, re: ON.energy Product Management Principal (AI UPS); was
  scored strong)
- calibration (confirmed strong): product line management for a data
  center liquid-cooling product at a thermal vendor (LiquidStack, Submer,
  ZutaCore peers) — strategy, roadmap, PRD-to-launch lifecycle, competitive
  analysis of direct-to-chip cooling for AI data centers — matches product
  management plus the thermal and fluids PE background; band strong. (from
  issue #137, re: LiquidStack Product Line Manager – Liquid Cooling: "nice
  find")
- calibration (owner, 2026-10-01): product management for energy or
  physical AI-infrastructure products at hyperscalers and AI-infrastructure
  companies bands top. "Senior Product Manager, Energy Projects, Google
  Research" (first-of-a-kind energy projects, techno-economics, field
  deployment) and "Group Product Manager - Spark" at Crusoe (a modular
  power and data-center product line) were scored strong and should have
  been top: "very strong fit, should be top 10". Program-manager roles and
  director-of-transmission / interconnection roles were banding top and
  should not: "I don't know why they rank so high." They band possible
  (see profile.md, Score MID). (owner note 2026-10-01)
- calibration (owner: "a little too much interconnection focus"): on a
  power-buying company's real-estate or site team, a manager-level
  power-development role whose day-to-day is utility service requests,
  load letters, substation capacity and interconnection feasibility
  feeding site selection bands strong, one below top. A director owning a
  data center operator's power strategy stays top (issue #99), and
  utility or developer interconnection roles stay possible (profile.md,
  Score MID). (from issue #303, re: Amazon Senior Power Development
  Manager (TIPM), warehouse real-estate power team; was top)
- calibration (owner, 2026-11-26: the Crusoe Spark role is "really good",
  rank these and similar at the top): hardware product management for AI
  data center physical infrastructure bands top. That covers modular,
  prefab or containerized data center modules (Crusoe Spark, Vertiv
  modular, Delta containerization), the integrated power and electrical
  packages built into them (containerized power, skids, e-houses), and
  data center mechanical or electrical infrastructure product roles at
  hyperscalers and AI infrastructure operators, including principal and
  plain "Product Manager" titles. A standalone liquid-cooling product line
  at a thermal vendor stays strong (issue #137), and product roles for a
  single component (pumps, fans, valves) stay strong.
- calibration (owner: "too technical", "I'm not an interconnection
  engineer"; possible, owner 2026-11-29): product leadership for a
  product whose substance is transmission or interconnection engineering
  (for example power-flow modelling or interconnection studies) bands
  possible, even at VP or head-of-product level, the same band as
  transmission and interconnection leadership in profile.md's Score MID.
  I manage power and storage products; I am not a transmission or
  interconnection engineer, and these products need that expertise. This
  narrows two earlier lines, the profile's "product roles for grid or
  transmission products score on the HIGH rules" and the issue #23
  rule's "interconnection product roles remain high fits", for these
  roles only. It does not touch products that generate, store, convert
  or deliver power: microgrid, BESS, UPS, power equipment and data
  center infrastructure product roles keep the bands their own rules
  give. (from issue #204, re: Wood Mackenzie VP, Head of Transmission
  Products; was top)
- calibration (confirmed top; owner 2026-12-14: "good fit, belongs
  higher", flagged twice for each Tesla role): product management for
  power-conversion and medium-voltage hardware bands top. That covers
  medium-voltage transformers and switchgear, industrial power
  electronics (inverters, PCS, rectifiers), solid-state transformers,
  and the power blocks, skids and modular product lines built from
  them, at equipment makers selling into BESS, AI data centers or
  microgrids (Tesla, Delta, Flex and its Axiom spin-off, and peers).
  It holds for senior, staff, technical-product-manager and
  product-line-director titles, and when the posting asks for a
  medium-voltage or power-electronics engineering background: I own
  requirements, roadmap, supplier strategy and commercialization for
  this hardware in BESS today. Among top fits these are the ones I most
  want to see. Roles that design the hardware (electrical, firmware,
  controls engineering) keep the bands the issue #24, #25 and #31 rules
  give, and transmission or interconnection products stay possible
  (issue #204). (from issues #256, #304 and #377, re: Tesla Staff
  Product Manager, Industrial Power Electronics Hardware; Tesla Sr.
  Product Manager, Medium Voltage Hardware; Delta Technical Product
  Manager, Solid-State Transformer Systems Integration)
