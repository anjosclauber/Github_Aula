import os
import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector
from PIL import Image, ImageTk

# =================== Configuração do Banco de Dados =================== #
DBCFG = dict(
    host="127.0.0.1",
    user="root",
    password="MAJu2022@",
    database="erp_sistema",
)

# =================== Inicializa a Tabela de Usuário =================== #
def init_db():
    """Cria a tabela 'usuario' se ela não existir."""
    conn = mysql.connector.connect(**DBCFG)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            login VARCHAR(100) NOT NULL UNIQUE,
            senha VARCHAR(100) NOT NULL,
            perfil VARCHAR(50)
        )
    """)
    conn.commit()
    conn.close()

init_db()

# =================== Função para criar Entrys =================== #
def criar_entry(master, placeholder="", is_password=False, width=30):
    """Cria Entry com placeholder e opção de senha."""
    entry = tk.Entry(master, font=("Arial", 12), fg="#e6e6e6", width=width)
    entry.insert(0, placeholder)

    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black")
            if is_password:
                entry.config(show="*")

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="#e6e6e6")
            if is_password:
                entry.config(show="")

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    return entry

# =================== Carrega Perfis =================== #
def carregar_perfis():
    """Retorna lista de perfis do banco ou ['Padrão'] se não houver."""
    try:
        conn = mysql.connector.connect(**DBCFG)
        cursor = conn.cursor()
        cursor.execute("SELECT nome FROM perfil")
        perfis = [row[0] for row in cursor.fetchall()]
        conn.close()
        return perfis if perfis else ["Padrão"]
    except:
        return ["Padrão"]

# =================== Cria Botão com Imagem e Texto =================== #
def criar_botao_imagem_texto(master, text, image_path=None, command=None,
                             width=120, height=100, size=(50,50),
                             bg="#4caf91", fg="#FFFFFF",
                             font=("Arial", 10, "bold")):
    """
    Botão com texto e imagem centralizados.
    - width, height: tamanho total do botão
    - size: tamanho da imagem
    """
    btn = tk.Button(master, text=text, command=command, bg=bg, fg=fg,
                    font=font, border=0, activebackground="#45a079",
                    activeforeground="#000000", compound="top", width=width, height=height)

    if image_path:
        try:
            img = Image.open(image_path).resize(size)
            img_tk = ImageTk.PhotoImage(img)
            btn.config(image=img_tk)
            btn.image = img_tk  # mantém referência
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível carregar a imagem: {e}")

    # Hover
    btn.bind("<Enter>", lambda e: btn.config(bg="#45a079"))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn

# =================== Tela Cadastro de Usuário =================== #
def cadastro_usuario(usuario_logado="Usuário", perfil="Perfil", parent_window=None):
    """Janela de cadastro de usuário, widgets posicionáveis livremente."""
    win = tk.Toplevel(parent_window)
    win.title("Cadastro de Usuário")
    largura, altura = 1000, 500
    x = (win.winfo_screenwidth() // 2) - (largura // 2)
    y = (win.winfo_screenheight() // 2) - (altura // 2)
    win.geometry(f"{largura}x{altura}+{x}+{y}")
    win.minsize(800, 500)

    if parent_window:
        win.transient(parent_window)
        win.grab_set()

    # =================== Lado esquerdo =================== #
    frame_esquerda = tk.Frame(win, bg="#4caf91", width=300)
    frame_esquerda.place(x=0, y=0, width=300, height=500)

    tk.Label(frame_esquerda, text="Bem-Vindo!", font=("Arial", 22, "bold"),
             fg="white", bg="#4caf91").place(x=30, y=30)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(base_dir, "imagens", "usuario.png")
    try:
        img = Image.open(img_path).resize((120, 120))
        img_tk = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(frame_esquerda, image=img_tk, bg="#4caf91")
        lbl_img.image = img_tk
        lbl_img.place(x=90, y=100)
    except:
        tk.Label(frame_esquerda, text="(imagem não encontrada)", fg="white", bg="#4caf91").place(x=50, y=120)

    tk.Label(frame_esquerda, text="Cadastro de Usuário\nInsira suas informações",
             font=("Arial", 14), fg="white", bg="#4caf91").place(x=30, y=250)

    # =================== Lado direito =================== #
    frame_direita = tk.Frame(win, bg="#e6e6e6")
    frame_direita.place(x=310, y=0, width=690, height=500)

    tk.Label(frame_direita, text="Crie sua conta", font=("Arial", 22, "bold"),
             fg="#4caf91", bg="#e6e6e6").place(x=30, y=20)
    lbl_id = tk.Label(frame_direita, text="Id: -", font=("Arial", 14), fg="#4caf91", bg="#e6e6e6")
    lbl_id.place(x=30, y=70)

    # Entrys posicionáveis
    entry_nome = criar_entry(frame_direita, "Nome")
    entry_nome.place(x=30, y=110)
    entry_login = criar_entry(frame_direita, "Login")
    entry_login.place(x=30, y=150)
    entry_senha = criar_entry(frame_direita, "Senha", is_password=True)
    entry_senha.place(x=30, y=190)

    # Combobox perfil
    perfis = carregar_perfis()
    perfil_var = tk.StringVar(value=perfis[0])
    combo_perfil = ttk.Combobox(frame_direita, textvariable=perfil_var, values=perfis,
                                state="readonly", font=("Arial", 12))
    combo_perfil.place(x=30, y=230)

    usuario_selecionado_id = None

    # =================== Funções internas =================== #
    def limpar_campos():
        nonlocal usuario_selecionado_id
        usuario_selecionado_id = None
        lbl_id.config(text="ID: -")
        entry_nome.delete(0, "end")
        entry_login.delete(0, "end")
        entry_senha.delete(0, "end")
        perfil_var.set(perfis[0])

    def salvar():
        nonlocal usuario_selecionado_id
        nome = entry_nome.get().strip()
        login_val = entry_login.get().strip()
        senha_val = entry_senha.get().strip()
        perfil_val = perfil_var.get().strip()

        if not nome or not login_val or not senha_val:
            messagebox.showwarning("Aviso", "Nome, Login e Senha são obrigatórios!")
            return

        try:
            conn = mysql.connector.connect(**DBCFG)
            cursor = conn.cursor()
            if usuario_selecionado_id:
                cursor.execute("""
                    UPDATE usuario
                    SET nome=%s, login=%s, senha=%s, perfil=%s
                    WHERE id=%s
                """, (nome, login_val, senha_val, perfil_val, usuario_selecionado_id))
                conn.commit()
                messagebox.showinfo("Sucesso", "Usuário atualizado com sucesso!")
            else:
                cursor.execute("""
                    INSERT INTO usuario (nome, login, senha, perfil)
                    VALUES (%s, %s, %s, %s)
                """, (nome, login_val, senha_val, perfil_val))
                conn.commit()
                user_id = cursor.lastrowid
                lbl_id.config(text=f"ID: {user_id}")
                messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
            conn.close()
            limpar_campos()
        except mysql.connector.Error as err:
            messagebox.showerror("Erro", f"Erro ao salvar: {err}")

    # =================== Função Pesquisar Usuário =================== #
    def procurar_usuario():
        """Abre janela de pesquisa de usuários cadastrados."""
        pesquisa_win = tk.Toplevel(win)
        pesquisa_win.title("Pesquisar Usuário")
        pesquisa_win.geometry("400x300")
        pesquisa_win.grab_set()

        tk.Label(pesquisa_win, text="Digite parte do nome:").place(x=20, y=10)
        entry_pesquisa = criar_entry(pesquisa_win, "Pesquisar...")
        entry_pesquisa.place(x=20, y=40, width=200)

        list_resultados = tk.Listbox(pesquisa_win)
        list_resultados.place(x=20, y=70, width=350, height=150)

        def buscar(event=None):
            termo = entry_pesquisa.get().strip()
            list_resultados.delete(0, tk.END)
            if not termo:
                return
            try:
                conn = mysql.connector.connect(**DBCFG)
                cursor = conn.cursor()
                cursor.execute("SELECT id, nome FROM usuario WHERE nome LIKE %s", (f"%{termo}%",))
                resultados = cursor.fetchall()
                conn.close()
                for r in resultados:
                    list_resultados.insert(tk.END, f"ID:{r[0]} | Nome:{r[1]}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao buscar usuário: {e}")

        def selecionar(event=None):
            try:
                selecionado = list_resultados.get(list_resultados.curselection())
                user_id = int(selecionado.split("|")[0].split(":")[1])
            except:
                return
            try:
                conn = mysql.connector.connect(**DBCFG)
                cursor = conn.cursor()
                cursor.execute("SELECT id, nome, login, senha, perfil FROM usuario WHERE id=%s", (user_id,))
                row = cursor.fetchone()
                conn.close()
                if row:
                    nonlocal usuario_selecionado_id
                    usuario_selecionado_id = row[0]
                    lbl_id.config(text=f"ID: {row[0]}")
                    entry_nome.delete(0, "end")
                    entry_nome.insert(0, row[1])
                    entry_login.delete(0, "end")
                    entry_login.insert(0, row[2])
                    entry_senha.delete(0, "end")
                    entry_senha.insert(0, row[3])
                    entry_senha.config(show="*")
                    perfil_var.set(row[4])
                    pesquisa_win.destroy()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao selecionar usuário: {e}")

        entry_pesquisa.bind("<Return>", buscar)
        list_resultados.bind("<Double-1>", selecionar)

        img_dir = os.path.join(base_dir, "botoes")
        criar_botao_imagem_texto(pesquisa_win, "", image_path=os.path.join(img_dir, "Procurar.png"),
                                 command=buscar, size=(100,20), bg="#e6e6e6").place(x=100, y=150)#depois de buscar", width=100, height=80"
        criar_botao_imagem_texto(pesquisa_win, "", image_path=os.path.join(img_dir, "Limpar.png"),
                                 command=lambda: entry_pesquisa.delete(0, tk.END), size=(100,20), bg="#e6e6e6").place(x=240, y=150)# depois de (0, tk.END)", width=100, height=80"

    # =================== Botões principais =================== #
    img_dir = os.path.join(base_dir, "botoes")
    criar_botao_imagem_texto(frame_direita, "", image_path=os.path.join(img_dir, "Gravar.png"),
                             command=salvar, width=200, height=50, bg="#e6e6e6", size=(100,20)).place(x=30, y=380)
    criar_botao_imagem_texto(frame_direita, "", image_path=os.path.join(img_dir, "Procurar.png"),
                             command=procurar_usuario, width=200, height=50, bg="#e6e6e6", size=(100,20)).place(x=175, y=380)
    criar_botao_imagem_texto(frame_direita, "", image_path=os.path.join(img_dir, "Limpar.png"),
                             command=limpar_campos, width=200, height=50, bg="#e6e6e6", size=(100,20)).place(x=315, y=380)
    criar_botao_imagem_texto(frame_direita, "", image_path=os.path.join(img_dir, "Sair.png"),
                             command=win.destroy, width=200, height=50, bg="#e6e6e6", size=(100,20)).place(x=460, y=380)

# =================== Execução =================== #
if __name__ == "__main__":
    app = tk.Tk()
    app.withdraw()
    cadastro_usuario(usuario_logado="Admin", perfil="Master", parent_window=app)
    app.mainloop()
