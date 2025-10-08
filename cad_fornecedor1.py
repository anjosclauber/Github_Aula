import tkinter as tk
from tkinter import messagebox
import mysql.connector

DBCFG = dict(
    host="127.0.0.1",
    user="root",
    password="MAJu2022@",
    database="erp_sistema",
)

def cadastro_fornecedor():
    win = tk.Toplevel()
    win.title("Cadastro de Fornecedor")
    win.geometry("450x300")

    tk.Label(win, text="Nome do Fornecedor").pack(pady=10)
    entry_nome = tk.Entry(win)
    entry_nome.pack(pady=5)

    tk.Label(win, text="CNPJ").pack(pady=5)
    entry_cnpj = tk.Entry(win)
    entry_cnpj.pack(pady=5)

    tk.Label(win, text="Telefone").pack(pady=5)
    entry_tel = tk.Entry(win)
    entry_tel.pack(pady=5)

    def salvar():
        nome = entry_nome.get().strip()
        cnpj = entry_cnpj.get().strip()
        tel = entry_tel.get().strip()
        if not nome:
            messagebox.showwarning("Atenção", "Informe o nome do fornecedor")
            return
        try:
            conn = mysql.connector.connect(**DBCFG)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO fornecedor (nome, cnpj, telefone) VALUES (%s,%s,%s)",
                (nome, cnpj or None, tel or None)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Fornecedor cadastrado!")
            entry_nome.delete(0, tk.END)
            entry_cnpj.delete(0, tk.END)
            entry_tel.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao cadastrar: {e}")

    tk.Button(win, text="Salvar", command=salvar).pack(pady=15)
