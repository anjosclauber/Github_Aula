import os
import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import ERP_SISTEMA_FINAL.portaltkinter as portaltkinter  # seu portal

# Configurações globais
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Config MySQL
# DBCFG = dict(
#     host="127.0.0.1",
#     user="root",
#     password="MAJu2022@",
#     database="erp_sistema"
# )

# Função para garantir banco e tabela
# def init_db():
#     try:
#         conn = mysql.connector.connect(
#             host=DBCFG['host'],
#             user=DBCFG['user'],
#             password=DBCFG['password']
#         )
#         cursor = conn.cursor()
#         cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DBCFG['database']}")
#         conn.database = DBCFG['database']
#         cursor.execute("""
#         CREATE TABLE IF NOT EXISTS usuario (
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             nome VARCHAR(100) NOT NULL,
#             login VARCHAR(100) NOT NULL UNIQUE,
#             senha VARCHAR(100) NOT NULL,
#             perfil VARCHAR(50)
#         )
#         """)
#         conn.commit()
#         cursor.close()
#         conn.close()
#     except mysql.connector.Error as err:
#         messagebox.showerror("Erro MySQL", f"Erro ao conectar/criar banco: {err}")
#         return False
#     return True

# =================== Função de Login =================== #
def abrir_login():
    # if not init_db():
    #     return  # Sai se não conseguir criar banco

    # try:
    #     conn = mysql.connector.connect(**DBCFG)
    #     cursor = conn.cursor()
    # except mysql.connector.Error as err:
    #     messagebox.showerror("Erro MySQL", f"Erro ao conectar ao banco: {err}")
    #     return

    root = ctk.CTk()
    root.title("Login - Sistema")

    largura, altura = 350, 500
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (largura // 2)
    y = (screen_height // 2) - (altura // 2)
    root.geometry(f"{largura}x{altura}+{x}+{y}")
    root.resizable(False, False)

    # def verificar_login(event=None):
        # usuario = entry_user.get()
        # senha = entry_pass.get()
        # cursor.execute("SELECT * FROM usuario WHERE login=%s AND senha=%s", (usuario, senha))
        # resultado = cursor.fetchone()
        # if resultado:
        #     root.destroy()
        #     portal.abrir_portal()
        # else:
        #     messagebox.showerror("Erro", "Usuário não cadastrado ou senha incorreta.")

    def sair():
        root.destroy()

    frame = ctk.CTkFrame(root, corner_radius=15)
    frame.pack(expand=True, fill="both", padx=20, pady=20)

    # Logo
    try:
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_logo = os.path.join(pasta_atual, "imagens\\Logo_Login.png")
        img = Image.open(caminho_logo)
        img = img.resize((150, 150), Image.Resampling.LANCZOS)
        logo_img = ImageTk.PhotoImage(img)
        lbl_logo = ctk.CTkLabel(frame, image=logo_img, text="")
        lbl_logo.image = logo_img
        lbl_logo.pack(pady=(5, 5))
    except Exception as e:
        print("Erro ao carregar logo:", e)

    ctk.CTkLabel(
        frame,
        text="Bem-vindo! \nFaça login para acessar o sistema.",
        font=("Arial", 16),
        text_color="#88847D"
    ).pack(pady=(20, 20))

    entry_user = ctk.CTkEntry(frame, placeholder_text="Usuário", width=200)
    entry_user.pack(pady=10)
    entry_pass = ctk.CTkEntry(frame, placeholder_text="Senha", show="*", width=200)
    entry_pass.pack(pady=10)
    # entry_pass.bind("<Return>", verificar_login)
    # entry_pass.bind("<KP_Enter>", verificar_login)

    # ctk.CTkButton(frame, text="Entrar", command=verificar_login, width=200).pack(pady=10)
    ctk.CTkButton(frame, text="Sair", command=sair, fg_color="#DB8F0B", hover_color="#9B6406", width=200).pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    abrir_login()
