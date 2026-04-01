# 🚀 OpenFaaS + Terraform + CI/CD (GitHub Actions) — Complete Guide

## 📌 Overview

This project demonstrates:

### ✅ Task 1

* Install OpenFaaS on Minikube
* Deploy serverless functions
* Monitor using Prometheus

### ✅ Task 2

* Automate deployment using Terraform
* CI/CD pipeline using GitHub Actions
* Deploy and destroy functions automatically

---

# 🧱 Prerequisites

Install the following:

* Docker Desktop (running)
* kubectl
* Minikube
* Helm
* Terraform
* Node.js (optional for functions)
* ngrok (for public access)

---

# ⚙️ STEP 1: Setup Minikube

```bash
minikube start
```

Enable required addons:

```bash
minikube addons enable ingress
```

---

# 📦 STEP 2: Install OpenFaaS

## Add Helm repo

```bash
helm repo add openfaas https://openfaas.github.io/faas-netes/
helm repo update
```

## Create namespaces

```bash
kubectl create namespace openfaas
kubectl create namespace openfaas-fn
```

## Install OpenFaaS

```bash
helm upgrade openfaas openfaas/openfaas \
  --install \
  --namespace openfaas \
  --set functionNamespace=openfaas-fn \
  --set generateBasicAuth=true
```

---

# 🔐 STEP 3: Get OpenFaaS Credentials

```bash
kubectl get secret -n openfaas basic-auth -o jsonpath="{.data.basic-auth-password}" | base64 --decode
```

Username:

```bash
admin
```

---

# 🌐 STEP 4: Access OpenFaaS UI

```bash
kubectl port-forward svc/gateway -n openfaas 8080:8080
```

Open:

```
http://localhost:8080
```

---

# 📊 STEP 5: Enable Prometheus Monitoring

Prometheus is installed by default with OpenFaaS.

Check:

```bash
kubectl get pods -n openfaas
```

Access Prometheus:

```bash
kubectl port-forward svc/prometheus -n openfaas 9090:9090
```

Open:

```
http://localhost:9090
```

---

# ⚡ STEP 6: Create and Deploy Function

## Install faas-cli

```bash
curl -sL https://cli.openfaas.com | sh
```

## Login

```bash
faas-cli login --username admin --password <PASSWORD>
```

## Create function

```bash
faas-cli new hello-world --lang node
```

## Build & push

```bash
faas-cli build -f hello-world.yml
faas-cli push -f hello-world.yml
```

## Deploy

```bash
faas-cli deploy -f hello-world.yml
```

---

# 🧪 Test Function

```bash
curl http://localhost:8080/function/hello-world
```

---

# 🌍 STEP 7: Expose OpenFaaS using ngrok

## Start port-forward

```bash
kubectl port-forward svc/gateway -n openfaas 8080:8080
```

## Start ngrok

```bash
ngrok http 8080
```

Copy:

```
https://xxxxx.ngrok-free.app
```

---

# 🏗️ STEP 8: Terraform Setup

## provider.tf

```hcl
provider "openfaas" {
  uri      = var.openfaas_url
  username = var.openfaas_user
  password = var.openfaas_pass
}
```

## main.tf

```hcl
resource "openfaas_function" "hello" {
  name  = "hello-world"
  image = "${var.docker_username}/hello-world:latest"
}
```

## variables.tf

```hcl
variable "openfaas_url" {}
variable "openfaas_user" {}
variable "openfaas_pass" {}
variable "docker_username" {}
```

---

# 🔄 STEP 9: GitHub Actions CI/CD

## 🔐 Add Repository Secrets

Go to:

```
Repo → Settings → Secrets → Actions
```

Add:

```
DOCKER_USERNAME
DOCKER_PASSWORD
OPENFAAS_URL
OPENFAAS_USER
OPENFAAS_PASS
```

---

## 🚀 Deploy Workflow (.github/workflows/deploy.yml)

```yaml
name: Deploy Function

on:
  push:
    branches:
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v3

      - name: Docker Login
        run: echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin

      - name: Build & Push Image
        run: |
          docker build -t $DOCKER_USERNAME/hello-world:latest .
          docker push $DOCKER_USERNAME/hello-world:latest

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v2

      - name: Terraform Init
        run: terraform init

      - name: Terraform Apply
        run: terraform apply -auto-approve \
          -var="openfaas_url=${{ secrets.OPENFAAS_URL }}" \
          -var="openfaas_user=${{ secrets.OPENFAAS_USER }}" \
          -var="openfaas_pass=${{ secrets.OPENFAAS_PASS }}" \
          -var="docker_username=${{ secrets.DOCKER_USERNAME }}"
```

---

## 💣 Destroy Workflow (.github/workflows/destroy.yml)

```yaml
name: Destroy Function

on:
  workflow_dispatch:

jobs:
  destroy:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - uses: hashicorp/setup-terraform@v2

      - run: terraform init

      - run: terraform destroy -auto-approve \
          -var="openfaas_url=${{ secrets.OPENFAAS_URL }}" \
          -var="openfaas_user=${{ secrets.OPENFAAS_USER }}" \
          -var="openfaas_pass=${{ secrets.OPENFAAS_PASS }}" \
          -var="docker_username=${{ secrets.DOCKER_USERNAME }}"
```

---

# 🐛 Issues Faced & Solutions

---

## ❌ Issue 1: "OPENFAAS_URL not reachable"

### Cause:

Using localhost

### Fix:

Use ngrok public URL

---

## ❌ Issue 2: Docker image not found

### Cause:

Mismatch in image name

### Fix:

Ensure:

```
docker_username/hello-world:latest
```

---

## ❌ Issue 3: Terraform authentication failed

### Cause:

Wrong credentials

### Fix:

Re-fetch password from Kubernetes secret

---

## ❌ Issue 4: GitHub Actions cannot connect

### Cause:

ngrok not running

### Fix:

Keep both running:

```
kubectl port-forward
ngrok http 8080
```

---

## ❌ Issue 5: Not a git repository

### Fix:

```bash
git init
git remote add origin <repo-url>
git push -u origin main
```

---

# 🧠 Architecture

```
GitHub Push
   ↓
GitHub Actions
   ↓
Docker Build & Push
   ↓
Terraform Apply
   ↓
OpenFaaS Gateway
   ↓
Function Deployed 🚀
```

---

# 📊 Monitoring (Prometheus)

* Tracks function invocations
* CPU & memory usage
* Request latency

Access via:

```
http://localhost:9090
```

---

# 🏁 Final Outcome

✔ OpenFaaS running on Minikube
✔ Function deployed manually
✔ Prometheus monitoring enabled
✔ CI/CD pipeline automated
✔ Terraform-managed deployment
✔ One-click destroy workflow

---

# 🔥 Bonus (For Viva)

**Why Terraform?**

Terraform allows infrastructure-as-code, enabling automated, consistent, and repeatable deployments instead of manual commands.

---

# 🚀 Future Improvements

* Deploy on AWS EC2 instead of Minikube
* Use LoadBalancer instead of ngrok
* Add multiple functions
* Add auto-scaling

---

# 👨‍💻 Author

Jefin Francis
BTech CSE | IIIT Kottayam

---
