# ci-pipeline-mockup

A tiny, made-up tutor content store used to learn a PR + CI workflow.

- `content/questions.json`: questions with stable IDs and an answer origin
- `tutor/`: lookup and grading
- `scripts/validate_content.py`: the content gate CI runs
- `tests/`: unit tests, a golden set (>= 95%), and a Postgres test
- `.github/workflows/ci.yml`: the pipeline

See CONTRIBUTING.md for the workflow.
