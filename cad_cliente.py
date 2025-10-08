# cad_cliente.py
import customtkinter as ctk
from tkinter import messagebox, ttk
from PIL import Image
import os
from conexao import conectar

def cadastro_cliente(frame_conteudo, on_close=None, dados=None):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    frame_conteudo.grid_propagate(False)
    frame_conteudo.configure(fg_color="#d9d9d9")

    titulo = ctk.CTkLabel(frame_conteudo, text="Cadastro de Cliente", font=("Arial", 28, "bold"))
    titulo.place(x=775, y=285)

    frame_central = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
    frame_central.pack(expand=True, pady=40)

    # imagem
    frame_img = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_img.grid(row=0, column=0, padx=(20, 40), pady=10)
    try:
        diretorio_base = os.path.dirname(os.path.abspath(__file__))
        caminho_img = os.path.join(diretorio_base, "imagens", "cliente.png")
        img_user = ctk.CTkImage(light_image=Image.open(caminho_img), size=(160, 160))
        lbl_img = ctk.CTkLabel(frame_img, image=img_user, text="")
        lbl_img.pack()
    except:
        lbl_img = ctk.CTkLabel(frame_img, text="(Imagem)", width=250, height=250)
        lbl_img.pack()

    # formulario
    frame_form = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_form.grid(row=0, column=1, pady=10)

    entry_nome = ctk.CTkEntry(frame_form, placeholder_text="Nome", width=420)
    entry_nome.grid(row=0, column=0, pady=8)

    entry_cpf = ctk.CTkEntry(frame_form, placeholder_text="CPF", width=420)
    entry_cpf.grid(row=1, column=0, pady=8)

    entry_telefone = ctk.CTkEntry(frame_form, placeholder_text="Telefone", width=420)
    entry_telefone.grid(row=2, column=0, pady=8)

    entry_endereco = ctk.CTkEntry(frame_form, placeholder_text="Endereço", width=420)
    entry_endereco.grid(row=3, column=0, pady=8)

    entry_email = ctk.CTkEntry(frame_form, placeholder_text="Email", width=420)
    entry_email.grid(row=4, column=0, pady=8)

    if dados:
        entry_nome.insert(0, dados.get("nome",""))
        entry_cpf.insert(0, dados.get("cpf",""))
        entry_telefone.insert(0, dados.get("telefone",""))
        entry_endereco.insert(0, dados.get("endereco",""))
        entry_email.insert(0, dados.get("email",""))

    def gravar():
        nome = entry_nome.get().strip()
        cpf = entry_cpf.get().strip()
        telefone = entry_telefone.get().strip()
        endereco = entry_endereco.get().strip()
        email = entry_email.get().strip()
        if not nome or not cpf:
            messagebox.showwarning("Aviso", "Preencha pelo menos Nome e CPF!")
            return
        con = conectar()
        cur = con.cursor()
        try:
            cur.execute("SELECT id FROM cliente WHERE cpf=%s", (cpf,))
            existente = cur.fetchone()
            if existente:
                cur.execute("""
                    UPDATE cliente SET nome=%s, telefone=%s, endereco=%s, email=%s WHERE cpf=%s
                """, (nome, telefone, endereco, email, cpf))
                messagebox.showinfo("Atualizado", f"Cliente '{nome}' atualizado com sucesso!")
            else:
                cur.execute("""
                    INSERT INTO cliente (nome, cpf, telefone, endereco, email) VALUES (%s,%s,%s,%s,%s)
                """, (nome, cpf, telefone, endereco, email))
                messagebox.showinfo("Sucesso", f"Cliente '{nome}' cadastrado com sucesso!")
            con.commit()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gravar cliente: {e}")
        finally:
            con.close()
            limpar()

    def procurar():
        abrir_tela_procurar(frame_conteudo, entry_nome, entry_cpf, entry_telefone, entry_endereco, entry_email, on_close)

    def limpar():
        entry_nome.delete(0, "end")
        entry_cpf.delete(0, "end")
        entry_telefone.delete(0, "end")
        entry_endereco.delete(0, "end")
        entry_email.delete(0, "end")

    def sair():
        for widget in frame_conteudo.winfo_children():
            widget.destroy()
        if on_close:
            on_close()

    frame_botoes = ctk.CTkFrame(frame_form, fg_color="transparent")
    frame_botoes.grid(row=5, column=0, pady=(10,10))

    btn_gravar = ctk.CTkButton(frame_botoes, text="Gravar", width=120, command=gravar)
    btn_gravar.grid(row=0, column=0, padx=8)
    btn_procurar = ctk.CTkButton(frame_botoes, text="Procurar", width=120, command=procurar)
    btn_procurar.grid(row=0, column=1, padx=8)
    btn_limpar = ctk.CTkButton(frame_botoes, text="Limpar", width=120, command=limpar)
    btn_limpar.grid(row=0, column=2, padx=8)
    btn_sair = ctk.CTkButton(frame_botoes, text="Sair", width=120, command=sair, fg_color="red")
    btn_sair.grid(row=0, column=3, padx=8)


def abrir_tela_procurar(frame_conteudo, entry_nome, entry_cpf, entry_telefone, entry_endereco, entry_email, on_close=None):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    lbl = ctk.CTkLabel(frame_conteudo, text="Buscar Cliente", font=("Arial", 24, "bold"))
    lbl.pack(pady=10)

    entry_busca = ctk.CTkEntry(frame_conteudo, placeholder_text="Digite o nome do cliente", width=420)
    entry_busca.pack(pady=10)

    frame_tree = ctk.CTkFrame(frame_conteudo)
    frame_tree.pack(expand=True, fill="both", pady=10)

    columns = ("id","nome","cpf","telefone","endereco","email")
    tree = ttk.Treeview(frame_tree, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.capitalize())
        tree.column(col, width=150, anchor="center")
    tree.pack(side="left", fill="both", expand=True)

    scrollbar = ctk.CTkScrollbar(frame_tree, orientation="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscroll=scrollbar.set)

    def executar_busca(event=None):
        for i in tree.get_children():
            tree.delete(i)
        con = conectar()
        try:
            cur = con.cursor()
            cur.execute("SELECT id, nome, cpf, telefone, endereco, email FROM cliente WHERE nome LIKE %s", (f"%{entry_busca.get()}%",))
            for id_, nome, cpf, telefone, endereco, email in cur.fetchall():
                tree.insert("", "end", values=(id_, nome, cpf, telefone, endereco, email))
        finally:
            con.close()

    def selecionar(event=None):
        sel = tree.selection()
        if not sel:
            return
        item = tree.item(sel, "values")
        id_, nome, cpf, telefone, endereco, email = item
        cadastro_cliente(frame_conteudo, on_close=on_close, dados={
            "nome": nome, "cpf": cpf, "telefone": telefone, "endereco": endereco, "email": email
        })

    tree.bind("<Double-1>", selecionar)
    entry_busca.bind("<Return>", executar_busca)

    frame_botoes = ctk.CTkFrame(frame_conteudo)
    frame_botoes.pack(pady=10)

    btn_procurar = ctk.CTkButton(frame_botoes, text="Procurar", width=120, command=executar_busca)
    btn_procurar.grid(row=0, column=0, padx=8)
    btn_voltar = ctk.CTkButton(frame_botoes, text="Voltar", width=120, command=lambda: cadastro_cliente(frame_conteudo, on_close=on_close))
    btn_voltar.grid(row=0, column=1, padx=8)
