import customtkinter as ctk
from tkinter import messagebox
import mysql.connector

# Configuração do banco MySQL
DBCFG = dict(
    host="127.0.0.1",
    user="root",
    password="MAJu2022@",
    database="erp_sistema",
)

# Garante que a tabela exista
def init_db():
    conn = mysql.connector.connect(**DBCFG)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS perfil (
            id INT AUTO_INCREMENT PRIMARY KEY,
            perfil VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Função principal de cadastro
def cadastro_perfil(parent_window=None):
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")

    win = ctk.CTkToplevel(parent_window)
    win.title("Cadastro de Perfil")
    win.resizable(False, False)

    # --- Centralizar janela ---
    largura, altura = 400, 200
    x = (win.winfo_screenwidth() // 2) - (largura // 2)
    y = (win.winfo_screenheight() // 2) - (altura // 2)
    win.geometry(f"{largura}x{altura}+{x}+{y}")

    if parent_window:
        win.transient(parent_window)  # mantém acima do portal
        win.grab_set()                # bloqueia interação com o portal até fechar
        win.focus_force()             # força foco na janela

    # ---------- Campo de Entrada ----------
    entry_perfil = ctk.CTkEntry(win, placeholder_text="Digite o perfil", width=250)
    entry_perfil.pack(pady=30)

    # ---------- Funções ----------
    def salvar():
        perfil = entry_perfil.get().strip()

        if not perfil:
            messagebox.showwarning("Aviso", "Digite um perfil!")
            return

        try:
            conn = mysql.connector.connect(**DBCFG)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO perfil (perfil) VALUES (%s)", (perfil,))
            conn.commit()
            conn.close()

            messagebox.showinfo("Sucesso", "Perfil cadastrado com sucesso!")
            entry_perfil.delete(0, "end")

        except mysql.connector.Error as err:
            messagebox.showerror("Erro", f"Erro ao cadastrar: {err}")

    # ---------- Botões ----------
    frame_botoes = ctk.CTkFrame(win, fg_color="transparent")
    frame_botoes.pack(pady=20)

    btn_gravar = ctk.CTkButton(frame_botoes, text="Gravar", command=salvar, width=100)
    btn_gravar.pack(side="left", padx=10)

    btn_sair = ctk.CTkButton(frame_botoes, text="Sair", command=win.destroy, width=100)
    btn_sair.pack(side="left", padx=10)

# Garante tabela no banco
init_db()
