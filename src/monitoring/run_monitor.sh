#!/bin/bash
# Load OpenStack credentials
source /opt/stack/devstack/openrc admin admin
export OS_PROJECT_NAME="Cloud_Edge_Project"

# Run the Python monitoring script
/usr/bin/python3 /opt/stack/sla-project/monitor.py