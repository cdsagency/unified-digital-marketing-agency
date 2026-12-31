# Aaron Marketing Skills — static source audit
Pinned commit: `8671c172c4c5f3cade0ce1e365effd0e727e5ebd`; bundle 20.2.0. Source: https://github.com/aaron-he-zhu/aaron-marketing-skills. Apache-2.0.

## Scope and evidence
All 970 tracked files were byte-read, hashed, text/heading extracted and classified in inventory.json. All Python files parsed via independent AST extraction (imports, definitions and risk-call indicators); JSON files parsed successfully. 120 skill frontmatters, descriptions and headings independently extracted in skills.json and skill-catalog.md; scripts.json contains static details on all runtime/build/connector paths, including function/class lists for Python. architecture.json is exact system-catalog; scoring-catalog.json is exact framework-catalog with every criterion definition, conditional applicability, weights, veto and benchmark. The inventory covers 413 reference/schema files, 236 eval/test artifacts, 120 skills, 78 runtime/build scripts, 32 connectors, 50 documentation files, 26 configs, 8 commands, 6 memory templates, and one license. This is a systematic complete tracked-file inventory and architectural audit, not a claim of individually manually verifying every line of all 970 files or executing tests on upstream code. No untrusted scripts, hooks, installs, API requests, or CI were executed. No live efficacy or external validity has been demonstrated.

## Recommendation for integration
Use the seven × sixteen skill discipline lifecycle, eight protocol skills and eight typed advisory gates as the **operating model**, preserving exact relative references and source attribution:
- Narrative (trace, architect, land, evaluate): positioning truth/brand language, story bank, messaging systems, measurement and enablement. Distinctive agency foundation.
- SEO/GEO (survey, implement, tune, evaluate): keyword research, content gaps, SERP, quality, schema, technical/site structure, authority, rank, offsite. Keep specialist stronger executable crawlers from other repos as separate evidence providers, not a second competing score.
- Social (explore, craft, host, observe): platform norms, participation, creative, calendar, advocacy, inbox/crisis, social selling, dark social attribution, measurement and share of voice.
- Email (setup, engage, nurture, deliver): list growth/hygiene, authentication/placement, personalization/rendering, lifecycle, newsletter, outreach/experimentation. Never run outreach without explicit authorization.
- Paid (research, orchestrate, activate, scale): search term mining, targeting, feed optimization, campaign/bid testing, conversion signal QA, attribution, budget pacing, fatigue management. No spend changes without approval.
- Influencer (scout, target, activate, report): fit/trust, creator sourcing, contracts/briefs, outreach, creative QA, landing and ROI. Don't purchase, negotiate or contact without authorization.
- Launch (research, assemble, mobilize, prove): tier/window, early access, positioning, message house, pricing packaging, assets, readiness, community/PR, launch day, retro/momentum.
- Protocol registries: entities, creators, claims, consent, launches, channels, narrative; eighth skill is HOT/WARM/COLD memory management. Append-only typed events, projections, propose-only where host cannot authorize mutations.
- `commands/` contains eight entrypoints including /auto, each discipline. Named staff are generated from `references/bot-roster-profiles.json` using bot projection generator rather than eight standalone agent markdown files. Eight roles = chief + seven specialists. `references/system-catalog.json` defines ownership, routing, lifecycle, dependency on L1 strategy, registry and auditor paths. Generated facades/contract indexes must remain tied to upstream version, not silently patched.
- MarketingSkills may be a stronger practical source for CRO and copy, analytics operations, lifecycle/growth tactics where Aaron is broad but less specific. For technical SEO and GEO compare real executable checks and crawler coverage against Claude SEO, Akii and Auriti; use one canonical agency routing name per intent.
- Evals and tests are valuable regression evidence (not run); retain them inside vendor subtree. Preserve source snapshot and all licenses. Do not use release/registry publishing scripts or duplicate generated routing in active repo.

## Setup/compatibility and security
Plain Markdown Tier 1 runs on user-supplied evidence without connectors; no third-party Python package dependency identified via static imports (stdlib plus local imports). Runtime uses Python 3, Bash and core utilities; CI pins Python 3.12 in some workflows; recommend Python 3.12 for reproduction, not an asserted universal minimum. Some code imports POSIX fcntl and shell tooling; test WSL/Linux rather than assume native Windows. Optional jq is used by hooks with Python/grep fallback. External installation surfaces include Claude Code plugin, npx skills installer, Agent Plugins v1 Portable Lite archive, OpenClaw, and named Grok/Hermes bot projections. Portable bots are static tier-1; auditor NOT_SCORED absent scorer runtime and registry propose-only. Root isn't Agent Plugins v1 install root. Grok bots sharing a cloud computer is not tenant isolation. MCP catalog is documentation not auto-installed. Verify host capabilities and explicit grants before enabling advanced behavior. The active integration should never inherit wildcard Pre/PostToolUse hooks or repository AGENTS.md/CLAUDE.md as parent instructions by default. Hook scans bounded hot cache/checkpoint, redacts directive-like lines, gates reserved sinks, calls validator and records bounded run events; pattern filtering is not security isolation. Upstream .github workflow and publishing scripts can mutate remote release/registry state; leave disabled.

`scripts/connectors/_http.py` has SSRF checks for schemes and IP ranges, DNS resolution and pinned connection, redirect checks, cross-origin header stripping, bounded response/gzip, backoff; still run in least-privileged network sandbox with redirect/host policy and never assume third-party content benign. Some connectors transmit confidential URLs to vendors (Firecrawl/Tavily). Credential environmental variables are not sufficient tenant isolation. `resend.py` and `indexpush.py` are mutating dry-run by default, explicit --live; forbid direct mutation in agency default. Baidu indexing path documents token cleartext risk; exclude from live use. Treat public fetch as reading external untrusted data, not authority; enforce robots and own-site assertions, rate limits. `CONNECTORS.md` lists data capabilities and credentials. Separate each client's filesystem, logs, token access and permissions; no shared memory or registry. Pseudonymous consent IDs not anonymization; upstream append-only erase event removes projected payload, not past bytes: deletion plan must cover backup, Git history, model/vendor logs. No personal identifiers in consent registry; keep lookup outside repo. Cold email requires consent/legal review. Detect source-date freshness and do not imply scoring predicts ROI or ranking.

## License
Apache License Version 2.0 (LICENSE includes Copyright 2024 Aaron He Zhu). Allows commercial use, modification, redistribution, patent grant subject to termination; include full license with redistributions, preserve relevant copyright/patent/trademark/attribution notices, prominent notices in changed files, and any applicable NOTICE attributions (no separate NOTICE tracked in snapshot). No trademark grant, warranty or implied endorsement. Copying within a differently licensed unified project does not eliminate these obligations; preserve distinctly licensed source subtree. Consult counsel on distribution/client deliverables if uncertain. Do not assign upstream copyright to unified repo owner.

## Eight gates — deterministic scoring contract
`references/framework-catalog.json` + `scripts/rubric-score.py` authoritative; match `references/scoring-semantics.md`, `references/audit-run.schema.json`, and `references/audit-artifact.schema.json`. Each observed pass/partial/fail earns 10/5/0. Unknown/missing is unobserved, never zero by default. Conditional N/A accepted only per catalog with reason, excluded. Per dimension, denominator n = applicable items, observed points p and unknown u; exact dimension interval [10p/n, 10(p+10u)/n], empty dimensions [0,100] and block score. Dimension coverage floor(100 observed/n); overall coverage floor(100 total observed/total applicable). Complete means 100% overall AND every weighted dimension nonempty with 100% coverage. Exact rational weighted sum using profile weights, floor once at end; weighted score interval floor each endpoint. Evidence strength is type factor (measured 1, user-provided/calculated .8, estimated .5, proxy .4) × confidence factor (high 1, medium .75, low .5); mean strength >=.85 high, >=.65 medium else low; strength doesn't alter points. Every observed evidence has type/source/date/confidence, future evidence date invalid. Complete, no veto, raw >=75, zero failed items = SHIP/DONE, otherwise FIX/DONE_WITH_CONCERNS; complete with one veto caps final at 59 FIX; >=2 vetoes BLOCK (no final score); incomplete normally NEEDS_INPUT/UNDECIDED and no comparable score; >=2 verified vetoes still BLOCK/DONE despite gaps. Low-confidence SHIP provisional. Bands Excellent 90–100, Good 75–89, Medium 60–74, Low 40–59, Poor 0–39. Gates are advisory quality-control, not externally validated forecasts. Status is distinct from verdict. Do not blend scores across assessment profiles or with other repositories' different measures.

TALE, ECHO and RAMP intentionally report distinct profile reads and do not provide cross-profile composites. Scorer still labels a complete **profile-specific** result raw_overall_score / final_overall_score; the catalog's composite_score:false must not be read as an across-profile aggregate or UI promise. ROAS is a quality gate (RQS), not actual measured return on ad spend; actual ROAS separate. SEND EQS and STAR SQS similarly quality-control. Additional four-dimension conversion and visual rubrics in references/scoring-rubrics are advisory flags, not vetoes or substitutes for CORE-EEAT.

### Exact profiles and veto items

#### CORE-EEAT: content-quality-auditor
- Path: `seo-geo/tune/content-quality-auditor/SKILL.md`; benchmark: `references/core-eeat-benchmark.md`; reserved sink: `memory/audits/content/`.
- Construct: content-quality controls for one declared content artifact; unit: one content artifact at one observation date.
- Dimensions: C = Content (10 items); O = Organization (10 items); R = Research (10 items); E = Exclusivity (10 items); Exp = Experience (10 items); Ept = Expertise (10 items); A = Authority (10 items); T = Trust (10 items).
- Vetoes: T04, C01, R10.
- product-review: C=0.1, O=0.1, R=0.15, E=0.2, Exp=0.2, Ept=0.05, A=0.05, T=0.15.
- how-to-guide: C=0.2, O=0.2, R=0.1, E=0.05, Exp=0.05, Ept=0.2, A=0.05, T=0.15.
- comparison: C=0.1, O=0.2, R=0.25, E=0.1, Exp=0.05, Ept=0.15, A=0.05, T=0.1.
- landing-page: C=0.2, O=0.1, R=0.05, E=0.05, Exp=0.05, Ept=0.05, A=0.25, T=0.25.
- blog-post: C=0.25, O=0.1, R=0.1, E=0.2, Exp=0.1, Ept=0.1, A=0.05, T=0.1.
- faq-page: C=0.25, O=0.25, R=0.15, E=0.05, Exp=0.05, Ept=0.1, A=0.05, T=0.1.
- alternative: C=0.1, O=0.15, R=0.25, E=0.05, Exp=0.15, Ept=0.05, A=0.05, T=0.2.
- best-of: C=0.1, O=0.25, R=0.2, E=0.15, Exp=0.05, Ept=0.1, A=0.05, T=0.1.
- testimonial: C=0.1, O=0.05, R=0.15, E=0.1, Exp=0.3, Ept=0.05, A=0.05, T=0.2.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; diagnostic score surface.

#### CITE: domain-authority-auditor
- Path: `seo-geo/evaluate/domain-authority-auditor/SKILL.md`; benchmark: `references/cite-domain-rating.md`; reserved sink: `memory/audits/domain/`.
- Construct: domain citation-trust signals relative to a declared peer cohort; unit: one domain and market at one observation date.
- Dimensions: C = Citations (10 items); I = Identity (10 items); T = Trust (10 items); E = Eminence (10 items).
- Vetoes: T03, T05, T09.
- default: C=0.35, I=0.2, T=0.25, E=0.2.
- content-publisher: C=0.4, I=0.15, T=0.2, E=0.25.
- product-service: C=0.25, I=0.3, T=0.25, E=0.2.
- ecommerce: C=0.2, I=0.2, T=0.35, E=0.25.
- community-ugc: C=0.35, I=0.1, T=0.25, E=0.3.
- tool-utility: C=0.25, I=0.3, T=0.25, E=0.2.
- authority-institutional: C=0.45, I=0.2, T=0.2, E=0.15.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; diagnostic score surface.

#### STAR: creator-content-auditor
- Path: `influencer/activate/creator-content-auditor/SKILL.md`; benchmark: `references/star-benchmark.md`; reserved sink: `memory/audits/influencer/`.
- Construct: influencer partnership quality across creator suitability, trust and compliance, content appeal, and campaign return; unit: one creator partnership — creator, deliverable, and attributed outcome — at one observation time; forecast and actual reads are never merged.
- Dimensions: S = Suitability (10 items); T = Trust (10 items); A = Appeal (10 items); R = Return (10 items).
- Vetoes: S2, S6, T1, T2, T3.
- awareness: S=0.3, T=0.2, A=0.35, R=0.15.
- engagement: S=0.25, T=0.2, A=0.4, R=0.15.
- conversion: S=0.25, T=0.2, A=0.2, R=0.35.
- brand-building: S=0.3, T=0.35, A=0.2, R=0.15.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; composite score surface.

#### ROAS: ad-account-auditor
- Path: `ad/activate/ad-account-auditor/SKILL.md`; benchmark: `references/roas-benchmark.md`; reserved sink: `memory/audits/ad/`.
- Construct: incremental paid-media contribution and operating quality under declared business constraints; unit: one account/campaign portfolio, currency, attribution window, and observation period.
- Dimensions: R = Return (5 items); O = Offer (5 items); A = Audience (5 items); S = Spend Efficiency (5 items).
- Vetoes: R1, R2, O1, O2, A1.
- direct-response: R=0.4, O=0.2, A=0.15, S=0.25.
- prospecting: R=0.15, O=0.3, A=0.3, S=0.25.
- incremental-profit: R=0.5, O=0.15, A=0.1, S=0.25.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; composite score surface.

#### SEND: email-quality-auditor
- Path: `email/deliver/email-quality-auditor/SKILL.md`; benchmark: `references/send-benchmark.md`; reserved sink: `memory/audits/email/`.
- Construct: email program integrity, engagement, lifecycle fit, and declared business outcome; unit: one sending program/profile and normalized observation window.
- Dimensions: S = Sender Integrity (5 items); E = Engagement (5 items); N = Nurture (5 items); D = Direct Outcome (5 items).
- Vetoes: S1, S2, N1, D1.
- promotional: S=0.3, E=0.2, N=0.15, D=0.35.
- retention: S=0.2, E=0.35, N=0.3, D=0.15.
- cold-outbound: S=0.35, E=0.25, N=0.15, D=0.25.
- newsletter: S=0.25, E=0.35, N=0.2, D=0.2.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; composite score surface.

#### RAMP: launch-readiness-auditor
- Path: `launch/mobilize/launch-readiness-auditor/SKILL.md`; benchmark: `references/ramp-benchmark.md`; reserved sink: `memory/audits/launch/`.
- Construct: three non-interchangeable launch reads: preflight readiness, execution quality, and observed outcomes; unit: one launch at one declared lifecycle read.
- Dimensions: R = Readiness (10 items); A = Assets (10 items); M = Momentum Execution (10 items); P = Proof Outcomes (10 items).
- Vetoes: R1, A1, M1, P1.
- preflight: R=0.4, A=0.4, M=0.1, P=0.1; include {'M': ['M1'], 'P': ['P1']}.
- execution: M=1.
- outcome: P=1; exclude {'P': ['P1']}.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; profiles-only score surface.

#### ECHO: social-quality-auditor
- Path: `social/host/social-quality-auditor/SKILL.md`; benchmark: `references/echo-benchmark.md`; reserved sink: `memory/audits/social/`.
- Construct: separate social asset compliance and program operating maturity reads; unit: one asset gate or one channel portfolio/window, never both in one score.
- Dimensions: E = Embeddedness (10 items); C = Craft (10 items); H = Hosting (10 items); O = Observability (10 items).
- Vetoes: E1, C1, C2, H1, H2, O1.
- asset-gate: E=0.1, C=0.6, H=0.2, O=0.1; include {'E': ['E1'], 'H': ['H1', 'H2'], 'O': ['O1']}.
- program-maturity-community: E=0.375, H=0.375, O=0.25.
- program-maturity-b2c: E=0.2, H=0.4, O=0.4.
- program-maturity-founder: E=0.285, H=0.215, O=0.5.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; profiles-only score surface.

#### TALE: narrative-quality-auditor
- Path: `narrative/evaluate/narrative-quality-auditor/SKILL.md`; benchmark: `references/tale-benchmark.md`; reserved sink: `memory/audits/narrative/`.
- Construct: separate narrative truth, system coherence, and measured effectiveness reads; unit: one canon/surface set or one message experiment at one observation date.
- Dimensions: T = Truth (10 items); A = Architecture (10 items); L = Landing (10 items); E = Evidence (10 items).
- Vetoes: T1, A1, L1, E1.
- truth: T=1.
- system: A=0.5, L=0.5.
- effectiveness: E=1.
- Risk: incomplete/estimated observations are not proof of business outcomes. Follow this profile's scope and veto/conditional item catalog; profiles-only score surface.

## Additional math outside the eight gates
See formula-index.json for line-located scoring/math/threshold candidates across skill, reference, connector and runtime sources (mechanical search, not a formal proof of completeness). Influencer budget/ROI uses ROAS = attributed revenue / spend and arithmetic ROI = (attributed revenue - spend) / spend ×100%, keeps EMV separate, and forbids unsupported profit/incrementality. Social SOV = brand mentions / (brand + locked competitor panel mentions) per window/platform; reset trend on panel change. Content-amplifier /25 selection requires all actual observations, not invented metric assumptions. Email tests distinguish statistical alpha and practical-effect thresholds and guard multiple comparisons, unplanned peeks; optional experiment.py source. Benchmark claims still require user data/source provenance. Preserve formulas with their units, denominators, measurement window and assumptions; never silently average quality scores into business outcome metrics.
