resource "openstack_compute_instance_v2" "centos_vm" {
  name            = "terraform-centos-vm"
  image_name      = "CentOS-7"
  flavor_name     = "m1.small"
  key_pair        = "Saas_Key"      # <--- Add this exact line
  security_groups = ["default"]
  
  network {
    name = "shared" 
  }
}
# Request a Floating IP from the public pool
resource "openstack_networking_floatingip_v2" "centos_fip" {
  pool = "public"
}

# Attach the Floating IP to your CentOS VM
resource "openstack_compute_floatingip_associate_v2" "centos_fip_assoc" {
  floating_ip = openstack_networking_floatingip_v2.centos_fip.address
  instance_id = openstack_compute_instance_v2.centos_vm.id
}

# Output the IP so you don't have to go searching for it!
output "centos_public_ip" {
  value = openstack_networking_floatingip_v2.centos_fip.address
}