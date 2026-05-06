import customtkinter as ctk
from scanner.port_scanner import scan_ports
from scanner.protocol_detector import identify

PORTS = [21, 22, 25, 80, 110, 143, 443]

def iniciar_scan():
    host = entry.get()
    resultado_box.delete("0.0", "end")

    resultado_box.insert("end", "Escaneando...\n")
    app.update()  # força atualização da tela

    portas_abertas = scan_ports(host, PORTS)

    resultado_box.insert("end", "\n--- RESULTADO ---\n")

    if not portas_abertas:
        resultado_box.insert("end", "Nenhuma porta aberta encontrada.\n")
    else:
        for porta in portas_abertas:
            protocolo = identify(porta)
            resultado_box.insert("end", f"Porta {porta} → {protocolo}\n")


app = ctk.CTk()
app.title("Network Analyzer")
app.geometry("500x400")

entry = ctk.CTkEntry(app, placeholder_text="Digite o host")
entry.pack(pady=10)

botao = ctk.CTkButton(app, text="Escanear", command=iniciar_scan)
botao.pack(pady=10)

resultado_box = ctk.CTkTextbox(app, width=400, height=200)
resultado_box.pack(pady=10)

app.mainloop()