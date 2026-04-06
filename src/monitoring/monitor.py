import json
import subprocess
import datetime
import os

SLA_FILE = '/opt/stack/sla-project/sla.json'

def get_server_status():
    # Call the OpenStack API directly via the CLI (returns JSON)
    try:
        result = subprocess.run(
            ['openstack', 'server', 'list', '-f', 'json'], 
            capture_output=True, text=True, check=True
        )
        return json.loads(result.stdout)
    except Exception as e:
        print(f"Error communicating with OpenStack: {e}")
        return []

def update_sla_report():
    # Read the current SLA file
    with open(SLA_FILE, 'r') as file:
        sla_data = json.load(file)
        
    servers = get_server_status()
    total_servers = len(servers)
    
    if total_servers == 0:
        print("No servers found.")
        return

    # Count how many servers are currently ACTIVE
    active_servers = sum(1 for s in servers if s['Status'] == 'ACTIVE')
    
    # Calculate availability
    current_availability = (active_servers / total_servers) * 100
    
    # Check if we are meeting the 99.5% goal
    target = sla_data['SLA_Agreement']['target_availability_percent']
    sla_met = current_availability >= target
    
    # Create the timestamped report
    report_entry = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_instances": total_servers,
        "active_instances": active_servers,
        "current_availability": f"{current_availability}%",
        "sla_respected": sla_met
    }
    
    # Add the report to the JSON file
    sla_data['Monitoring_Reports'].append(report_entry)
    
    with open(SLA_FILE, 'w') as file:
        json.dump(sla_data, file, indent=4)
        
    print(f"[{report_entry['timestamp']}] Report generated. Availability: {current_availability}%. SLA Respected: {sla_met}")

if __name__ == "__main__":
    update_sla_report()