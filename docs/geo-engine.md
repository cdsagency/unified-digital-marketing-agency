# Optional deterministic GEO engine

The optional module is a pinned source snapshot from Auriti Labs (see provenance/sources.json, MIT license in licenses/geo-optimizer-skill.txt). Its original package metadata, CLI, source, tests and report assets remain upstream-branded for attribution; this agency isn't operated or endorsed by that project. Do not reuse the logos or reports as if they were official branded services. Review license and TRADEMARKS.md.

After approval for dependency installation, use a fresh environment:
```
python -m venv .venv
# activate using the platform's usual command, then:
python -m pip install ./modules/geo-engine
geo --version
geo audit --help
```
Inspect modules/geo-engine/capabilities.json and library/geo-optimizer-skill/SKILL.md for documented command behavior. Network reads can affect the target and fetch external resources. Only audit an explicitly authorized public target; bound crawl size/time and check redirects/robots. Do not start the MCP or web server or use 'fix', citation probes, export, bulk/scheduled work, LLM extras or other external services without separately approving destination, data disclosure and cost. Readiness scoring is separate from the agency's generic coverage rubric; preserve the tool's exact version and scoring mode. Installation and live-provider execution are not part of the default agency check.
