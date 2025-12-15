import socket
import sys

def host_up(target, probe_ports=(80, 443, 22)):
    for port in probe_ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(0.5)
                if sock.connect_ex((target, port)) == 0:
                    return True
        except:
            pass
    return False


def scan(target, ports):
    print(f"\nScanning target: {target}")

    if not host_up(target):
        print("[!] Host did not respond to probes — scanning anyway\n")
    else:
        print("[+] Host is up\n")

    print("[+] Starting port scan...\n")

    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(1)
                if sock.connect_ex((target, port)) == 0:
                    print(f"[+] Port {port} OPEN")
        except socket.error:
            pass


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 scanner.py <target> <ports>")
        print("Example: python3 scanner.py 127.0.0.1 22,80,443")
        sys.exit(1)

    target = sys.argv[1]
    ports = [int(p.strip()) for p in sys.argv[2].split(",")]

    scan(target, ports)
