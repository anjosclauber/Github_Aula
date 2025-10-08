import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_vendedor(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Vendedor", font=("Arial", 20)).pack(pady=20)

    lbl_nome = ctk.CTkLabel(frame, text="Nome do Vendedor:")
    lbl_nome.pack()
    entry_nome = ctk.CTkEntry(frame)
    entry_nome.pack()

    lbl_email = ctk.CTkLabel(frame, text="Email:")
    lbl_email.pack()
    entry_email = ctk.CTkEntry(frame)
    entry_email.pack()

    def salvar():
        nome = entry_nome.get()
        email = entry_email.get()
        if not nome or not email:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO vendedor (nome, email) VALUES (%s, %s)"
            cursor.execute(query, (nome, email))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Vendedor cadastrado com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
