import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
# Importa suas funções de cadastro
from cad_produto import cadastro_produto
from cad_cliente import cadastro_cliente
from cad_fornecedor import cadastro_fornecedor
from cad_perfil import cadastro_perfil
from cad_usuario import cadastro_usuario
# from cad_cidade import cadastro_cidade
# from cad_bairro import cadastro_bairro
# from cad_emb import cadastro_embalagem
# from cad_clm import cadastro_classificacao_mercadologica
import os  # Para caminhos relativos


# ---------------------- Janela Principal ---------------------- #
def abrir_portal(usuario_logado="Administrador", perfil="Master"):
    root = tk.Tk()
    root.title("Portal ERP - 3M&1C Solutions")
    root.state("zoomed")

    # Fundo com marca d'água
    fundo = tk.Label(root)
    fundo.pack(expand=True, fill="both")
    try:
        # Caminho relativo à pasta do script
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_img = os.path.join(pasta_atual, "imagens\\Marca_dagua.png")

        imagem = Image.open(caminho_img)
        img_resized = imagem.resize(
            (root.winfo_screenwidth(), root.winfo_screenheight()),
            Image.Resampling.LANCZOS
        )
        bg_img = ImageTk.PhotoImage(img_resized)
        fundo.config(image=bg_img)
        fundo.image = bg_img
    except Exception as e:
        fundo.config(text="Erro ao carregar imagem", font=("Arial", 30))
        print("Erro ao carregar marca d'água:", e)

    # ---------------- Menu completo ----------------
    menu_bar = tk.Menu(root)

    # ----- Cadastro -----
    menu_cadastro = tk.Menu(menu_bar, tearoff=0)      
    menu_cadastro.add_command(label="Bairro", command=lambda: messagebox.showinfo("Info", "Cadastro de Bairro"))
    menu_cadastro.add_command(label="Cidade", command=lambda: messagebox.showinfo("Info", "Cadastro de Cidade"))
    menu_cadastro.add_command(label="Classificação Mercadológica", command=lambda: messagebox.showinfo("Info", "Cadastro de CLM"))
    menu_cadastro.add_command(label="Cliente", command=cadastro_cliente)
    menu_cadastro.add_command(label="Embalagem", command=lambda: messagebox.showinfo("Info", "Cadastro de Embalagem"))
    menu_cadastro.add_command(label="Fornecedor", command=cadastro_fornecedor)
    menu_cadastro.add_command(label="Perfil", command=cadastro_perfil)
    menu_cadastro.add_command(label="Produto", command=cadastro_produto)
    menu_cadastro.add_command(label="Usuário", command=cadastro_usuario)
    menu_cadastro.add_command(label="Vendedor", command=lambda: messagebox.showinfo("Info", "Cadastro de Vendedor"))
    menu_bar.add_cascade(label="Cadastro", menu=menu_cadastro)

    # ----- Utilitários -----
    menu_util = tk.Menu(menu_bar, tearoff=0)
    menu_util.add_command(label="Alterar Embalagem", command=lambda: messagebox.showinfo("Info", "Alterar Embalagem"))
    menu_util.add_command(label="Alterar Estoque", command=lambda: messagebox.showinfo("Info", "Alterar Estoque"))
    menu_util.add_command(label="Alterar Preço", command=lambda: messagebox.showinfo("Info", "Alterar Preço"))
    menu_util.add_command(label="Alterar Status", command=lambda: messagebox.showinfo("Info", "Alterar Status Produto"))
    menu_bar.add_cascade(label="Utilitários", menu=menu_util)

    # ----- Vendas -----
    menu_venda = tk.Menu(menu_bar, tearoff=0)
    menu_venda.add_command(label="Orçamento", command=lambda: messagebox.showinfo("Info", "Orçamento"))
    menu_venda.add_command(label="Pedido de Venda", command=lambda: messagebox.showinfo("Info", "Pedido de Venda"))
    menu_bar.add_cascade(label="Vendas", menu=menu_venda)

    # ----- Relatórios -----
    menu_rel = tk.Menu(menu_bar, tearoff=0)
    menu_rel.add_command(label="Histórico de Entrada", command=lambda: messagebox.showinfo("Info", "Histórico Entrada"))
    menu_rel.add_command(label="Histórico do Produto", command=lambda: messagebox.showinfo("Info", "Histórico Produto"))
    menu_rel.add_command(label="Histórico de Venda", command=lambda: messagebox.showinfo("Info", "Histórico Venda"))
    menu_bar.add_cascade(label="Relatórios", menu=menu_rel)

    # ----- Manutenção -----
    menu_man = tk.Menu(menu_bar, tearoff=0)
    menu_man.add_command(label="Alterar Dados do Usuário", command=lambda: messagebox.showinfo("Info", "Alterar Dados do Usuário"))
    menu_man.add_command(label="Alterar Perfil", command=lambda: messagebox.showinfo("Info", "Alterar Perfil"))
    menu_bar.add_cascade(label="Manutenção", menu=menu_man)

    # ----- Sair -----
    menu_bar.add_command(label="Sair", command=root.destroy)
    root.config(menu=menu_bar)

    # ---------- Tela inicial com mensagem sobre o ERP ----------
    lbl = tk.Label(
        root,
        text="Bem-vindo ao ERP - 3M&1C Solutions",
        font=("Arial", 22, "bold"),
        bg=root.cget("bg")  # fica com o mesmo fundo da janela (simulando transparência)
    )
    lbl.place(relx=0.5, rely=0.1, anchor="center")

    # ---------- Rodapé ----------
    rodape = tk.Frame(root, relief="sunken", borderwidth=1)
    rodape.pack(side="bottom", fill="x")
    tk.Label(rodape, text="3M&1C SOLUTIONS").pack(side="left", padx=10)
    tk.Label(rodape, text=f"Usuário: {usuario_logado}").pack(side="left", expand=True)
    tk.Label(rodape, text=f"Perfil: {perfil}").pack(side="right", padx=10)

    root.mainloop()


if __name__ == "__main__":
    abrir_portal(usuario_logado="Orlando", perfil="Administrador")
