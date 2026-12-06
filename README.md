# CI/CD Pipeline Integration
A Python HTTP service with MongoDB, deployed by Terraform to Docker. GitHub Actions builds the application image, applies Terraform, and verifies HTTP functionality and a database write/read after every push. The GitHub-hosted Ubuntu runner provides an ephemeral Docker environment; no external credentials are required. MongoDB is not exposed to the host; this is a demonstration, not a production security configuration.

## Automated deployment
Push all files (including `.github/workflows/deploy.yml`) to GitHub. Open Actions → CI/CD Docker Deployment → latest run. Inspect Build application image, Deploy infrastructure, and Verify containers and application. A green run verifies all steps; containers are discarded when the hosted runner ends.

## Local deployment (Bash, Git Bash or WSL with Docker and Terraform available)
```bash
docker build -t cicd-demo:local .
export TF_VAR_app_image_id=$(docker image inspect --format '{{.Id}}' cicd-demo:local)
terraform init
terraform validate
terraform apply -auto-approve
docker ps
python3 tests/verify.py
terraform destroy -auto-approve
```
The service is at http://127.0.0.1:8080 before destroy. Destroy removes the demo database volume. Use a local Docker context reachable by Terraform (on Windows, WSL with Docker Desktop integration is recommended).
