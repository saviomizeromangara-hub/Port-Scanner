import socket
from concurrent.futures import ThreadPoolExecutor
import errno
import json


def grab_banner(s):
    """Lit la bannière du service. Pour HTTP, envoie une requête si rien ne vient."""
    try:
        s.settimeout(1.0)
        try:
            data = s.recv(1024)
        except socket.timeout:
            s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            data = s.recv(1024)
        lines = data.decode(errors="ignore").strip().splitlines()
        return lines[0] if lines else ""
    except OSError:
        return ""


def scan_port(host, port, timeout=1.0):
    """Retourne (port, état, bannière). État : open / closed / filtered."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        code = s.connect_ex((host, port))
        if code == 0:
            return port, "open", grab_banner(s)
        if code == errno.ECONNREFUSED:
            return port, "closed", ""
        return port, "filtered", ""
    except OSError:
        return port, "filtered", ""
    finally:
        s.close()

def scan_host(host, ports, workers=100):
    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for port, state, banner in ex.map(lambda p: scan_port(host, p), ports):
            if state == "open":
                results.append({"port": port, "state": state, "banner": banner})
    return results

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Scanner de ports TCP")
    parser.add_argument("host")
    parser.add_argument("-p", "--ports", default="1-1024", help="ex: 1-1024")
    parser.add_argument("-o", "--output", help="fichier JSON de sortie")
    args = parser.parse_args()

    start, end = map(int, args.ports.split("-"))
    results = scan_host(args.host, range(start, end + 1))
    for r in results:
        print(f"{r['port']:>5}  {r['state']}  {r['banner']}")
    if args.output:
        with open(args.output, "w") as f:
            json.dump({"host": args.host, "results": results}, f, indent=2)