protocols = {
    80: "HTTP",
    443: "HTTPS",
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    110: "POP3",
    143: "IMAP"
}

def identify(port):
    return protocols.get(port, "Desconhecido")