import os
import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image
from tkinter import messagebox
import mysql.connector
import portal as portal  # seu portal

# Configurações globais
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Conexão MySQL
try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="",
        database="erp_sistema"
    )
    cursor = conn.cursor()
except mysql.connector.Error as err:
    messagebox.showerror("Erro MySQL", f"Erro ao conectar ao banco: {err}")
    exit()


# ======================= FUNÇÕES DE MOVER/REDIMENSIONAR =======================
def make_draggable(widget):
    def on_drag_start(event):
        widget._drag_start_x = event.x
        widget._drag_start_y = event.y

    def on_drag_motion(event):
        dx = event.x - widget._drag_start_x
        dy = event.y - widget._drag_start_y
        x = widget.winfo_x() + dx
        y = widget.winfo_y() + dy
        widget.place(x=x, y=y)

    def on_scroll(event):
        # scroll aumenta/diminui tamanho
        w = widget.winfo_width()
        h = widget.winfo_height()
        if event.delta > 0:  # aumentar
            widget.configure(width=w + 10, height=h + 10)
        else:  # diminuir
            widget.configure(width=max(20, w - 10), height=max(20, h - 10))

    widget.bind("<Button-1>", on_drag_start)
    widget.bind("<B1-Motion>", on_drag_motion)
    widget.bind("<MouseWheel>", on_scroll)


# ======================= LOGIN =======================
def abrir_login():
    root = ctk.CTk()
    root.title("Login - Sistema")

    largura, altura = 350, 470
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (largura // 2)
    y = (screen_height // 2) - (altura // 2)
    root.geometry(f"{largura}x{altura}+{x}+{y}")
    root.resizable(True, True)

    # ---------------- Função de login ----------------
    def verificar_login(event=None):
        usuario = entry_user.get()
        senha = entry_pass.get()
        cursor.execute("SELECT * FROM usuario WHERE Login=%s AND Senha=%s", (usuario, senha))
        resultado = cursor.fetchone()
        if resultado:
            root.destroy()
            portal.abrir_portal()
        else:
            messagebox.showerror("Erro", "Usuário não cadastrado ou senha incorreta.")

    # ---------------- Função de sair ----------------
    def sair():
        root.destroy()

    # Frame principal
    frame = ctk.CTkFrame(root, corner_radius=15, width=330, height=450)
    frame.place(x=10, y=10)

    # ---------------- Logo ----------------
    try:
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_logo = os.path.join(pasta_atual, "imagens", "Logo_Login.png")
        img = Image.open(caminho_logo)
        logo_img = CTkImage(light_image=img, dark_image=img, size=(260, 230))
        lbl_logo = ctk.CTkLabel(frame, image=logo_img, text="", width=340, height=190)
        lbl_logo.place(x=3, y=1)
        make_draggable(lbl_logo)
    except Exception as e:
        print("Erro ao carregar logo:", e)

    # ---------------- Frase de boas-vindas ----------------
    lbl_welcome = ctk.CTkLabel(
        frame,
        text="Bem-vindo! \nFaça login para acessar o sistema.",
        font=("Arial", 16, "bold"),
        text_color="#88847D",
        width=250,
        height=50
    )
    lbl_welcome.place(x=45, y=160)
    make_draggable(lbl_welcome)

    # ---------------- Entradas ----------------
    entry_user = ctk.CTkEntry(frame, placeholder_text="Usuário", width=200, height=35, corner_radius=11)
    entry_user.place(x=70, y=240)
    make_draggable(entry_user)

    entry_pass = ctk.CTkEntry(frame, placeholder_text="Senha", show="*", width=200, height=35, corner_radius=11)
    entry_pass.place(x=70, y=280)
    entry_pass.bind("<Return>", verificar_login)
    entry_pass.bind("<KP_Enter>", verificar_login)
    make_draggable(entry_pass)

    # ---------------- Botões ----------------
    btn_entrar = ctk.CTkButton(
        frame,
        text="Entrar",
        command=verificar_login,
        corner_radius=11,
        fg_color="#2e8bff",   # cor corrigida
        hover_color="#1c5fb8",
        width=200,
        height=35
    )
    btn_entrar.place(x=70, y=330)
    make_draggable(btn_entrar)

    btn_sair = ctk.CTkButton(
        frame,
        text="Sair",
        command=sair,
        corner_radius=11,
        fg_color="red",
        hover_color="#cc0000",
        width=200,
        height=35
    )
    btn_sair.place(x=70, y=370)
    make_draggable(btn_sair)

    root.mainloop()


# Testar
if __name__ == "__main__":
    abrir_login()
