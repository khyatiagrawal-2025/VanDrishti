# Contributing to VanDrishti

Thank you for considering a contribution. VanDrishti is a student-built Django prototype that organises NASA FIRMS thermal-anomaly observations into an explainable review queue for the Nainital study area. It does not confirm fires, predict fires, or replace field verification.

## Before you start

1. Read the [README](README.md), [development setup guide](docs/DEVELOPMENT_SETUP.md), and [Code of Conduct](CODE_OF_CONDUCT.md).
2. Check [open issues](https://github.com/khyatiagrawal-2025/VanDrishti/issues) and read the acceptance criteria.
3. Comment on an issue to ask questions and request assignment before starting. Wait for maintainer confirmation when an issue is marked as needing discussion.
4. Do not start work already assigned to someone else.
5. Keep pull requests focused. For a substantial change, open or discuss an issue first.

## Good first contributions

Look for issues labelled `good first issue`. Suitable starting areas include:
- Clarifying setup instructions or documenting existing commands.
- Adding deterministic tests for validation and scoring edge cases.
- Improving accessible labels, keyboard navigation, or responsive behaviour.
- Fixing a reproducible, well-scoped bug.

## Development workflow

1. Fork the repository and create a branch from `main`. Use a descriptive name such as `docs/csv-provenance` or `fix/tile-coordinate-validation`.
2. Make the smallest complete change that satisfies the issue's acceptance criteria.
3. Run relevant checks locally:
   ```bash
   python manage.py check
   python manage.py makemigrations --check --dry-run
   python manage.py test
   git diff --check
   ```
4. Push the branch to your fork and open a pull request against `main`.
5. Link the issue using `Closes #ISSUE_NUMBER` when the PR fully resolves it. Explain any incomplete acceptance criteria.
6. Respond constructively to review feedback. A maintainer will review the change before it is merged.

GitHub Actions runs the Django checks and test suite on pull requests and pushes to `main`. A green workflow is expected, but it does not replace code review.

Never commit `.env`, API keys, database files, local virtual environments, or generated output.

## Code and data conventions

Before adding or changing sample rows, review the [sample data and CSV import guide](docs/sample-data.md) for accepted fields and source attribution.

- Follow the existing Django structure; justify new dependencies.
- Preserve the `data_nature` distinction: `real`, `historical`, and `simulated`.
- Never describe simulated or historical examples as live observations.
- Preserve review status and notes when refreshing observations unless the issue explicitly changes that behaviour.
- Keep scoring explainable; document changed weights, assumptions, and missing-data behaviour.
- Treat satellite detections as observations, not proof of a ground fire.
- Do not add personal information, credentials, or sensitive operational details to sample data.
- Prefer deterministic tests that mock external network calls. Tests should not require a live FIRMS key or external tile server.

## Pull request checklist

A pull request should include:
- The problem and the change made.
- The related issue (if one exists).
- Setup, migration, or configuration notes.
- The exact checks run and their results. Do not claim checks passed unless you ran them.
- Screenshots for user-interface changes where useful.
- Known limitations or follow-up work.

## Questions

For questions, comment on the relevant issue before implementing. Be respectful, assume good intent, and follow the [Code of Conduct](CODE_OF_CONDUCT.md).
