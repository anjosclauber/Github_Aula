import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_perfil(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Perfil", font=("Arial", 20)).pack(pady=20)

    lbl_nome = ctk.CTkLabel(frame, text="Nome do Perfil:")
    lbl_nome.pack()
    entry_nome = ctk.CTkEntry(frame)
    entry_nome.pack()

    def salvar():
        nome = entry_nome.get()
        if not nome:
            messagebox.showwarning("Atenção", "Digite o nome do perfil!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO perfil (nome) VALUES (%s)"
            cursor.execute(query, (nome,))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Perfil cadastrado com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
