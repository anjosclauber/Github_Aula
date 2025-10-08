import customtkinter as ctk
from tkinter import messagebox, ttk
from PIL import Image
import os
from db import conectar

def cadastro_produto(frame_conteudo):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    frame_conteudo.grid_propagate(False)
    frame_conteudo.configure(fg_color="#d9d9d9")

    titulo = ctk.CTkLabel(frame_conteudo, text="Cadastro de Produto", font=("Arial", 28, "bold"))
    titulo.place(x=500, y=50)

    frame_central = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
    frame_central.pack(expand=True, fill="both")

    # -------- imagem --------
    frame_img = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_img.grid(row=0, column=0, padx=(20, 40), pady=10, sticky="n")

    try:
        diretorio_base = os.path.dirname(os.path.abspath(__file__))
        caminho_img = os.path.join(diretorio_base, "imagens", "produto.png")
        img = ctk.CTkImage(light_image=Image.open(caminho_img), size=(200, 200))
        lbl_img = ctk.CTkLabel(frame_img, image=img, text="")
        lbl_img.pack()
    except:
        lbl_img = ctk.CTkLabel(frame_img, text="(Imagem)", width=200, height=200)
        lbl_img.pack()

    # -------- formulário --------
    frame_form = ctk.CTkFrame(frame_central, fg_color="transparent")
    frame_form.grid(row=0, column=1, pady=10, sticky="n")

    entry_descricao = ctk.CTkEntry(frame_form, placeholder_text="Descrição", width=320)
    entry_descricao.grid(row=0, column=0, pady=5)

    combo_fornecedor = ctk.CTkOptionMenu(frame_form, values=[], width=320)
    combo_fornecedor.set("Fornecedor")
    combo_fornecedor.grid(row=1, column=0, pady=5)

    combo_clm = ctk.CTkOptionMenu(frame_form, values=[], width=320)
    combo_clm.set("CLM")
    combo_clm.grid(row=2, column=0, pady=5)

    entry_cod_barra = ctk.CTkEntry(frame_form, placeholder_text="Código de Barras", width=320)
    entry_cod_barra.grid(row=3, column=0, pady=5)

    combo_emb = ctk.CTkOptionMenu(frame_form, values=[], width=320)
    combo_emb.set("Embalagem")
    combo_emb.grid(row=4, column=0, pady=5)

    entry_pcusto = ctk.CTkEntry(frame_form, placeholder_text="Preço de Custo", width=320)
    entry_pcusto.grid(row=5, column=0, pady=5)

    entry_marg = ctk.CTkEntry(frame_form, placeholder_text="Margem (%)", width=320)
    entry_marg.grid(row=6, column=0, pady=5)

    entry_pvenda = ctk.CTkEntry(frame_form, placeholder_text="Preço de Venda", width=320)
    entry_pvenda.grid(row=7, column=0, pady=5)

    combo_status = ctk.CTkOptionMenu(frame_form, values=["Ativo", "Inativo"], width=320)
    combo_status.set("Status")
    combo_status.grid(row=8, column=0, pady=5)

    combo_tipo = ctk.CTkOptionMenu(frame_form, values=["Normal", "Especial"], width=320)
    combo_tipo.set("Tipo")
    combo_tipo.grid(row=9, column=0, pady=5)

    var_fracionado = ctk.StringVar(value="Não")
    combo_fracionado = ctk.CTkOptionMenu(frame_form, values=["Sim", "Não"], width=320, variable=var_fracionado)
    combo_fracionado.set("Fracionado")
    combo_fracionado.grid(row=10, column=0, pady=5)

    var_balanca = ctk.StringVar(value="Não")
    combo_balanca = ctk.CTkOptionMenu(frame_form, values=["Sim", "Não"], width=320, variable=var_balanca)
    combo_balanca.set("Balança")
    combo_balanca.grid(row=11, column=0, pady=5)

    entry_armazenagem = ctk.CTkEntry(frame_form, placeholder_text="Armazenagem", width=320)
    entry_armazenagem.grid(row=12, column=0, pady=5)

    entry_estoque = ctk.CTkEntry(frame_form, placeholder_text="Estoque", width=320)
    entry_estoque.grid(row=13, column=0, pady=5)

    entry_descricao_extra = ctk.CTkEntry(frame_form, placeholder_text="Descrição Extra", width=320)
    entry_descricao_extra.grid(row=14, column=0, pady=5)

    # ================= FUNÇÕES =================
    def carregar_options():
        con = conectar()
        cur = con.cursor()
        # Fornecedor
        cur.execute("SELECT nome FROM fornecedor ORDER BY nome")
        fornecedores = [f[0] for f in cur.fetchall()]
        combo_fornecedor.configure(values=fornecedores)
        # CLM
        cur.execute("SELECT descricao FROM clm ORDER BY descricao")
        clms = [c[0] for c in cur.fetchall()]
        combo_clm.configure(values=clms)
        # Embalagem
        cur.execute("SELECT descricao FROM embalagem ORDER BY descricao")
        emb = [e[0] for e in cur.fetchall()]
        combo_emb.configure(values=emb)
        con.close()

    carregar_options()

    def gravar():
        descricao = entry_descricao.get()
        fornecedor = combo_fornecedor.get()
        clm = combo_clm.get()
        cod_barra = entry_cod_barra.get()
        emb = combo_emb.get()
        pcusto = entry_pcusto.get()
        marg = entry_marg.get()
        pvenda = entry_pvenda.get()
        status = combo_status.get()
        tipo = combo_tipo.get()
        fracionado = combo_fracionado.get()
        balanca = combo_balanca.get()
        armazenagem = entry_armazenagem.get()
        estoque = entry_estoque.get()
        descricao_extra = entry_descricao_extra.get()

        if not descricao or fornecedor == "Fornecedor":
            messagebox.showwarning("Aviso", "Preencha pelo menos Descrição e Fornecedor!")
            return

        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT id FROM produto WHERE descricao=%s", (descricao,))
        existente = cur.fetchone()

        if existente:
            cur.execute("""
                UPDATE produto SET fornecedor=%s, clm=%s, cod_barra=%s, emb=%s,
                pcusto=%s, marg=%s, pvenda=%s, status=%s, tipo=%s,
                fracionado=%s, balanca=%s, armazenagem=%s, estoque=%s, descricao_extra=%s
                WHERE descricao=%s
            """, (fornecedor, clm, cod_barra, emb, pcusto, marg, pvenda,
                  status, tipo, fracionado, balanca, armazenagem, estoque, descricao_extra, descricao))
            messagebox.showinfo("Atualizado", f"Produto '{descricao}' atualizado com sucesso!")
        else:
            cur.execute("""
                INSERT INTO produto (descricao, fornecedor, clm, cod_barra, emb,
                pcusto, marg, pvenda, status, tipo, fracionado, balanca,
                armazenagem, estoque, descricao_extra)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (descricao, fornecedor, clm, cod_barra, emb,
                  pcusto, marg, pvenda, status, tipo, fracionado, balanca,
                  armazenagem, estoque, descricao_extra))
            messagebox.showinfo("Sucesso", f"Produto '{descricao}' cadastrado com sucesso!")

        con.commit()
        con.close()
        limpar()

    def procurar():
        abrir_tela_procurar(frame_conteudo, entry_descricao, combo_fornecedor, combo_clm, entry_cod_barra,
                            combo_emb, entry_pcusto, entry_marg, entry_pvenda, combo_status, combo_tipo,
                            combo_fracionado, combo_balanca, entry_armazenagem, entry_estoque, entry_descricao_extra)

    def limpar():
        entry_descricao.delete(0, "end")
        combo_fornecedor.set("Fornecedor")
        combo_clm.set("CLM")
        entry_cod_barra.delete(0, "end")
        combo_emb.set("Embalagem")
        entry_pcusto.delete(0, "end")
        entry_marg.delete(0, "end")
        entry_pvenda.delete(0, "end")
        combo_status.set("Status")
        combo_tipo.set("Tipo")
        combo_fracionado.set("Fracionado")
        combo_balanca.set("Balança")
        entry_armazenagem.delete(0, "end")
        entry_estoque.delete(0, "end")
        entry_descricao_extra.delete(0, "end")

    def sair():
        for widget in frame_conteudo.winfo_children():
            widget.destroy()

    # -------- botões --------
    frame_botoes = ctk.CTkFrame(frame_form, fg_color="transparent")
    frame_botoes.grid(row=15, column=0, pady=(20, 10))

    btn_gravar = ctk.CTkButton(frame_botoes, text="Gravar", width=120, command=gravar,
                               fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_gravar.grid(row=0, column=0, padx=5)

    btn_procurar = ctk.CTkButton(frame_botoes, text="Procurar", width=120, command=procurar,
                                 fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_procurar.grid(row=0, column=1, padx=5)

    btn_limpar = ctk.CTkButton(frame_botoes, text="Limpar", width=120, command=limpar,
                               fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_limpar.grid(row=0, column=2, padx=5)

    btn_sair = ctk.CTkButton(frame_botoes, text="Sair", width=120, command=sair,
                             fg_color="red", hover_color="#cc0000")
    btn_sair.grid(row=0, column=3, padx=5)

# ================= TELA PROCURAR =================
def abrir_tela_procurar(frame_conteudo, entry_descricao, combo_fornecedor, combo_clm, entry_cod_barra,
                        combo_emb, entry_pcusto, entry_marg, entry_pvenda, combo_status, combo_tipo,
                        combo_fracionado, combo_balanca, entry_armazenagem, entry_estoque, entry_descricao_extra):
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    lbl = ctk.CTkLabel(frame_conteudo, text="Buscar Produto", font=("Arial", 24, "bold"))
    lbl.pack(pady=10)

    entry_busca = ctk.CTkEntry(frame_conteudo, placeholder_text="Digite a descrição do produto", width=320)
    entry_busca.pack(pady=10)

    frame_tree = ctk.CTkFrame(frame_conteudo)
    frame_tree.pack(expand=True, fill="both", pady=10)

    columns = ("descricao", "fornecedor", "clm", "cod_barra", "emb", "pcusto", "marg", "pvenda", "status",
               "tipo", "fracionado", "balanca", "armazenagem", "estoque", "descricao_extra")
    tree = ttk.Treeview(frame_tree, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.capitalize())
        tree.column(col, width=100, anchor="center")
    tree.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    def executar_busca():
        for i in tree.get_children():
            tree.delete(i)
        con = conectar()
        try:
            cur = con.cursor()
            cur.execute("SELECT descricao, fornecedor, clm, cod_barra, emb, pcusto, marg, pvenda, status, tipo,"
                        "fracionado, balanca, armazenagem, estoque, descricao_extra FROM produto WHERE descricao LIKE %s",
                        (f"%{entry_busca.get()}%",))
            for row in cur.fetchall():
                tree.insert("", "end", values=row)
        finally:
            con.close()

    def selecionar(event):
        item = tree.selection()
        if not item:
            return
        row = tree.item(item, "values")
        entry_descricao.delete(0, "end")
        entry_descricao.insert(0, row[0])
        combo_fornecedor.set(row[1])
        combo_clm.set(row[2])
        entry_cod_barra.delete(0, "end")
        entry_cod_barra.insert(0, row[3])
        combo_emb.set(row[4])
        entry_pcusto.delete(0, "end")
        entry_pcusto.insert(0, row[5])
        entry_marg.delete(0, "end")
        entry_marg.insert(0, row[6])
        entry_pvenda.delete(0, "end")
        entry_pvenda.insert(0, row[7])
        combo_status.set(row[8])
        combo_tipo.set(row[9])
        combo_fracionado.set(row[10])
        combo_balanca.set(row[11])
        entry_armazenagem.delete(0, "end")
        entry_armazenagem.insert(0, row[12])
        entry_estoque.delete(0, "end")
        entry_estoque.insert(0, row[13])
        entry_descricao_extra.delete(0, "end")
        entry_descricao_extra.insert(0, row[14])

        cadastro_produto(frame_conteudo)

    tree.bind("<Double-1>", selecionar)

    btn_buscar = ctk.CTkButton(frame_conteudo, text="Procurar", command=executar_busca,
                               fg_color="#2e8bff", hover_color="#1c5fb8")
    btn_buscar.pack(pady=10)

    btn_sair = ctk.CTkButton(frame_conteudo, text="Voltar",
                             command=lambda: cadastro_produto(frame_conteudo),
                             fg_color="red", hover_color="#cc0000")
    btn_sair.pack(pady=10)
