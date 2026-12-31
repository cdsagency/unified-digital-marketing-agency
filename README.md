# Unified Digital Marketing Agency

A local, client-scoped agency playbook built from five pinned repositories. Runs without accounts, dependencies, background jobs, paid APIs or credentials by default. The original agency control plane orchestrates selected marketing, SEO and GEO knowledge rather than stacking every upstream plugin.

## Quick start (Python 3.10+)

From the repository root:
```
python agency.py verify
python agency.py init acme
python agency.py route seo-audit
python agency.py route strategy
python agency.py score templates/checks.example.json
python -m unittest discover -s tests
```

Complete `clients/acme/brief/client.json` with authorized scope, objectives, constraints and verified baseline. Then open **this repository** in an agent host and say: "Use agency-router to produce an SEO and AI visibility audit for acme; public evidence only and no account changes." For other clients create separate folders. This is logical workspace separation, not a security boundary; use separate copies/tenants with OS-level access controls for real multi-tenant operation.

### Agent hosts

The `skills/` directory has original portable Agent Skills wrappers. To install these in this repository only, use `python agency.py install-local codex` (writes `.agents/skills/`) or `python agency.py install-local claude` (writes `.claude/skills/`). No global installation or automatic overwrite. Both AGENTS.md and CLAUDE.md contain the same operating contract. Open the repo root and invoke agency-router using your host's skill interface, or paste the explicit request. Wrapper layout and CLI validated locally; live host discovery is not verified. The vendored upstream skill library is reference-only; don't install it globally.

### Operating method

Intake / baseline → diagnosis → strategy → prioritized backlog → draft deliverables → explicit approval → authorized actions → measurement and report. Use the 11 specialty wrapper groups and one router. The catalog defines one primary source workflow per named capability, with complementary references for genuine additional detail. Source materials may assume unavailable tools and older APIs: do not execute their instructions blindly. Marketing integrations require separately approved credentials, read/write scope and actual host support.

### Contents

- `catalog.json`: canonical routes and complements
- `library/`: attributed upstream static references; not independent live skills
- `modules/geo-engine/`: optional pinned GEO engine; see docs/geo-engine.md
- `provenance/`: pinned SHAs, complete source-file and skill dispositions, all exclusions; each destination is checked
- `licenses/`: upstream licenses; additional notices remain at original relative paths
- `templates/`: intake, scoring, approvals, reports
- `agency.py`: local client initialization, route lookup, score, verification, project-local wrapper installation
- `tests/`: deterministic agency tests, no paid/live calls

No claim of trademark ownership or endorsement. Original upstream code/docs retain their own licenses; commercially permissible subject to their terms. Do not delete notices. Third-party dependencies, logos and service/API terms remain distinct; this is no legal opinion.

### Scoring

Generic readiness: pass=1, partial=.5, fail=0; missing is not a fail; not applicable needs a reason. Observed score = earned weight / observed weight ×100. Coverage = observed/applicable ×100. Report lower/upper bounds assuming all missing fail/pass respectively. Score is null if nothing observed; no hiding low coverage. Evidence is required for every observed check. Never blend upstream rubrics into one unsupported score. Record specific upstream rubric/version when using it.

Optional exact quality gate scorer: [docs/quality-gates.md](docs/quality-gates.md). Optional source-level Claude SEO evidence module: [docs/claude-seo-evidence.md](docs/claude-seo-evidence.md). Mixed-license attribution and fonts: [licenses/ADDITIONAL-NOTICES.md](licenses/ADDITIONAL-NOTICES.md).

See [canonical selection decisions](docs/canonical-selection.md) and the [fictional client engagement](docs/example-engagement.md). The complete audit reports supplied alongside this repository provide source-by-source and cross-source comparisons; the built-in provenance manifest remains the traceability index.
