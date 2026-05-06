import socket

def scan_port(host, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False


def scan_ports(host, ports):
    open_ports = []

    for port in ports:
        if scan_port(host, port):
            open_ports.append(port)

    return open_ports