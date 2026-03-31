# OpenFaaS CI/CD End-to-End Setup

This guide gives complete steps to run everything from zero (nothing running) and deploy your function using GitHub Actions + Terraform.

## What this repository already has

- Function code in [hello-world/index.js](hello-world/index.js)
- Function Dockerfile in [hello-world/Dockerfile](hello-world/Dockerfile)
- OpenFaaS function definition in [hello-world.yml](hello-world.yml)
- Terraform deployment files in [terraform/provider.tf](terraform/provider.tf), [terraform/variables.tf](terraform/variables.tf), [terraform/main.tf](terraform/main.tf)
- GitHub workflows in [.github/workflows/deploy.yml](.github/workflows/deploy.yml), [.github/workflows/destroy.yml](.github/workflows/destroy.yml)

---

## 1) Prerequisites (Windows)

Install and verify these tools:

- Docker Desktop
- Minikube
- kubectl
- Helm
- Terraform
- Git
- ngrok (recommended for GitHub Actions access to local OpenFaaS)

Optional install via winget:

```powershell
winget install Docker.DockerDesktop
winget install Kubernetes.minikube
winget install Kubernetes.kubectl
winget install Helm.Helm
winget install Hashicorp.Terraform
winget install Git.Git
winget install Ngrok.Ngrok
```

Verify:

```powershell
docker --version
minikube version
kubectl version --client
helm version
terraform -version
git --version
ngrok version
```

---

## 2) Start local infrastructure from zero

### 2.1 Start Docker Desktop

- Open Docker Desktop and wait until it shows "Engine running".

Quick check:

```powershell
docker info
```

### 2.2 Start Minikube

```powershell
minikube start --driver=docker
```

Check cluster:

```powershell
kubectl get nodes
```

### 2.3 Install OpenFaaS on Minikube

Create namespaces:

```powershell
kubectl apply -f https://raw.githubusercontent.com/openfaas/faas-netes/master/namespaces.yml
```

Add Helm repo and update:

```powershell
helm repo add openfaas https://openfaas.github.io/faas-netes/
helm repo update
```

Create admin credentials (save this password; you will need it for GitHub secret OPENFAAS_PASS):

```powershell
$OPENFAAS_USER = "admin"
$OPENFAAS_PASS = [System.Web.Security.Membership]::GeneratePassword(24,4)

kubectl -n openfaas create secret generic basic-auth `
  --from-literal=basic-auth-user=$OPENFAAS_USER `
  --from-literal=basic-auth-password=$OPENFAAS_PASS
```

Install OpenFaaS:

```powershell
helm upgrade openfaas --install openfaas/openfaas `
  --namespace openfaas `
  --set functionNamespace=openfaas-fn `
  --set generateBasicAuth=false
```

Wait until ready:

```powershell
kubectl get pods -n openfaas
kubectl get svc -n openfaas
```

---

## 3) Expose OpenFaaS gateway (required for GitHub Actions)

GitHub Actions cannot reach localhost directly. Use one of these:

### Option A (recommended): ngrok

Start tunnel:

```powershell
ngrok http 8080
```

In another terminal, run port-forward:

```powershell
kubectl port-forward svc/gateway -n openfaas 8080:8080
```

Use the ngrok HTTPS URL as OPENFAAS_URL, for example:

```text
https://abcd-12-34-56-78.ngrok-free.app
```

Keep both commands running while workflow executes.

### Option B: Minikube service URL

```powershell
minikube service gateway -n openfaas --url
```

Use returned URL as OPENFAAS_URL if reachable from GitHub-hosted runners. In many home/local setups it is not publicly reachable, so ngrok is safer.

---

## 4) Create required GitHub secrets

Go to your GitHub repo:

- Settings -> Secrets and variables -> Actions -> New repository secret

Add these secrets:

- DOCKER_USERNAME = your Docker Hub username
- DOCKER_PASSWORD = your Docker Hub password or access token
- OPENFAAS_URL = your public gateway URL (ngrok URL recommended)
- OPENFAAS_USER = admin
- OPENFAAS_PASS = value from section 2.3

---

## 5) Deploy pipeline (automatic on push to main)

The workflow in [.github/workflows/deploy.yml](.github/workflows/deploy.yml) does:

1. Checkout code
2. Login to Docker Hub
3. Build image: DOCKER_USERNAME/hello-world:latest
4. Push image to Docker Hub
5. Terraform init
6. Terraform apply to create/update OpenFaaS function

Run it:

```powershell
git add .
git commit -m "CI/CD setup and docs"
git push origin main
```

Check progress:

- GitHub -> Actions -> Deploy OpenFaaS Function

---

## 6) Test deployed function

After deploy succeeds:

```powershell
curl -u admin:<OPENFAAS_PASS> <OPENFAAS_URL>/function/hello-world
```

Expected response:

```text
Hello Jefin  OpenFaaS working properly!
```

---

## 7) Destroy pipeline (manual)

Workflow file: [.github/workflows/destroy.yml](.github/workflows/destroy.yml)

Run:

- GitHub -> Actions -> Destroy OpenFaaS Function -> Run workflow

This executes Terraform destroy and removes the function from OpenFaaS.

---

## 8) Local Terraform commands (optional manual run)

If you want to run Terraform manually from your machine:

```powershell
cd terraform
terraform init
terraform apply -auto-approve `
  -var "gateway_url=<OPENFAAS_URL>" `
  -var "username=admin" `
  -var "password=<OPENFAAS_PASS>" `
  -var "docker_username=<DOCKER_USERNAME>"
```

Destroy manually:

```powershell
terraform destroy -auto-approve `
  -var "gateway_url=<OPENFAAS_URL>" `
  -var "username=admin" `
  -var "password=<OPENFAAS_PASS>" `
  -var "docker_username=<DOCKER_USERNAME>"
```

---

## 9) Common issues and fixes

### Docker daemon not running

Symptom: minikube start fails with docker daemon errors.

Fix:

- Start Docker Desktop
- Wait until engine is running
- Retry minikube start

### GitHub Actions cannot reach OpenFaaS URL

Symptom: Terraform provider connection timeout.

Fix:

- Use ngrok URL (public)
- Ensure ngrok and kubectl port-forward are both still running

### 401 Unauthorized from OpenFaaS

Symptom: Terraform or curl auth errors.

Fix:

- Verify OPENFAAS_USER and OPENFAAS_PASS secrets
- Confirm basic-auth secret in openfaas namespace matches those values

### Image push fails

Symptom: Docker push denied.

Fix:

- Verify DOCKER_USERNAME
- Use Docker Hub access token in DOCKER_PASSWORD

---

## 10) Full flow summary

1. Push to GitHub
2. GitHub Actions builds Docker image
3. Image pushed to Docker Hub
4. Terraform deploys hello-world function to OpenFaaS
5. Optional destroy workflow removes function

You now have complete CI/CD + infra-as-code flow for your OpenFaaS function.
