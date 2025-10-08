import customtkinter as ctk
from tkinter import messagebox, ttk
from PIL import Image
import mysql.connector
import os


# ================= CONEXÃO BANCO =================
def conectar():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="MAJu2022@",
        database="erp_sistema"
    )

# ================= TELA CADASTRO USUARIO =================
def cadastro_usuario(frame_conteudo, dados=None):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    frame_conteudo.grid_propagate(False)
    frame_conteudo.configure(fg_color="#d9d9d9")

    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Cadastro de Usuário",
        font=("Arial", 28, "bold")
    )
    titulo.place(x=775, y=285)

    frame_central = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
    frame_central.pack(expand=True)

    # -------- imagem --------
    frame_img = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_img.grid(row=0, column=0, padx=(20, 40), pady=10)

    try:
        diretorio_base = os.path.dirname(os.path.abspath(__file__))
        caminho_img = os.path.join(diretorio_base, "imagens", "usuario_lock.png")
        img_user = ctk.CTkImage(light_image=Image.open(caminho_img), size=(200, 200))
        lbl_img = ctk.CTkLabel(frame_img, image=img_user, text="")
        lbl_img.pack()
    except:
        lbl_img = ctk.CTkLabel(frame_img, text="(Imagem)", width=200, height=200)
        lbl_img.pack()

    # -------- formulário --------
    frame_form = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_form.grid(row=0, column=1, pady=10)

    entry_nome = ctk.CTkEntry(frame_form, placeholder_text="Nome", width=320)
    entry_nome.grid(row=0, column=0, pady=8)

    entry_login = ctk.CTkEntry(frame_form, placeholder_text="Login", width=320)
    entry_login.grid(row=1, column=0, pady=8)

    entry_senha = ctk.CTkEntry(frame_form, placeholder_text="Senha", show="*", width=320)
    entry_senha.grid(row=2, column=0, pady=8)

    combo_perfil = ctk.CTkOptionMenu(frame_form, values=["Master", "Administrador", "Usuário"], width=320)
    combo_perfil.set("Perfil")
    combo_perfil.grid(row=3, column=0, pady=8)

    # se veio dados do procurar → preencher formulário
    if dados:
        entry_nome.insert(0, dados["nome"])
        entry_login.insert(0, dados["login"])
        entry_senha.insert(0, dados["senha"])
        combo_perfil.set(dados["perfil"])

    # ================= FUNÇÕES =================
    def gravar():
        nome = entry_nome.get()
        login = entry_login.get()
        senha = entry_senha.get()
        perfil = combo_perfil.get()

        if not nome or not login or not senha or perfil == "Perfil":
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return

        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT id FROM usuario WHERE login=%s", (login,))
        existente = cur.fetchone()

        if existente:
            cur.execute("UPDATE usuario SET nome=%s, senha=%s, perfil=%s WHERE login=%s",
                        (nome, senha, perfil, login))
            messagebox.showinfo("Atualizado", f"Usuário {login} atualizado com sucesso!")
        else:
            cur.execute("INSERT INTO usuario (nome, login, senha, perfil) VALUES (%s, %s, %s, %s)",
                        (nome, login, senha, perfil))
            messagebox.showinfo("Sucesso", f"Usuário {nome} cadastrado com sucesso!")

        con.commit()
        con.close()

    def procurar():
        abrir_tela_procurar(
            frame_conteudo,
            entry_nome,
            entry_login,
            entry_senha,
            combo_perfil
        )

    def limpar():
        entry_nome.delete(0, "end")
        entry_login.delete(0, "end")
        entry_senha.delete(0, "end")
        combo_perfil.set("Perfil")

    def sair():
        for widget in frame_conteudo.winfo_children():
            widget.destroy()

    # -------- botões --------
    frame_botoes = ctk.CTkFrame(frame_form, fg_color="transparent")
    frame_botoes.grid(row=4, column=0, pady=(60, 10))

    btn_gravar = ctk.CTkButton(frame_botoes, text="Gravar", width=120, command=gravar,
                               fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_gravar.grid(row=0, column=0, padx=10)

    btn_procurar = ctk.CTkButton(frame_botoes, text="Procurar", width=120, command=procurar,
                                 fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_procurar.grid(row=0, column=1, padx=10)

    btn_limpar = ctk.CTkButton(frame_botoes, text="Limpar", width=120, command=limpar,
                               fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_limpar.grid(row=0, column=2, padx=10)

    btn_sair = ctk.CTkButton(frame_botoes, text="Sair", width=120, command=sair,
                             fg_color="red", hover_color="#cc0000")
    btn_sair.grid(row=0, column=3, padx=10)


# ================= TELA PROCURAR =================
def abrir_tela_procurar(frame_conteudo, entry_nome, entry_login, entry_senha, combo_perfil):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    lbl = ctk.CTkLabel(frame_conteudo, text="Buscar Usuário", font=("Arial", 24, "bold"))
    lbl.pack(pady=10)

    entry_busca = ctk.CTkEntry(frame_conteudo, placeholder_text="Digite o nome", width=320)
    entry_busca.pack(pady=10)

    frame_tree = ctk.CTkFrame(frame_conteudo)
    frame_tree.pack(expand=True, fill="both", pady=10)

    tree = ttk.Treeview(frame_tree, columns=("login", "perfil"), show="headings", height=10)
    tree.heading("login", text="Login")
    tree.heading("perfil", text="Perfil")
    tree.column("login", width=150, anchor="center")
    tree.column("perfil", width=120, anchor="center")
    tree.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # buscar no banco
    def executar_busca(event=None):
        for i in tree.get_children():
            tree.delete(i)

        con = conectar()
        try:
            cur = con.cursor()
            cur.execute(
                "SELECT nome, login, perfil, senha FROM usuario WHERE nome LIKE %s",
                (f"%{entry_busca.get()}%",)
            )
            for nome, login, perfil, senha in cur.fetchall():
                tree.insert("", "end", values=(login, perfil), tags=(nome, senha))
        finally:
            con.close()

    # abrir usuário selecionado
    def abrir_usuario():
        item = tree.selection()
        if not item:
            messagebox.showwarning("Aviso", "Selecione um usuário na lista!")
            return

        login = tree.item(item, "values")[0]
        perfil = tree.item(item, "values")[1]
        nome = tree.item(item, "tags")[0]
        senha = tree.item(item, "tags")[1]

        dados = {"nome": nome, "login": login, "senha": senha, "perfil": perfil}
        cadastro_usuario(frame_conteudo, dados)

    # enter no campo de busca faz a pesquisa
    entry_busca.bind("<Return>", executar_busca)
    # duplo clique na tree abre o usuário
    tree.bind("<Double-1>", lambda e: abrir_usuario())

    # -------- botões lado a lado --------
    frame_botoes = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
    frame_botoes.pack(pady=10)

    btn_abrir = ctk.CTkButton(frame_botoes, text="Abrir", command=abrir_usuario,
                              fg_color="#2e8bff", hover_color="#1c5fb8", width=120)
    btn_abrir.grid(row=0, column=0, padx=10)

    btn_buscar = ctk.CTkButton(frame_botoes, text="Buscar", command=executar_busca,
                               fg_color="#2e8bff", hover_color="#1c5fb8", width=120)
    btn_buscar.grid(row=0, column=1, padx=10)

    btn_sair = ctk.CTkButton(frame_botoes, text="Sair",
                             command=lambda: cadastro_usuario(frame_conteudo),
                             fg_color="red", hover_color="#cc0000", width=120)
    btn_sair.grid(row=0, column=2, padx=10)
