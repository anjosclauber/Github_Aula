# # -*- coding: utf-8 -*-
# import tkinter as tk
# from tkinter import ttk, messagebox
# from decimal import Decimal, InvalidOperation
# from PIL import Image, ImageTk
# import mysql.connector

# -*- coding: utf-8 -*- 
import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, InvalidOperation
from PIL import Image, ImageTk
import mysql.connector
# ---------------------- CONFIG DB ---------------------- #
DBCFG = dict(
    host="127.0.0.1",
    user="root",
    password="MAJu2022@",
    database="erp_sistema",
)

def get_conn():
    return mysql.connector.connect(**DBCFG)

# ------------------ SCHEMA (auto create) ------------------ #
def ensure_schema():
    sql = """
    CREATE TABLE IF NOT EXISTS produtos (
        id INT AUTO_INCREMENT PRIMARY KEY,
        produto       VARCHAR(100) NOT NULL,
        descricao     VARCHAR(255),
        fabricante    VARCHAR(100),
        clm_id        INT,
        cod_barra     VARCHAR(60),
        emb           VARCHAR(20),
        pcusto        DECIMAL(10,2),
        marg          DECIMAL(7,4),
        pvenda        DECIMAL(10,2),
        status        ENUM('Ativo','Inativo','Excluido') DEFAULT 'Ativo',
        tipo          ENUM('Venda','Interno')           DEFAULT 'Venda',
        fracionado    TINYINT(1) DEFAULT 0,
        balanca       TINYINT(1) DEFAULT 0,
        armazenagem   ENUM('Loja','Deposito')           DEFAULT 'Loja',
        cod_emb       VARCHAR(30),
        embalagem     VARCHAR(120),
        quantidade    DECIMAL(12,3),
        compra        DECIMAL(10,2),
        venda         DECIMAL(10,2),
        descricao2    VARCHAR(255),
        created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        INDEX (clm_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    with get_conn() as conn:
        with conn.cursor() as c:
            c.execute(sql)
        conn.commit()

# ---------------------- Helpers UI ---------------------- #
def centralizar(win, w=900, h=600):
    win.update_idletasks()
    sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
    x, y = (sw - w)//2, (sh - h)//2
    win.geometry(f"{w}x{h}+{x}+{y}")

def bind_titlecase_first(entry: tk.Entry):
    _guard = {'busy': False}
    def _on_key(_):
        if _guard['busy']: return
        try:
            _guard['busy'] = True
            txt = entry.get()
            if not txt: return
            first = txt[0]
            new = first.upper() + txt[1:]
            if new != txt:
                pos = entry.index(tk.INSERT)
                entry.delete(0, tk.END)
                entry.insert(0, new)
                entry.icursor(min(pos, len(new)))
        finally:
            _guard['busy'] = False
    entry.bind("<KeyRelease>", _on_key, add="+")
    entry.bind("<FocusOut>", _on_key, add="+")

def make_decimal_validator(entry: tk.Entry, allow_negative=False, max_decimals=None):
    def _validate(P):
        if P == "": return True
        try:
            d = Decimal(P.replace(",", "."))
            if not allow_negative and d < 0: return False
            if max_decimals is not None:
                tup = d.as_tuple()
                scale = -tup.exponent if tup.exponent < 0 else 0
                if scale > max_decimals: return False
            return True
        except InvalidOperation:
            return False
    vcmd = (entry.register(_validate), "%P")
    entry.config(validate="key", validatecommand=vcmd)

def fetch_clm():
    try:
        with get_conn() as conn:
            with conn.cursor() as c:
                c.execute("SELECT id, descricao FROM classificacao_mercadologica ORDER BY descricao")
                return c.fetchall()
    except Exception as e:
        messagebox.showerror("Erro CLM", f"Falha ao carregar CLM: {e}")
        return []

# ---------------------- Cadastro Produto ---------------------- #
def cadastro_produto():
    ensure_schema()

    win = tk.Toplevel()
    win.title("Cadastro de Produto")
    centralizar(win, 980, 550)
    win.resizable(False, False)
    win.grab_set()

    frm = ttk.Frame(win, padding=10)
    frm.pack(fill="both", expand=True)

    # ttk.Label(frm, text="Cadastro de Produto", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=8, sticky="w", pady=(0,6))
    def L(text): return ttk.Label(frm, text=text)
    def E(width=40): return ttk.Entry(frm, width=width)

    e_produto = E(45); e_produto.grid(row=1, column=1, columnspan=1, sticky="we", pady=4); L("Cod:").grid(row=1, column=0, sticky="e", padx=(2,6), pady=4)
    bind_titlecase_first(e_produto)
    e_desc = E(68); e_desc.grid(row=2, column=1, columnspan=5, sticky="we", pady=4); L("Descrição:").grid(row=2, column=0, sticky="e", padx=(2,6), pady=4)
    bind_titlecase_first(e_desc)
    e_fab = E(45); e_fab.grid(row=3, column=1, columnspan=5, sticky="we", pady=4); L("Fabricante:").grid(row=3, column=0, sticky="e", padx=(2,6), pady=4)
    bind_titlecase_first(e_fab)

    clm_rows = fetch_clm()
    clm_map = {f"{d}": i for (i, d) in clm_rows}
    cb_clm = ttk.Combobox(frm, values=list(clm_map.keys()), state="readonly", width=44)
    cb_clm.grid(row=4, column=1, columnspan=3, sticky="we", pady=4)
    L("CLM:").grid(row=4, column=0, sticky="e", padx=(2,6), pady=4)

    e_codbar = E(30); e_codbar.grid(row=4, column=5, columnspan=3, sticky="we", pady=4); L("Cod.Barra:").grid(row=4, column=4, sticky="e", padx=(16,6), pady=4)
    e_emb = E(20); e_emb.grid(row=5, column=1, columnspan=2, sticky="we", pady=4); L("Emb:").grid(row=5, column=0, sticky="e", padx=(2,6), pady=4)

    e_pcusto = E(16); e_pcusto.grid(row=6, column=1, sticky="w", pady=4); L("P.Custo:").grid(row=6, column=0, sticky="e", padx=(2,6), pady=4)
    make_decimal_validator(e_pcusto, allow_negative=False, max_decimals=2)
    e_marg = E(12); e_marg.grid(row=6, column=3, sticky="w", pady=4); L("Marg %:").grid(row=6, column=2, sticky="e", padx=(16,6), pady=4)
    make_decimal_validator(e_marg, allow_negative=False, max_decimals=4)
    e_pvenda = E(16); e_pvenda.grid(row=6, column=5, sticky="w", pady=4); L("P.Venda:").grid(row=6, column=4, sticky="e", padx=(16,6), pady=4)
    make_decimal_validator(e_pvenda, allow_negative=False, max_decimals=2)

    grp = ttk.LabelFrame(frm, text="", padding=(8,6))
    grp.grid(row=7, column=0, columnspan=8, sticky="we", pady=(8,6))
    st_var = tk.StringVar(value="Ativo"); ttk.Label(grp, text="Status:").grid(row=0, column=0, sticky="w")
    for i, s in enumerate(("Ativo","Inativo","Excluido")): ttk.Radiobutton(grp, text=s, value=s, variable=st_var).grid(row=i+1, column=0, sticky="w")
    tipo_var = tk.StringVar(value="Venda"); ttk.Label(grp, text="Tipo:").grid(row=0, column=1, sticky="w", padx=(18,0))
    for i, s in enumerate(("Venda","Interno")): ttk.Radiobutton(grp, text=s, value=s, variable=tipo_var).grid(row=i+1, column=1, sticky="w", padx=(18,0))
    frac_var = tk.StringVar(value="Não"); ttk.Label(grp, text="Fracionado:").grid(row=0, column=2, sticky="w", padx=(18,0))
    for i, s in enumerate(("Sim","Não")): ttk.Radiobutton(grp, text=s, value=s, variable=frac_var).grid(row=i+1, column=2, sticky="w", padx=(18,0))
    bal_var = tk.StringVar(value="Não"); ttk.Label(grp, text="Balança:").grid(row=0, column=3, sticky="w", padx=(18,0))
    for i, s in enumerate(("Sim","Não")): ttk.Radiobutton(grp, text=s, value=s, variable=bal_var).grid(row=i+1, column=3, sticky="w", padx=(18,0))
    arm_var = tk.StringVar(value="Loja"); ttk.Label(grp, text="Armazenagem:").grid(row=0, column=4, sticky="w", padx=(18,0))
    for i, s in enumerate(("Loja","Deposito")): ttk.Radiobutton(grp, text=s, value=s, variable=arm_var).grid(row=i+1, column=4, sticky="w", padx=(18,0))

    e_codemb = E(20); e_codemb.grid(row=8, column=1, sticky="we", pady=6); L("Cod.Emb.:").grid(row=8, column=0, sticky="e", padx=(2,6), pady=6)
    e_embalagem = E(28); e_embalagem.grid(row=8, column=3, sticky="we", pady=6); L("Embalagem:").grid(row=8, column=2, sticky="e", padx=(16,6), pady=6)
    bind_titlecase_first(e_embalagem)
    e_qtd = E(12); e_qtd.grid(row=8, column=5, sticky="w", pady=6); L("Quantidade:").grid(row=8, column=4, sticky="e", padx=(16,6), pady=6)
    make_decimal_validator(e_qtd, allow_negative=False, max_decimals=3)
    e_compra = E(12); e_compra.grid(row=8, column=7, sticky="w", pady=6); L("Compra:").grid(row=8, column=6, sticky="e", padx=(16,6), pady=6)
    make_decimal_validator(e_compra, allow_negative=False, max_decimals=2)
    e_venda2 = E(12); e_venda2.grid(row=9, column=7, sticky="w", pady=4); L("Venda:").grid(row=9, column=6, sticky="e", padx=(16,6), pady=4)
    make_decimal_validator(e_venda2, allow_negative=False, max_decimals=2)
    e_desc2 = E(68); e_desc2.grid(row=9, column=1, columnspan=5, sticky="we", pady=4); L("Descrição:").grid(row=9, column=0, sticky="e", padx=(2,6), pady=4)
    bind_titlecase_first(e_desc2)

    btns = ttk.Frame(frm)
    btns.grid(row=10, column=0, columnspan=8, pady=(16,4))

    # --- Funções de Cadastro --- #
    def limpar():
        for w in (e_produto,e_desc,e_fab,e_codbar,e_emb,e_pcusto,e_marg,e_pvenda,e_codemb,e_embalagem,e_qtd,e_compra,e_venda2,e_desc2):
            w.delete(0, tk.END)
        cb_clm.set(""); st_var.set("Ativo"); tipo_var.set("Venda"); frac_var.set("Não"); bal_var.set("Não"); arm_var.set("Loja")
        e_produto.focus_set()

    def parse_dec(entry):
        txt = entry.get().strip().replace(",", ".")
        if not txt: return None
        try: return str(Decimal(txt))
        except InvalidOperation: return None

    def gravar(prod_id=None):
        if not e_produto.get().strip():
            messagebox.showwarning("Atenção", "Informe o nome do produto.")
            e_produto.focus_set()
            return
        try:
            with get_conn() as conn:
                with conn.cursor() as c:
                    sql = """
                    INSERT INTO produtos
                    (produto, descricao, fabricante, clm_id, cod_barra, emb,
                     pcusto, marg, pvenda, status, tipo, fracionado, balanca, armazenagem,
                     cod_emb, embalagem, quantidade, compra, venda, descricao2)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    """ if prod_id is None else """
                    UPDATE produtos SET produto=%s, descricao=%s, fabricante=%s, clm_id=%s,
                    cod_barra=%s, emb=%s, pcusto=%s, marg=%s, pvenda=%s, status=%s, tipo=%s,
                    fracionado=%s, balanca=%s, armazenagem=%s, cod_emb=%s, embalagem=%s,
                    quantidade=%s, compra=%s, venda=%s, descricao2=%s WHERE id=%s
                    """
                    clm_id_val = next((id_ for desc,id_ in ((k,clm_map[k]) for k in clm_map) if desc==cb_clm.get()), None) if cb_clm.get() else None
                    data = (
                        e_produto.get().strip(),
                        e_desc.get().strip() or None,
                        e_fab.get().strip() or None,
                        clm_id_val,
                        e_codbar.get().strip() or None,
                        e_emb.get().strip() or None,
                        parse_dec(e_pcusto),
                        parse_dec(e_marg),
                        parse_dec(e_pvenda),
                        st_var.get(),
                        tipo_var.get(),
                        1 if frac_var.get()=="Sim" else 0,
                        1 if bal_var.get()=="Sim" else 0,
                        arm_var.get(),
                        e_codemb.get().strip() or None,
                        e_embalagem.get().strip() or None,
                        parse_dec(e_qtd),
                        parse_dec(e_compra),
                        parse_dec(e_venda2),
                        e_desc2.get().strip() or None
                    )
                    if prod_id is not None:
                        data += (prod_id,)
                    c.execute(sql, data)
                conn.commit()
            messagebox.showinfo("Sucesso", "Produto gravado com sucesso!")
            limpar()
        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao gravar: {e}")

    # --- Visualizar e Editar Produtos --- #
    def visualizar():
        def abrir_editar(produto_id):
            try:
                with get_conn() as conn:
                    with conn.cursor() as c:
                        c.execute("SELECT * FROM produtos WHERE id=%s", (produto_id,))
                        row = c.fetchone()
                        if row:
                            e_produto.delete(0, tk.END); e_produto.insert(0, row[1])
                            e_desc.delete(0, tk.END); e_desc.insert(0, row[2] or "")
                            e_fab.delete(0, tk.END); e_fab.insert(0, row[3] or "")
                            cb_clm.set(next((k for k,v in clm_map.items() if v==row[4]), ""))
                            e_codbar.delete(0, tk.END); e_codbar.insert(0, row[5] or "")
                            e_emb.delete(0, tk.END); e_emb.insert(0, row[6] or "")
                            e_pcusto.delete(0, tk.END); e_pcusto.insert(0, row[7] or "")
                            e_marg.delete(0, tk.END); e_marg.insert(0, row[8] or "")
                            e_pvenda.delete(0, tk.END); e_pvenda.insert(0, row[9] or "")
                            st_var.set(row[10])
                            tipo_var.set(row[11])
                            frac_var.set("Sim" if row[12]==1 else "Não")
                            bal_var.set("Sim" if row[13]==1 else "Não")
                            arm_var.set(row[14])
                            e_codemb.delete(0, tk.END); e_codemb.insert(0, row[15] or "")
                            e_embalagem.delete(0, tk.END); e_embalagem.insert(0, row[16] or "")
                            e_qtd.delete(0, tk.END); e_qtd.insert(0, row[17] or "")
                            e_compra.delete(0, tk.END); e_compra.insert(0, row[18] or "")
                            e_venda2.delete(0, tk.END); e_venda2.insert(0, row[19] or "")
                            e_desc2.delete(0, tk.END); e_desc2.insert(0, row[20] or "")
                            editar_win.destroy()
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao carregar produto: {e}")

        editar_win = tk.Toplevel()
        editar_win.title("Produtos Cadastrados")
        centralizar(editar_win, 700, 400)
        editar_win.grab_set()
        tree = ttk.Treeview(editar_win, columns=("id","produto","descricao","fabricante"), show="headings")
        for col, txt in zip(("id","produto","descricao","fabricante"), ("ID","Produto","Descrição","Fabricante")):
            tree.heading(col, text=txt)
            tree.column(col, width=150 if col=="descricao" else 80)
        tree.pack(fill="both", expand=True)

        def load_produtos():
            try:
                for row in tree.get_children(): tree.delete(row)
                with get_conn() as conn:
                    with conn.cursor() as c:
                        c.execute("SELECT id, produto, descricao, fabricante FROM produtos ORDER BY produto")
                        for r in c.fetchall(): tree.insert("", tk.END, values=r)
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao carregar produtos: {e}")

        load_produtos()
        def on_duplo_click(event):
            item = tree.selection()
            if item:
                pid = tree.item(item[0])["values"][0]
                abrir_editar(pid)

        tree.bind("<Double-1>", on_duplo_click)

    # --- Botões --- #
    ttk.Button(btns, text="Gravar", command=lambda: gravar()).grid(row=0, column=0, padx=14, ipadx=12, ipady=6)
    ttk.Button(btns, text="Cancelar", command=limpar).grid(row=0, column=1, padx=14, ipadx=12, ipady=6)
    ttk.Button(btns, text="Visualizar", command=visualizar).grid(row=0, column=2, padx=14, ipadx=12, ipady=6)
    ttk.Button(btns, text="Sair", command=win.destroy).grid(row=0, column=3, padx=14, ipadx=12, ipady=6)

    for col in range(8): frm.grid_columnconfigure(col, weight=1)
    e_produto.focus_set()

# ---------------------- Janela Principal ---------------------- #
def abrir_janela_principal():
    root = tk.Tk()
    root.title("3M&1C SOLUTIONS")
    root.state("zoomed")

    # Fundo com marca d'água
    fundo = tk.Label(root)
    fundo.pack(expand=True, fill="both")
    try:
        # imagem = Image.open(r"C:\Users\Family Angels\OneDrive - SENAC PA - EDU\Área de Trabalho\Python\erp_sistema\Marca_dagua.png")
        imagem = Image.open(r"C:\Users\59750196\OneDrive - SENAC PA - EDU\Área de Trabalho\Python\erp_sistema\Marca_dagua.png")
        img_resized = imagem.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.Resampling.LANCZOS)
        bg_img = ImageTk.PhotoImage(img_resized)
        fundo.config(image=bg_img)
        fundo.image = bg_img
    except Exception as e:
        fundo.config(text="Erro ao carregar imagem", font=("Arial", 30))

    # Menu completo
    menu_bar = tk.Menu(root)
    menu_cadastro = tk.Menu(menu_bar, tearoff=0)
    menu_cadastro.add_command(label="Cliente", command=lambda: messagebox.showinfo("Info", "Cadastro de Cliente"))
    menu_cadastro.add_command(label="Classificação Mercadológica", command=lambda: messagebox.showinfo("Info", "Cadastro de CLM"))
    menu_cadastro.add_command(label="Bairro", command=lambda: messagebox.showinfo("Info", "Cadastro de Bairro"))
    menu_cadastro.add_command(label="Cidade", command=lambda: messagebox.showinfo("Info", "Cadastro de Cidade"))
    menu_cadastro.add_command(label="Embalagem", command=lambda: messagebox.showinfo("Info", "Cadastro de Embalagem"))
    menu_cadastro.add_command(label="Fornecedor", command=lambda: messagebox.showinfo("Info", "Cadastro de Fornecedor"))
    menu_cadastro.add_command(label="Produto", command=cadastro_produto)
    menu_cadastro.add_command(label="Usuário", command=lambda: messagebox.showinfo("Info", "Cadastro de Usuário"))
    menu_cadastro.add_command(label="Vendedor", command=lambda: messagebox.showinfo("Info", "Cadastro de Vendedor"))
    menu_bar.add_cascade(label="Cadastro", menu=menu_cadastro)

    menu_util = tk.Menu(menu_bar, tearoff=0)
    menu_util.add_command(label="Alterar Embalagem", command=lambda: messagebox.showinfo("Info", "Alterar Embalagem"))
    menu_util.add_command(label="Alterar Estoque", command=lambda: messagebox.showinfo("Info", "Alterar Estoque"))
    menu_util.add_command(label="Alterar Preço", command=lambda: messagebox.showinfo("Info", "Alterar Preço"))
    menu_util.add_command(label="Alterar Status", command=lambda: messagebox.showinfo("Info", "Alterar Status Produto"))
    menu_bar.add_cascade(label="Utilitários", menu=menu_util)

    menu_venda = tk.Menu(menu_bar, tearoff=0)
    menu_venda.add_command(label="Orçamento", command=lambda: messagebox.showinfo("Info", "Orçamento"))
    menu_venda.add_command(label="Pedido de Venda", command=lambda: messagebox.showinfo("Info", "Pedido de Venda"))
    menu_bar.add_cascade(label="Vendas", menu=menu_venda)

    menu_rel = tk.Menu(menu_bar, tearoff=0)
    menu_rel.add_command(label="Histórico de Entrada", command=lambda: messagebox.showinfo("Info", "Histórico Entrada"))
    menu_rel.add_command(label="Histórico do Produto", command=lambda: messagebox.showinfo("Info", "Histórico Produto"))
    menu_rel.add_command(label="Histórico de Venda", command=lambda: messagebox.showinfo("Info", "Histórico Venda"))
    menu_bar.add_cascade(label="Relatórios", menu=menu_rel)

    menu_man = tk.Menu(menu_bar, tearoff=0)
    menu_man.add_command(label="Alterar Dados do Usuário", command=lambda: messagebox.showinfo("Info", "Alterar Dados do Usuário"))
    menu_man.add_command(label="Alterar Perfil", command=lambda: messagebox.showinfo("Info", "Alterar Perfil"))
    menu_bar.add_cascade(label="Manutenção", menu=menu_man)

    menu_bar.add_command(label="Sair", command=root.destroy)
    root.config(menu=menu_bar)
    root.mainloop()

# ================= Splash ================= #
def fade_in_progress(alpha=0, progress_value=0):
    alpha += 0.02
    progress_value += 1
    if alpha > 1: alpha = 1
    if progress_value > 100: progress_value = 100
    splash.attributes('-alpha', alpha)
    progress['value'] = progress_value
    if progress_value < 100:
        splash.after(30, lambda: fade_in_progress(alpha, progress_value))
    else:
        fade_out()

def fade_out(alpha=1):
    alpha -= 0.02
    if alpha > 0:
        splash.attributes('-alpha', alpha)
        splash.after(30, lambda: fade_out(alpha))
    else:
        splash.destroy()
        abrir_janela_principal()

# ================= Inicialização do Splash ================= #
splash = tk.Tk()
splash.overrideredirect(True)
largura, altura = 550, 350
screen_width = splash.winfo_screenwidth()
screen_height = splash.winfo_screenheight()
x = (screen_width // 2) - (largura // 2)
y = (screen_height // 2) - (altura // 2)
splash.geometry(f"{largura}x{altura}+{x}+{y}")
splash.attributes('-alpha', 0)

# Imagem de fundo do Splash
try:
    # imagem = Image.open(r"C:\Users\Family Angels\OneDrive - SENAC PA - EDU\Área de Trabalho\Python\erp_sistema\splash.png")
    imagem = Image.open(r"C:\Users\59750196\OneDrive - SENAC PA - EDU\Área de Trabalho\Python\erp_sistema\splash.png")
    imagem = imagem.resize((largura, altura), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(imagem)
    label_img = tk.Label(splash, image=photo)
    label_img.place(x=0, y=0)
except Exception as e:
    label_img = tk.Label(splash, text="Erro ao carregar a imagem!", font=("Arial", 35))
    label_img.pack()
    print("Erro:", e)

# Barra de progresso
progress = ttk.Progressbar(splash, orient=tk.HORIZONTAL, length=largura-45, mode='determinate')
progress.place(x=20, y=altura-45)

# Inicia fade-in + barra de progresso
fade_in_progress()
splash.mainloop()
