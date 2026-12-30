# Winter of Code 2027 — proposed contributor backlog

These proposals were prepared from source inspection. Reproduce each behaviour and confirm scope against the latest code before starting work.

## Published contributor issues

The following reviewed tasks are now open on GitHub:

- [#8 — Make Django security settings environment-driven](https://github.com/khyatiagrawal-2025/VanDrishti/issues/8) — `bug`, `help wanted`, `woc-2027`.
- [#9 — Document sample-data provenance and CSV schema](https://github.com/khyatiagrawal-2025/VanDrishti/issues/9) — `good first issue`, `documentation`, `woc-2027`.
- [#10 — Improve dashboard keyboard accessibility and chart alternatives](https://github.com/khyatiagrawal-2025/VanDrishti/issues/10) — `accessibility`, `help wanted`, `woc-2027`.

[PR #11](https://github.com/khyatiagrawal-2025/VanDrishti/pull/11) was merged into `main` on 30 December 2026. It added deterministic tile-proxy tests, strict tile-coordinate validation, Django CI, and contributor workflow updates. The GitHub Actions run passed all 87 tests, the Django system check, and the migration-drift check.

The `woc-2027` GitHub label has been created and applied to all three published contributor issues (#8, #9, and #10).

## 1. Environment-driven, safe Django settings
- **Difficulty:** Medium. **Labels:** `bug`, `help wanted`, `backend`, `security`.
- **Problem:** `DEBUG`, development `SECRET_KEY`, and `ALLOWED_HOSTS` are hard-coded although example environment entries exist.
- **Files:** `config/settings.py`, `.env.example`, README, setup guide.
- **Acceptance:** settings are environment-driven; local setup remains simple; production fails clearly without a secure key; tests cover defaults and environment overrides; docs match behaviour.

## 2. Protect write APIs and enforce methods
- **Difficulty:** Hard. **Labels:** `security`, `backend`, `help wanted`.
- **Problem:** state-changing views are CSRF-exempt and no clear auth policy was observed.
- **Files:** `hotspots/views.py`, `hotspots/urls.py`, tests, settings.
- **Acceptance:** documented methods; explicit auth/authorization policy; CSRF retained for session auth or suitable alternative; tests cover anonymous, unauthorized, invalid-method, and valid requests.

## 3. Make tile-proxy tests deterministic — completed in PR #11
- **Status:** Merged into `main`; covered by the passing CI run.
- **Problem:** valid tile test may call a live provider.
- **Files:** views and tests.
- **Acceptance:** no external request; primary/fallback/cache/error paths mocked; invalid coordinates tested; full suite works offline.

## 4. Add GitHub Actions CI — completed in PR #11
- **Status:** Merged into `main`; Django checks, migration-drift check, and tests run on pushes and pull requests.
- **Problem:** no workflow was present in the inspected tree.
- **Files:** `.github/workflows/ci.yml`, `requirements.txt`.
- **Acceptance:** run on PRs and pushes to main; install supported Python requirements; run Django check, migration drift check, and tests; no NASA key or live tile service needed.

## 5. Paginate observation APIs
- **Difficulty:** Medium. **Labels:** `enhancement`, `backend`, `performance`.
- **Problem:** APIs return complete result sets and dashboard code materialises observations.
- **Files:** views, dashboard JavaScript, tests.
- **Acceptance:** documented page/page-size; count and pagination metadata; filters preserved; frontend handles empty/page states; invalid pages and stable ordering tested.

## 6. Validate tile coordinates — completed in PR #11
- **Status:** Merged into `main`; x/y bounds are checked against the requested zoom level and invalid coordinates are tested.
- **Problem:** x/y upper bounds relative to zoom are not checked.
- **Files:** views and tests.
- **Acceptance:** enforce x,y in [0, 2^z); invalid values return 400 without upstream call; cover z=0 and higher zoom.

## 7. Document and test scoring contract
- **Difficulty:** Medium. **Labels:** `documentation`, `testing`, `help wanted`.
- **Problem:** scoring components, weights, and missing-data behaviour need a stable code-linked explanation.
- **Files:** scoring module, tests, README, docs.
- **Acceptance:** weights match implementation; missing/invalid inputs documented; bounds and representative calculations tested; score explicitly described as unvalidated prototype logic, not official fire-risk thresholds.

## 8. Improve CSV diagnostics and schema docs
- **Difficulty:** Medium. **Labels:** `enhancement`, `data`, `documentation`.
- **Problem:** supported columns, malformed rows, duplicates, and provenance need a clear contract.
- **Files:** data pipeline, acquisition, import command, tests.
- **Acceptance:** required/optional columns documented; actionable diagnostics for invalid dates/coordinates/confidence/FRP; duplicate behaviour tested; `real`, `historical`, `simulated` provenance preserved.

## 9. Improve dashboard accessibility
- **Difficulty:** Medium. **Labels:** `accessibility`, `frontend`, `help wanted`.
- **Problem:** map, charts, filters, and controls need keyboard and assistive-technology review.
- **Files:** templates, CSS, dashboard JavaScript.
- **Acceptance:** programmatic labels; visible logical focus; text alternatives for charts/map information; no colour-only meaning; manual verification documented.

## 10. Add reproducible data provenance guide
- **Difficulty:** Easy. **Labels:** `good first issue`, `documentation`, `data`.
- **Problem:** bundled historical/simulated CSVs need provenance and transformation notes.
- **Files:** sample CSVs, README, docs.
- **Acceptance:** source/date/schema/provenance for each dataset; simulated values labelled; redistribution constraints recorded; no unsupported ground-truth claims.

## 11. Add structured FIRMS acquisition logging
- **Difficulty:** Medium. **Labels:** `enhancement`, `backend`, `help wanted`.
- **Problem:** missing credentials, provider errors, malformed responses, timeouts, and successful empty scans should be distinguishable.
- **Files:** acquisition, pipeline, views, tests.
- **Acceptance:** actionable categories in logs; no secret leakage; empty success not reported as failure; tests cover timeout, HTTP errors, malformed CSV, and empty data.

## 12. Add dashboard browser smoke test
- **Difficulty:** Hard. **Labels:** `testing`, `frontend`, `help wanted`.
- **Problem:** server tests do not verify interactive browser behaviour.
- **Files:** workflow, templates, static assets.
- **Acceptance:** deterministic sample data; dashboard and core navigation load; empty/populated states tested; map/chart dependencies stubbed; no live FIRMS calls.

## Maintainer sequencing
Recommended first wave: items 3, 4, 6, and 10. Then tackle 1, 2, 5, 7, 8, and 11 with maintainer review. Item 12 can follow deterministic fixtures and CI.

Do not open all twelve automatically. Confirm each item, split scope if needed, and publish only work maintainers are ready to review.
