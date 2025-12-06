# Kubernetes Manifests (placeholder)

- Add Helm chart or Kustomize overlays for `review`, `staging`, `prod`.
- Configure GitLab Agent for Kubernetes to reconcile from this directory.
- Include:
  - Deployment + Service for FastAPI app
  - Ingress with TLS (wildcard cert for review apps)
  - ConfigMap/Secret templates; External Secrets for cloud-managed secrets
  - HPA based on CPU/RPS/latency
  - PodMonitor/ServiceMonitor for metrics and alert rules
