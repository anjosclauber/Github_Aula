import customtkinter as ctk
from tkinter import messagebox
from conexao import conectar

def cadastro_embalagem(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame, text="Cadastro de Embalagem", font=("Arial", 20)).pack(pady=20)

    lbl_tipo = ctk.CTkLabel(frame, text="Tipo de Embalagem:")
    lbl_tipo.pack()
    entry_tipo = ctk.CTkEntry(frame)
    entry_tipo.pack()

    lbl_tamanho = ctk.CTkLabel(frame, text="Tamanho:")
    lbl_tamanho.pack()
    entry_tamanho = ctk.CTkEntry(frame)
    entry_tamanho.pack()

    def salvar():
        tipo = entry_tipo.get()
        tamanho = entry_tamanho.get()
        if not tipo or not tamanho:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        conn = conectar()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO embalagem (tipo, tamanho) VALUES (%s, %s)"
            cursor.execute(query, (tipo, tamanho))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Sucesso", "Embalagem cadastrada com sucesso!")

    ctk.CTkButton(frame, text="Salvar", command=salvar).pack(pady=10)
