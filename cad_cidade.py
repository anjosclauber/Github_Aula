import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_cidade(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Cidade", font=("Arial", 20)).pack(pady=20)

    lbl_nome = ctk.CTkLabel(frame, text="Nome da Cidade:")
    lbl_nome.pack()
    entry_nome = ctk.CTkEntry(frame)
    entry_nome.pack()

    lbl_uf = ctk.CTkLabel(frame, text="UF:")
    lbl_uf.pack()
    entry_uf = ctk.CTkEntry(frame)
    entry_uf.pack()

    def salvar():
        nome = entry_nome.get()
        uf = entry_uf.get()
        if not nome or not uf:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO cidade (nome, uf) VALUES (%s, %s)"
            cursor.execute(query, (nome, uf))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Cidade cadastrada com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
