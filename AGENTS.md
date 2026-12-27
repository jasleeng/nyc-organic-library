# Agent Instructions — NYC Organic Library

## Proactively confirm commits, merges, and deploys

- After completing requested changes, proactively ask the user whether to **commit**
  the work and **merge** it into `main` (and push/deploy when appropriate). Do not leave
  finished work sitting uncommitted without asking.
- Before committing, run the content audit and library build:
  `python3 scripts/audit_content.py --check --strict --as-of <today>` and
  `python3 scripts/build_library.py --as-of <today>`.
- `library/` is generated output and is gitignored; CI rebuilds it on deploy. Do not
  commit generated `library/` files.
- If work was done on a branch, merge it into `main` only after the user confirms.
  Pushing to `main` triggers the GitHub Pages deploy workflow.
- Never rewrite history or force-push without explicit confirmation.
