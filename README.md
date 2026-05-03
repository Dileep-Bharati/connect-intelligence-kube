# Connect Platform - Kubernetes Observability Stack

## 🚀 Project Overview
This repository contains the Kubernetes deployment and observability infrastructure for **Connect**, a multi-mode career portal application featuring Career, Partner, and Customer environments. 

Instead of just deploying the application, this project demonstrates a complete, enterprise-grade **DevOps monitoring stack** using Prometheus and Grafana to track live business metrics (such as real-time job application submissions) across a distributed microservices architecture.

## 🏗️ Architecture
* **Application Layer:** A containerized Python application running with 3 replicas for high availability. 
* **Metrics Exposer:** The app is instrumented to expose custom business metrics (e.g., `connect_job_applications_total`) on a `/metrics` endpoint.
* **ServiceMonitor:** A custom Kubernetes resource that acts as a bridge, telling Prometheus exactly where to find the application pods.
* **Prometheus:** The time-series database that continuously scrapes and stores the metrics from the application.
* **Grafana:** The visual dashboard that transforms raw distributed metrics into unified, real-time business intelligence for stakeholders.

## 🛠️ Prerequisites
To run this locally, you will need:
* A local Kubernetes cluster (e.g., Minikube running on Ubuntu/WSL)
* `kubectl` command-line tool installed
* Helm package manager installed

## ⚙️ Quick Start Guide

**1. Deploy the Connect Application**
This blueprint will create the Deployment, the Load-Balancing Service, and the ServiceMonitor bridge.
```bash
kubectl apply -f connect-app.yaml

**2. Install the Monitoring Stack**
Use Helm to install the official Prometheus and Grafana stack into your cluster.
```bash
helm repo add prometheus-community [https://prometheus-community.github.io/helm-charts](https://prometheus-community.github.io/helm-charts)
helm install my-monitoring prometheus-community/kube-prometheus-stack
```

**3. Retrieve the Grafana Administrator Password**
Helm automatically secures Grafana with a generated password hidden in a Kubernetes Secret. Run this to decode it:
```bash
kubectl get secret my-monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
```

**4. Access the CEO Dashboard**
Port-forward the Grafana service to access it on your local machine:
```bash
kubectl port-forward svc/my-monitoring-grafana 3000:80 --address 0.0.0.0
```
Open a browser to `http://localhost:3000`, log in with username `admin` and your decoded password. 

**5. Query the Business Data**
Create a new dashboard in Grafana and use this PromQL query to sum up the job applications across all three pods into one unified metric:
```text
sum(connect_job_applications_total)
```
