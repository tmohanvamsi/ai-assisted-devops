# Example AI-Assisted Workflow

This example couples a small FastAPI service with IaC and GitLab CI/CD to show how AI can assist through the lifecycle.

## Repository pieces
- `app/src/app.py`: FastAPI service with placeholder `/predict`.
- `app/tests/`: pytest tests + API contract checks.
- `infra/k8s/`: placeholder for manifests/Helm (review apps/staging/prod).
- `ops/`: runbooks, SLOs, alert rules.

## GitLab flow (end-to-end)
1) **Plan**: issue → MR created with template prompting risk/context; AI summarizes scope.
2) **Develop**: enable GitLab Duo for code suggestions; add/modify FastAPI logic + tests.
3) **Pre-commit**: optional local `pytest`; AI suggests fixes for lint/test failures.
4) **MR**: pipeline runs lint/test/scan/build; Duo surfaces MR review hints and vulnerability explanations.
5) **Preview**: review app spun up via dynamic environment; stakeholders verify behavior.
6) **Promote**: staging deploy after approvals and security gates; AI generates change summary.
7) **Prod**: canary/feature-flag rollout; AI risk score comments on MR before prod job is allowed.
8) **Operate**: logs/metrics feed incidents; AI assistant suggests runbooks in GitLab incidents; rollback job available.

## Local usage (dev)
```
python -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
uvicorn app.src.app:app --reload
# tests
pytest app/tests
```

## Next steps to flesh out
- Implement real model call in `/predict` (e.g., call to OpenAI/LLM or on-cluster model).
- Add Helm chart + K8s manifests for review/staging/prod with GitLab Agent.
- Wire feature flags (GitLab FF or Unleash) and canary strategy.
- Add SBOM/signing and SAST/DAST jobs in `.gitlab-ci.yml`.
