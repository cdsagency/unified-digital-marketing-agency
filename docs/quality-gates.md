# Agency quality gates

Aaron's typed advisory scoring rubric (Apache-2.0, pinned) is a second local tool, distinct from the generic readiness/coverage score. Use it only with evidence for the actual assessment profile.

| Gate | Apply to |
|---|---|
| CORE-EEAT | Content quality |
| CITE | Citation-trust signals of a domain |
| TALE | Narrative quality (profile specific) |
| ECHO | Social quality (profile specific) |
| SEND | Email program quality |
| ROAS | Paid media operating quality, NOT actual return on ad spend |
| STAR | Creator partnership quality |
| RAMP | Launch readiness, execution or outcome (separate profile reads) |

Run:
```
python modules/quality-gates/scripts/rubric-score.py check-catalog
python modules/quality-gates/scripts/rubric-score.py score path/to/typed-audit.json
```
Input schema: modules/quality-gates/references/audit-run.schema.json. Use framework-catalog.json to choose profile, dimension weights, required criteria, evidence requirements and vetoes. Exact scorer emits no comparable final score for incomplete evidence, except a multiple-veto BLOCK outcome without a final score. Every observed criterion needs evidence; no fabricated passes. A SHIP verdict is quality advice, never authorization to send/publish/spend. Refer to scoring-semantics.md for exact formula and the pinned upstream audit for every item and profile. Do not blend different gates or profiles into one agency grade.
