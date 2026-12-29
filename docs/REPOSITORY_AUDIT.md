# VanDrishti repository audit — Winter of Code 2027 preparation

**Repository:** https://github.com/khyatiagrawal-2025/VanDrishti  
**Branch inspected:** `main`  
**Basis:** GitHub metadata, recursive tree, README, settings, models, acquisition/data pipeline/scoring modules, views, management commands, and tests.  
**Scope note:** Source inspection only. No local checkout, dependency installation, Django check, test execution, or live FIRMS request was performed.

## Snapshot
- Public repository; default branch `main`.
- Django project with a `hotspots` app, Python backend, server-rendered templates, CSS, and JavaScript.
- FIRMS CSV ingestion, SQLite persistence, explainable scoring, dashboard, response-case tracking, JSON endpoints, management commands, sample data, and tests are present.
- Missing at audit time: `LICENSE`, contributor guide, Code of Conduct, issue forms, PR template, and GitHub Actions workflow.
- Existing `docs/OPEN_SOURCE_STUDY.md` contains architecture and data-source research.

## Implemented areas observed
- FIRMS acquisition and CSV parsing in `hotspots/acquisition.py` and `hotspots/data_pipeline.py`.
- Observation, response-case, and telemetry models in `hotspots/models.py`.
- Rule-based scoring in `hotspots/scoring.py`, with confidence, repeat detections, FRP, recency, and forest-overlap components.
- Django views and JSON endpoints in `hotspots/views.py`.
- Management commands, dashboard templates, CSS, JavaScript, and tests.

The README distinguishes implemented prototype functionality from future scope and states that hotspots are not confirmed fires and scores are not validated against ground truth.

## Risks and contribution opportunities

### Configuration and deployment
`config/settings.py` hard-codes `DEBUG = True`, a development `SECRET_KEY`, and `ALLOWED_HOSTS`. `.env.example` advertises variables not read by settings. Keep the existing no-public-deployment warning until this is fixed and tested.

### Write API protection
Several state-changing endpoints are CSRF-exempt and the inspected views do not show an authentication/authorization policy. This is a blocker for public deployment or operational use. Define access control and method restrictions before exposing write operations.

### Deterministic tests
The README records a network-dependent tile-proxy test failure. Mock upstream tile responses to make tests reliable offline.

### Stale test reporting
The README reports 55 tests; the current `hotspots/tests.py` source contains 85 methods named `test_*`. The suite was not executed during this audit, so the actual pass count is unknown. A prior PR description's 81 passing tests is also stale.

### Tile validation
The proxy checks zoom range and non-negative x/y but the inspected code does not enforce x/y less than `2 ** z`.

### Scale
Some dashboard/API paths materialise observation collections and calculate scores in Python. Pagination and bounded query work are sensible follow-up tasks.

## Licensing
No `LICENSE` file was present. Do not add one by assumption. Confirm contributor agreement and redistribution rights for bundled data/assets before selecting a license. Licensing remains unresolved.

## Project Admin readiness
**Preliminary assessment: promising prototype, not yet fully contributor-ready.**

Strengths: bounded problem and geographic scope; contribution areas across backend, data, testing, frontend, and docs; existing tests and sample datasets; clear safety boundaries.

Gaps: governance files and issue templates were missing; no visible CI; security/configuration work needs maintainer review; network-dependent tests reduce newcomer confidence; licensing is unresolved; proposed issues need reproduction before publication.

A credible application should describe the prototype honestly and explain how contributions will be reviewed, newcomers mentored, and data/security boundaries maintained.

## Recommended order
1. Confirm licensing and contributor agreement expectations with the team.
2. Review contributor guidance and governance templates.
3. Make tests deterministic and add CI.
4. Address settings and API access controls.
5. Validate tile coordinates and improve pagination.
6. Publish a small first wave of verified issues.
7. Rerun checks and update README results with actual output.
8. Keep proposed features separate from implemented functionality.
