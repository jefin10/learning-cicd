# Lab 5: Getting Started with Minikube

This lab covers the basic setup and operation of a local Kubernetes cluster using Minikube.

---

## Task 1: Minikube Installation & Exploration

### 1. Start Minikube
To start a local Kubernetes cluster using the Docker driver:
```bash
minikube start --driver=docker
```

### 2. Check Cluster Status
Verify that your cluster is running correctly:
```bash
minikube status
kubectl cluster-info
```

### 3. Explore the Dashboard
Minikube comes with a built-in web-based dashboard to visualize your cluster:
```bash
minikube dashboard
```
*Note: This command will open a new tab in your default web browser.*

---

## Task 2: Deploying a Containerized Application

### 1. Build the Application Image
Navigate to the `app/` folder and build the image. We will use the `minikube image` command to build it directly inside Minikube's Docker environment:
```bash
cd app
minikube image build -t my-k8s-app:v1 .
```

### 2. Deploy the Application
Apply the deployment manifest located in the `manifests/` folder:
```bash
cd ../manifests
kubectl apply -f app-deployment.yaml
```

### 3. Verify Pod Status
Check the status of your pods to ensure they are "Running":
```bash
kubectl get pods
kubectl describe pod <pod_name>
```

---

## Task 3: ML-as-a-Service on Minikube

### 1. Build the ML Service Image
Build the ML service image inside Minikube:
```bash
cd ../ml-service
minikube image build -t ml-service:v1 .
```

### 2. Deploy and Expose
Apply the ML deployment and service manifest:
```bash
cd ../manifests
kubectl apply -f ml-deployment.yaml
```

### 3. Access the Service
Since Minikube runs in its own network, use the following command to get the URL for the exposed ML service:
```bash
minikube service ml-service --url
```

### 4. Test the Prediction Output
Once you have the URL, use `curl` to send a POST request with sample data:
```bash
curl -X POST http://<URL>/predict -H "Content-Type: application/json" -d '{"data": [5.1, 3.5, 1.4, 0.2]}'
```
