import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_fornecedor(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Fornecedor", font=("Arial", 20)).pack(pady=20)

    lbl_nome = ctk.CTkLabel(frame, text="Nome do Fornecedor:")
    lbl_nome.pack()
    entry_nome = ctk.CTkEntry(frame)
    entry_nome.pack()

    lbl_cnpj = ctk.CTkLabel(frame, text="CNPJ:")
    lbl_cnpj.pack()
    entry_cnpj = ctk.CTkEntry(frame)
    entry_cnpj.pack()

    def salvar():
        nome = entry_nome.get()
        cnpj = entry_cnpj.get()
        if not nome or not cnpj:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO fornecedor (nome, cnpj) VALUES (%s, %s)"
            cursor.execute(query, (nome, cnpj))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Fornecedor cadastrado com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
