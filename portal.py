import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from conexao import conectar

# Importa todos os cadastros
from cad_produto import cadastro_produto
from cad_cliente import cadastro_cliente
from cad_fornecedor import cadastro_fornecedor
from cad_perfil import cadastro_perfil
from cad_usuario import cadastro_usuario
from cad_clm import cadastro_clm
from cad_emb import cadastro_embalagem
from cad_vendedor import cadastro_vendedor

# ==================== Login com Banco ==================== #
def autenticar_usuario(usuario, senha):
    """
    Faz autenticação do usuário no banco MySQL.
    Busca na tabela usuario os campos nome e perfil_id.
    """
    try:
        conn = conectar()
        if not conn:
            return None
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT u.nome, p.nome AS perfil
            FROM usuario u
            LEFT JOIN perfil p ON u.perfil_id = p.id
            WHERE u.login = %s AND u.senha = %s
        """
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()
        cursor.close()
        conn.close()
        return resultado
    except Exception as e:
        messagebox.showerror("Erro", f"Erro na autenticação: {e}")
        return None

# ==================== Portal ==================== #
def abrir_portal(usuario_logado="Administrador", perfil="Master"):
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    root.title("Portal NexusERP")
    root.geometry("1280x720")
    root.state("zoomed")

    # ---------- Grid principal ----------
    root.grid_rowconfigure(0, weight=1)
    root.grid_rowconfigure(1, weight=0)
    root.grid_columnconfigure(0, weight=0)
    root.grid_columnconfigure(1, weight=0)
    root.grid_columnconfigure(2, weight=1)

    # ---------- Frames ----------
    MENU_WIDTH = 260
    SUBMENU_WIDTH = 260
    frame_menu = ctk.CTkFrame(root, corner_radius=0, width=MENU_WIDTH)
    frame_menu.grid(row=0, column=0, sticky="ns")
    frame_submenu = ctk.CTkFrame(root, corner_radius=0, width=SUBMENU_WIDTH)
    frame_submenu.grid(row=0, column=1, sticky="ns")
    frame_conteudo = ctk.CTkFrame(root)
    frame_conteudo.grid(row=0, column=2, sticky="nsew")
    frame_conteudo.grid_rowconfigure(0, weight=1)
    frame_conteudo.grid_columnconfigure(0, weight=1)

    # ---------- Fundo marca d'água ----------
    fundo = ctk.CTkLabel(frame_conteudo, text="")
    fundo.grid(row=0, column=0, sticky="nsew")
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_img = os.path.join(pasta_atual, "imagens","Marca_dagua.png")
    bg_original = None
    if os.path.exists(caminho_img):
        bg_original = Image.open(caminho_img)
    else:
        fundo.configure(text="Imagem de fundo não encontrada", font=("Arial", 20))

    lbl_logo_pequena = ctk.CTkLabel(frame_menu, text="")
    lbl_logo_pequena.pack_forget()

    def atualizar_fundo(event=None):
        if bg_original:
            largura = frame_conteudo.winfo_width()
            altura = frame_conteudo.winfo_height()
            if largura > 0 and altura > 0:
                img_resized = bg_original.resize((largura, altura), Image.Resampling.LANCZOS)
                bg_img = ImageTk.PhotoImage(img_resized)
                fundo.configure(image=bg_img)
                fundo.image = bg_img

    frame_conteudo.bind("<Configure>", atualizar_fundo)

    # ---------- Controle de menus ----------
    menu_ativo = None
    submenu_aberto = None
    submenu_ativo_btn = None

    def resetar_para_inicial():
        nonlocal submenu_aberto, menu_ativo, submenu_ativo_btn
        for widget in frame_submenu.winfo_children():
            widget.destroy()
        submenu_aberto = None
        menu_ativo = None
        submenu_ativo_btn = None
        fundo.grid()
        atualizar_fundo()
        lbl_logo_pequena.pack_forget()
        for widget in frame_conteudo.winfo_children():
            if widget not in (fundo,):
                widget.destroy()

    def toggle_submenu(nome_menu, opcoes, btn_menu):
        nonlocal menu_ativo, submenu_aberto, submenu_ativo_btn
        if submenu_aberto == nome_menu:
            resetar_para_inicial()
            btn_menu.configure(fg_color="#757575")
            return

        for widget in frame_submenu.winfo_children():
            widget.destroy()
        for widget in frame_menu.winfo_children():
            if isinstance(widget, ctk.CTkButton) and widget.cget("text") != "Sair":
                widget.configure(fg_color="#757575")
        btn_menu.configure(fg_color="#1E90FF")
        submenu_ativo_btn = None
        submenu_aberto = nome_menu
        menu_ativo = btn_menu

        for label, comando in opcoes:
            s_btn = ctk.CTkButton(frame_submenu, text=label, fg_color="#757575", hover_color="#4682B4")
            def comando_wrapper(c=comando, btn=s_btn):
                fundo.grid_remove()
                if bg_original:
                    img_small = bg_original.resize((200, 200), Image.Resampling.LANCZOS)
                    logo_small = ImageTk.PhotoImage(img_small)
                    lbl_logo_pequena.configure(image=logo_small)
                    lbl_logo_pequena.image = logo_small
                    lbl_logo_pequena.pack(side="bottom", pady=20)
                for widget in frame_conteudo.winfo_children():
                    if widget not in (fundo,):
                        widget.destroy()
                c(frame_conteudo)
                nonlocal submenu_ativo_btn
                if submenu_ativo_btn:
                    submenu_ativo_btn.configure(fg_color="#757575")
                btn.configure(fg_color="#1E90FF")
                submenu_ativo_btn = btn
            s_btn.configure(command=comando_wrapper)
            s_btn.pack(fill="x", pady=2, padx=5)

    def criar_botao_menu(nome, opcoes):
        if nome == "Sair":
            btn = ctk.CTkButton(frame_menu, text=nome, fg_color="red", hover_color="darkred", command=root.destroy)
            btn.pack(fill="x", pady=5, padx=5)
            return
        btn = ctk.CTkButton(frame_menu, text=nome, fg_color="#757575",
                            hover_color="#4682B4",
                            command=lambda: toggle_submenu(nome, opcoes, btn))
        btn.pack(fill="x", pady=5, padx=5)

    # ---------- Menus ----------
    opcoes_cadastro = [
        ("Bairro", lambda frame: messagebox.showinfo("Info", "Cadastro de Bairro")),
        ("Cidade", lambda frame: messagebox.showinfo("Info", "Cadastro de Cidade")),
        ("CLM", cadastro_clm),
        ("Cliente", cadastro_cliente),
        ("Embalagem", cadastro_embalagem),
        ("Fornecedor", cadastro_fornecedor),
        ("Perfil", cadastro_perfil),
        ("Produto", cadastro_produto),
        ("Usuário", cadastro_usuario),
        ("Vendedor", cadastro_vendedor),
    ]
    opcoes_utilitarios = [
        ("Alterar Embalagem", lambda frame: messagebox.showinfo("Info", "Alterar Embalagem")),
        ("Alterar Estoque", lambda frame: messagebox.showinfo("Info", "Alterar Estoque")),
        ("Alterar Preço", lambda frame: messagebox.showinfo("Info", "Alterar Preço")),
        ("Alterar Status", lambda frame: messagebox.showinfo("Info", "Alterar Status Produto")),
    ]
    opcoes_vendas = [
        ("Orçamento", lambda frame: messagebox.showinfo("Info", "Orçamento")),
        ("Pedido de Venda", lambda frame: messagebox.showinfo("Info", "Pedido de Venda")),
    ]
    opcoes_relatorios = [
        ("Histórico Entrada", lambda frame: messagebox.showinfo("Info", "Histórico Entrada")),
        ("Histórico Produto", lambda frame: messagebox.showinfo("Info", "Histórico Produto")),
        ("Histórico Venda", lambda frame: messagebox.showinfo("Info", "Histórico Venda")),
    ]
    opcoes_manutencao = [
        ("Alterar Dados do Usuário", lambda frame: messagebox.showinfo("Info", "Alterar Dados do Usuário")),
        ("Alterar Perfil", lambda frame: messagebox.showinfo("Info", "Alterar Perfil")),
    ]
    opcoes_configuracoes = [
        ("Tema Claro", lambda frame: ctk.set_appearance_mode("light")),
        ("Tema Escuro", lambda frame: ctk.set_appearance_mode("dark")),
    ]

    menus = [
        ("Cadastro", opcoes_cadastro),
        ("Utilitários", opcoes_utilitarios),
        ("Vendas", opcoes_vendas),
        ("Relatórios", opcoes_relatorios),
        ("Manutenção", opcoes_manutencao),
        ("Configurações", opcoes_configuracoes),
        ("Sair", None)
    ]

    for nome, opcoes in menus:
        criar_botao_menu(nome, opcoes)

    # ---------- Tela inicial ----------
    lbl = ctk.CTkLabel(frame_conteudo, text="Bem-vindo ao NexusERP", font=("Arial", 22, "bold"))
    lbl.place(relx=0.5, rely=0.1, anchor="center")

    # ---------- Rodapé ----------
    rodape = ctk.CTkFrame(root, corner_radius=0)
    rodape.grid(row=1, column=0, columnspan=3, sticky="ew")
    ctk.CTkLabel(rodape, text="NexusERP").pack(side="left", padx=10)
    ctk.CTkLabel(rodape, text=f"Usuário: {usuario_logado}").pack(side="left", expand=True)
    ctk.CTkLabel(rodape, text=f"Perfil: {perfil}").pack(side="right", padx=10)

    root.mainloop()

# ==================== Execução ==================== #
if __name__ == "__main__":
    login = autenticar_usuario("clauber", "2002")  # Teste inicial
    if login:
        abrir_portal(usuario_logado=login["nome"], perfil=login["perfil"])
    else:
        messagebox.showerror("Falha no Login", "Usuário ou senha inválidos!")
