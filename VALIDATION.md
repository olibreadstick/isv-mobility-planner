# Offline validation • 22 December 2026

This copy preserves the original results/raw files byte for byte. Generated summaries, tables and figures were refreshed from those files. Run new experiments in a separate copy because --fresh deletes the selected archive.

## Repeat the checks

Run from the extracted project directory with Python 3.12 and Node 24 (versions tested).

```sh
python -m pip install -r requirements.txt
python -m pytest -q tests
node tests/check_workflow.cjs
cd frontend
npm ci
npm run lint
npm run build
```

For conversational use, configure frontend/.env as described in README.md. For the Python planner alone, run python service/server.py and use examples/montreal_run2_request.json with POST /plan. This service does not host the chat or settings endpoints.

## Results

- The 8 original tests and 13 additional test cases passed in separate runs. New coverage includes a loopback HTTP server, the four endpoints, missing and invalid input, passenger and charging checks, memory invalidation, user-specific legs, malformed labels and three simulated provider responses.
- All 24 field-case scenario/planner outputs matched the archive excluding elapsed seconds. A local HTTP round trip proposed the 17:15 appointment and independently verified the plan. This is a computational reconstruction of the case.
- Recomputed 3,000 benchmark, 1,200 autonomy and 2,200 sensitivity baseline evaluations. All archived non-runtime fields compared matched. Off-line mock interpretation ran on seeds 5000–5003. The mock CLI skips the LLM-only planner, which was separately tested with a fixture.
- Fresh runs exercised E1 through E5 on a small sample. The final one-seed run produced 1 benchmark, 2 additional autonomy, 20 error and 11 sensitivity rows. Resume skipped the completed jobs. The entire exact-solver and error-injection study was not rerun. The archived benchmark gives 88.4% feasibility, with 5.7% reaching the time limit. This test does not certify global optimality or real-world safety.
- Case plotting, summary/figure generation and LaTeX export succeeded. The exporter now creates a missing output folder. E3 includes the context-aware planner in new runs and recomputes missing context rows for older archives. The 300-day context feasibility rates are 59.7%, 63.7% and 74.0% for human-driven, escorted automated and unaccompanied automated modes. See results/tables/agency_autonomy.csv for all 12 configurations. The legacy LaTeX fragment keeps its three-planner layout. The fourth planner is available via macros and CSV. The scripts do not recreate every custom manuscript illustration or the complete ownership analysis.
- React lint and production build passed. A local Chromium test with simulated webhooks loaded, edited and saved settings, added a job location, selected Parent2 and displayed plain text, nested text and structured routes. Microphone and audio playback were not tested.
- The workflow contains 106 distinct nodes. Connection endpoints resolved, and 45 JavaScript blocks compiled. This does not exercise n8n expressions or remote services.

## Fixes and outstanding dependencies

The changes preserve leg overrides through /floor and timing settings through JSON conversion. Unknown stops now use JSON null for unavailable times. The verifier reports duplicate and unknown boardings and excess charge sessions. Changes to household roles, coordinates and pickup grace invalidate cached routes. User views include intermediate legs. The interpreter checks returned label types and measures accuracy before policy correction. The frontend handles additional response formats, avoids logging settings and no longer substitutes a hard-coded charging address.

The public workflow needs configured credentials, data tables, the separate GetConstructionImpacts subworkflow and a settings API supporting get_settings and save_settings. The latter two were not supplied as standalone workflows. The Python service integration in docs/n8n_integration.md still requires configuration. No live provider calls, calendar writes or deployment were performed.

## Field archive update

The checks above describe the earlier code validation. This update adds [field records](results/field/README.md) from existing sources. Raw n8n execution exports and final trial-level criterion assignments remain unavailable. No experiments were rerun.
