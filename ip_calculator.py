
import ipaddress

network = input("Enter an IP subnet: ")

try:
    subnet = ipaddress.ip_network(network, strict=False)

    print("Network Address:", subnet.network_address)
    print("Broadcast Address:", subnet.broadcast_address)
    print("Subnet Mask:", subnet.netmask)
    print("Total IP Addresses:", subnet.num_addresses)

except ValueError:
    print("Invalid IP subnet!")
