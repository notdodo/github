"""
Define the list of globally allowed GitHub Actions
"""

DEFAULT_ALLOWED_GITHUB_ACTIONS = [
    "aquasecurity/setup-trivy@*",
    "aquasecurity/trivy-action@*",
    "astral-sh/setup-uv@*",
    "aws-actions/aws-secretsmanager-get-secrets@*",
    "aws-actions/configure-aws-credentials@*",
    "checkmarx/kics-github-action@*",
    "docker/*",
    "gitleaks/gitleaks-action@*",
    "go-task/setup-task@*",
    "golangci/golangci-lint-action@*",
    "notdodo/*",
    "pulumi/*",
    "reviewdog/action-*",
    "securego/gosec@*",
    "sigstore/cosign-installer@*",
    "snok/install-poetry@*",
    "step-security/harden-runner@*",
]
