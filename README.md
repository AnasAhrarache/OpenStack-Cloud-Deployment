# ☁️ Unified Cloud Platform — IaC, CI/CD & SLA Monitoring on OpenStack

> A fully automated private cloud environment built on OpenStack, combining Infrastructure as Code (Terraform), a CI/CD pipeline (Jenkins), a SaaS web dashboard (Flask), and continuous SLA supervision — all deployed locally on a single VirtualBox VM.

---

## 📐 Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    OpenStack (DevStack)                  │
│                                                          │
│   ┌──────────┐    ┌──────────┐    ┌──────────────────┐  │
│   │ IaaS VM  │    │SaaS Flask│    │ Terraform CentOS │  │
│   │ (CirrOS) │    │  Server  │    │      VM          │  │
│   └──────────┘    └────┬─────┘    └──────────────────┘  │
│                        │  REST API trigger               │
│               ┌────────▼────────┐                        │
│               │    Jenkins      │◄── CI/CD Orchestrator  │
│               └────────┬────────┘                        │
│                        │ terraform apply                 │
│               ┌────────▼────────┐                        │
│               │   Terraform     │◄── main.tf (IaC)       │
│               └─────────────────┘                        │
│                                                          │
│   ┌──────────────────────────────────────────────────┐  │
│   │  Python SLA Monitor (Cron every 5 min)           │  │
│   │  Keystone Auth → Nova API → sla.json report      │  │
│   └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Private Cloud OS | OpenStack (Nova, Neutron, Keystone, Glance) via DevStack |
| Hypervisor | VirtualBox — Ubuntu 22.04 LTS (8GB RAM, 4 vCPU, 50GB) |
| Infrastructure as Code | HashiCorp Terraform (OpenStack provider v1.53) |
| CI/CD Automation | Jenkins 2.541 (Freestyle job + REST API trigger) |
| SaaS Web App | Python Flask (port 5000) |
| SLA Monitoring | Python 3 + OpenStack SDK + Linux Cron |
| Instances | Ubuntu 22.04, CentOS 7, CirrOS |
| Version Control | Git |

---

## 🚀 Key Features

### 1. 🔧 IaaS Network & Instance Provisioning
- Isolated virtual network (`internal-net`, `192.168.10.0/24`) with a virtual router connected to the public network
- Security groups configured for SSH (TCP/22) and ICMP
- SSH key-pair authentication for secure instance access
- Floating IPs assigned to instances for external reachability

### 2. ⚙️ Infrastructure as Code with Terraform
- `main.tf` blueprint provisions a CentOS-7 VM, allocates a public Floating IP, and associates it automatically
- Dynamic variable injection allows Jenkins to deploy uniquely named servers on every build
- State file isolation per build using `${BUILD_NUMBER}` — prevents conflicts between concurrent deployments

### 3. 🔄 CI/CD Pipeline with Jenkins
- Flask SaaS dashboard sends a REST API call to Jenkins when the user clicks **"Deploy New Server"**
- Jenkins executes the Terraform pipeline: `terraform init --reconfigure` → `terraform apply --auto-approve`
- Jenkins API token used to authenticate requests and bypass CSRF protection (HTTP 403 resolved)

### 4. 🌐 SaaS Web Dashboard (Flask)
- Real-time infrastructure overview: system status, active users, app version
- One-click automated provisioning button that triggers the full Jenkins → Terraform pipeline
- Exposes port 5000; OpenStack security group rule added for TCP/5000

### 5. 📊 Automated SLA Supervision
- Python script (`monitor.py`) authenticates against Keystone, queries Nova for instance states, and calculates uptime percentage
- SLA target: **99.5% daily availability**
- Results written to `sla.json` with timestamps; `sla_respected: false` triggers when threshold is breached
- Cron job runs every 5 minutes: `*/5 * * * * /opt/stack/sla-project/run_monitor.sh`

---

## 📂 Repository Structure

```
.
├── terraform/
│   └── main.tf                  # IaC blueprint for CentOS VM + Floating IP
├── src/
│   ├── saas_app/
│   │   └── app.py               # Flask SaaS dashboard (Jenkins API integration)
│   └── monitoring/
│       ├── monitor.py           # Python SLA auditor (Keystone + Nova APIs)
│       ├── sla.json             # Auto-generated availability reports
│       └── run_monitor.sh       # Bash wrapper for Cron execution
└── docs/
    └── report.pdf               # Full project report (FR)
```

---

## ⚡ Quick Setup

### Prerequisites
- VirtualBox + Ubuntu 22.04 VM (min. 8GB RAM, 4 vCPU)
- DevStack installed and running
- Terraform >= 1.0, Jenkins, Python 3

### 1. Deploy OpenStack environment
```bash
git clone https://opendev.org/openstack/devstack
cd devstack && cp samples/local.conf local.conf
# Edit local.conf: set HOST_IP, passwords for Nova/Neutron/Keystone
./stack.sh
```

### 2. Provision infrastructure with Terraform
```bash
source ~/devstack/openrc admin admin
cd terraform/
terraform init
terraform apply -var="server_name=my-centos-vm"
```

### 3. Launch the SaaS dashboard
```bash
cd src/saas_app/
pip install flask
python app.py   # Available at http://<floating-ip>:5000
```

### 4. Enable SLA monitoring
```bash
chmod +x src/monitoring/run_monitor.sh
crontab -e
# Add: */5 * * * * /path/to/run_monitor.sh
```

---

## 📈 SLA Report Sample

```json
{
  "target_availability_percent": 99.5,
  "evaluation_period": "Daily",
  "Monitoring_Reports": [
    {
      "timestamp": "2026-04-06 15:00:04",
      "total_instances": 3,
      "active_instances": 3,
      "availability_percent": 100.0,
      "sla_respected": true
    }
  ]
}
```

---

## 🎓 Academic Context

Developed as part of the **Cloud Computing & Virtualization** module at  
**Faculté des Sciences et Techniques de Tanger — Université Abdelmalek Essaâdi**  
Academic Year: 2025–2026

---

## 👤 Author

**Ahrarache Anas**  
Computer Engineering Student — FST Tanger  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://linkedin.com/in/YOUR_HANDLE)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/YOUR_HANDLE)
