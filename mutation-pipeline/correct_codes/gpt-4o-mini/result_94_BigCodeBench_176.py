import re
import socket

def is_valid_ip(ip: str) -> bool:
    # Regular expression to validate an IPv4 address
    ip_pattern = re.compile(r'^(\d{1,3}\.){3}\d{1,3}$')
    if ip_pattern.match(ip):
        # Check if each octet is between 0 and 255
        return all(0 <= int(octet) <= 255 for octet in ip.split('.'))
    return False

def task_func(ip_addresses: list) -> dict:
    result = {}
    for ip in ip_addresses:
        if is_valid_ip(ip):
            try:
                # Attempt to get the hostname for the IP address
                hostname, _, _ = socket.gethostbyaddr(ip)
                result[ip] = hostname
            except (socket.herror, socket.gaierror):
                # If hostname cannot be determined, set value to None
                result[ip] = None
        else:
            # If IP is not valid, set value to None
            result[ip] = None
    return result

# Example usage
print(task_func(['8.8.8.8', '8.8.4.4']))