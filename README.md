# ☁️ Local Cloud Infrastructure & Edge Computing Deployment

## 📖 Overview

This project demonstrates the complete lifecycle of a private cloud environment using **OpenStack**. Deployed locally via DevStack, this repository showcases manual IaaS/SaaS provisioning, automated infrastructure deployment using **Terraform**, and an automated Service Level Agreement (SLA) monitoring system built with **Python**.

## 🛠️ Technology Stack

- **Cloud OS:** OpenStack (Nova, Neutron, Keystone, Glance) via DevStack
- **Hypervisor:** VirtualBox
- **Infrastructure as Code (IaC):** HashiCorp Terraform
- **Scripting & Automation:** Python 3, Bash, Linux Cron
- **Instances:** Ubuntu 22.04, CentOS 7, CirrOS

## 🚀 Features

1. **IaaS & SaaS Deployment:** Manual provisioning of isolated virtual networks, security groups, and floating IPs to host a custom web application.
2. **Infrastructure Automation:** A Terraform blueprint (`main.tf`) that dynamically provisions a CentOS server, requests a public IP, and injects SSH keys.
3. **Automated SLA Supervision:** A Python script scheduled via Cron that interrogates the OpenStack APIs every 5 minutes to calculate uptime and ensure a strict 99.5% daily availability target.

## 📂 Repository Structure

- `/terraform/` - Contains the IaC configuration files.
- `/src/monitoring/` - Contains the Python SLA auditor and Bash wrapper scripts.
- `/src/saas_app/` - Contains the source code for the hosted web application.
- `/docs/` - Contains the comprehensive project report and architectural diagrams.
