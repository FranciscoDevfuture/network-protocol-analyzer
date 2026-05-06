import socket

def get_banner(host, port):
    try:
        sock = socket.socket()
        sock.settimeout(2)
        sock.connect((host, port))

        banner = sock.recv(1024).decode().strip()
        sock.close()

        return banner
    except:
        return "Não identificado"