import sys
import csv
import datetime
from icmplib import ping, resolve
import socket
import ipaddress

def check_host(host: str) -> dict:
    """
    Check network connectivity to a host using ICMP ping.
    
    Args:
        host: The hostname or IP address to check
    
    Returns:
        dict: Results containing timestamp, target, protocol, status, response_time, and bytes_transmitted
    """
    try:
        # Check if the input is a valid IP address
        try:
            ipaddress.ip_address(host)
            ip = host  # It's a valid IP address, use it directly
        except ValueError:
            # Not an IP address, try to resolve the hostname
            try:
                ip = resolve(host)[0]
            except socket.gaierror:
                ip = host  # If resolution fails, use the input as is
        
        # Perform the ping
        result = ping(ip, count=1, interval=1, timeout=2, privileged=False, payload = b'network-test-payload')
        
        return {
            'timestamp': datetime.datetime.utcnow().isoformat(),
            'target': host,
            'protocol': 'icmp',
            'status': 'success' if result.is_alive else 'failure',
            'response_time': result.avg_rtt if result.is_alive else None,
            'bytes_transmitted': result.packets_sent * 56  # Standard ICMP echo size
        }
    except Exception as e:
        return {
            'timestamp': datetime.datetime.utcnow().isoformat(),
            'target': host,
            'protocol': 'icmp',
            'status': 'failure',
            'response_time': None,
            'bytes_transmitted': None
        }

def write_csv_output(results: dict):
    """
    Write the results to stdout in CSV format.
    
    Args:
        results: Dictionary containing the check results
    """
    writer = csv.DictWriter(sys.stdout, 
                          fieldnames=['timestamp', 'target', 'protocol', 
                                    'status', 'response_time', 'bytes_transmitted'])
    writer.writerow(results)

def main():
    """Main entry point for the application."""
    if len(sys.argv) != 2:
        print("Usage: network-test <host>", file=sys.stderr)
        sys.exit(1)
    
    host = sys.argv[1]
    results = check_host(host)
    write_csv_output(results)

if __name__ == "__main__":
    main()