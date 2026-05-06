import socket

def http_request(host):
    try:
        sock = socket.socket()
        sock.connect((host, 80))

        request = f"GET / HTTP/1.1\r\nHost: {host}\r\n\r\n"
        sock.send(request.encode())

        response = sock.recv(2048).decode(errors="ignore")
        sock.close()

        return response[:300]  # limita resposta
    except:
        return "Erro na requisição HTTP"