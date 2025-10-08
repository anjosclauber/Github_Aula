import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_bairro(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Bairro", font=("Arial", 20)).pack(pady=20)

    lbl_nome = ctk.CTkLabel(frame, text="Nome do Bairro:")
    lbl_nome.pack()
    entry_nome = ctk.CTkEntry(frame)
    entry_nome.pack()

    def salvar():
        nome = entry_nome.get()
        if not nome:
            messagebox.showwarning("Atenção", "Digite o nome do bairro!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO bairro (nome) VALUES (%s)"
            cursor.execute(query, (nome,))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Bairro cadastrado com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
