import socket
from concurrent.futures import ThreadPoolExecutor


def scan_port(host, port, timeout=1.0):
    """Retourne (port, True) si le port est ouvert, sinon (port, False)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            return port, s.connect_ex((host, port)) == 0
    except OSError:
        return port, False

def scan_host(host, ports, workers=100):
    open_ports = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for port, is_open in ex.map(lambda p: scan_port(host, p), ports):
            if is_open:
                open_ports.append(port)
    return sorted(open_ports)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Scanner de ports TCP")
    parser.add_argument("host")
    parser.add_argument("-p", "--ports", default="1-1024", help="ex: 1-1024")
    args = parser.parse_args()

    start, end = map(int, args.ports.split("-"))
    result = scan_host(args.host, range(start, end + 1))
    print(f"Ports ouverts sur {args.host} : {result}")