# How we work

1. `git switch main && git pull`
2. `git switch -c feat/short-name` (or `fix/`, `content/`)
3. Commit as often as you like. Messy commits are fine; they are squashed.
4. `git push -u origin HEAD`, then open a PR (draft is fine).
5. CI must be green: lint, content, test, secrets.
6. One approval, then **Squash and merge**. Delete the branch.
7. Release: tag main (`git tag v2027.01.15 && git push --tags`). Deploy only from tags.

Run the checks locally before pushing:

    pip install -r requirements-dev.txt
    ruff check . && python scripts/validate_content.py && pytest
