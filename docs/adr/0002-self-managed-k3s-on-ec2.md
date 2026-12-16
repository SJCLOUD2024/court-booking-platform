# ADR 0002: Run self-managed k3s on EC2 instead of Amazon EKS

- **Status:** Accepted
- **Date:** 2026-12-16

## Context
The services need to run on Kubernetes in AWS. This project must demonstrate a working understanding of core Kubernetes components (control plane, scheduler, networking, ingress), not just the use of a managed service. Cost must be kept low, as this is a learning project.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **Amazon EKS** (managed) | AWS runs the control plane; highly available; production-standard | Control plane hidden from view; additional hourly charge for the control plane on top of nodes |
| **kubeadm on EC2** | Fully "bare" Kubernetes; maximum learning | Much more setup (container runtime, CNI, certificates); more to go wrong for a single-node demo |
| **k3s on EC2** | CNCF-certified Kubernetes; single binary; full control of control plane; low resource use | We are responsible for patching, upgrades and backups; single node = no high availability |

## Decision
Run **k3s** on a single **Ubuntu EC2 instance** (t3.medium), provisioned with **Terraform**.
- k3s will first be **installed manually** to understand and document its components, then **automated** via cloud-init in Terraform.
- The bundled Traefik ingress will be disabled (`--disable traefik`) and replaced with **ingress-nginx**, keeping Nginx consistent across the project.
- The instance will expose **only ports 80 and 443**. Administrative access is via **AWS SSM Session Manager**: no SSH port and no public Kubernetes API.
- No local cluster is used; the laptop is used for code, tests and Docker Compose only.

## Consequences
- ✅ Full visibility of Kubernetes internals (control plane, system pods, certificates, kubeconfig)
- ✅ Lower cost than EKS; instance can be stopped when not in use
- ✅ Reduced attack surface: no SSH or API ports open to the internet (S9)
- ⚠️ We own operational tasks (OS patching, k3s upgrades, etcd/datastore backups)
- ⚠️ Single node means no high availability; acceptable for this project, but production would use multi-node k3s or EKS
