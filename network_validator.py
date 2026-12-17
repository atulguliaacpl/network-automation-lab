
import ipaddress


def validate_ip(ip):
    try:
        return str(ipaddress.ip_address(ip))
    except ValueError:
        return None


def validate_subnet(subnet):
    try:
        return str(ipaddress.ip_network(subnet, strict=False))
    except ValueError:
        return None


def is_private_ip(ip):
    try:
        return ipaddress.ip_address(ip).is_private
    except ValueError:
        return False


def ip_belongs_to_subnet(ip, subnet):
    try:
        return ipaddress.ip_address(ip) in ipaddress.ip_network(
            subnet, strict=False
        )
    except ValueError:
        return False
