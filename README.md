# AI-Assisted DevOps (GitLab)

This repo demonstrates a GitLab-based AI-assisted DevOps setup: architecture plan, a small FastAPI service, and CI/CD scaffolding.

- High-level architecture: docs/architecture.md
- Example workflow: docs/workflow-example.md
- App skeleton: app/src/app.py with pytest tests
- IaC/ops placeholders: infra/, ops/
- CI/CD pipeline: .gitlab-ci.yml (lint/test/build/deploy stubs)

## Quickstart (local)
```
python -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt -r app/requirements-dev.txt
uvicorn app.src.app:app --reload  # http://localhost:8000/health
pytest app/tests
```
