# Contributing to VanDrishti

Thank you for considering a contribution. VanDrishti is a student-built Django prototype that organises NASA FIRMS thermal-anomaly observations into an explainable review queue for the Nainital study area. It does not confirm fires, predict fires, or replace field verification.

## Before you start
1. Read the [README](README.md) and [development setup guide](docs/DEVELOPMENT_SETUP.md).
2. Check [existing issues](https://github.com/khyatiagrawal-2025/VanDrishti/issues).
3. Discuss substantial changes in an issue before starting.
4. Do not start work already assigned to someone else without asking.
5. Keep pull requests focused and avoid unrelated refactoring.

## Good first contributions
- Clarify setup instructions or existing commands.
- Add tests for validation or scoring edge cases.
- Improve accessible labels, keyboard navigation, or responsive behaviour.
- Fix a reproducible, well-scoped bug.

## Development workflow
1. Fork the repository and create a branch from `main`.
2. Make the smallest complete change for the issue.
3. Run relevant checks:
   ```bash
   python manage.py check
   python manage.py makemigrations --check --dry-run
   python manage.py test
   git diff --check
   ```
4. Push to your fork and open a pull request against `main`.

Never commit `.env`, API keys, database files, local virtual environments, or generated output.

## Code and data conventions
- Follow the existing Django structure; justify new dependencies.
- Preserve the `data_nature` distinction: `real`, `historical`, and `simulated`.
- Never describe simulated or historical examples as live observations.
- Preserve review status and notes when refreshing observations unless the issue explicitly changes that behaviour.
- Keep scoring explainable; document changed weights, assumptions, and missing-data behaviour.
- Treat satellite detections as observations, not proof of a ground fire.
- Do not add personal information, credentials, or sensitive operational details to sample data.

## Tests and pull requests
Prefer deterministic tests that mock external network calls. Tests should not require a live FIRMS key or external tile server. A pull request should explain the problem, solution, related issue, setup/migration notes, exact tests run and results, screenshots for UI changes where useful, and known limitations. Do not claim checks passed unless you ran them.

For questions, comment on the relevant issue before implementing.
