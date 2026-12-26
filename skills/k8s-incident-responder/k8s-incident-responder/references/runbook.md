# Kubernetes Triage Runbook

- **Exit Code 137 (OOMKilled):** Check memory limit vs peak usage; raise limits or investigate leak.
- **ImagePullBackOff:** Verify image tag, registry secret, and pull policy.
- **Readiness Probe Failed:** Inspect app logs and downstream DB/cache connectivity.
- **Bad Rollout:** Run `kubectl rollout undo deployment/<name> -n <namespace>` first to restore service.
