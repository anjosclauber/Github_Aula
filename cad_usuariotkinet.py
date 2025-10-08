import os
import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector
from PIL import Image, ImageTk


DBCFG = dict(
    host="127.0.0.1",
    user="root",
    password="MAJu2022@",
    database="erp_sistema",
)

# =================== Inicializa tabela com segurança =================== #
def init_db():
    try:
        conn = mysql.connector.connect(
            host=DBCFG['host'],
            user=DBCFG['user'],
            password=DBCFG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DBCFG['database']}")
        conn.database = DBCFG['database']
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
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erro MySQL", f"Erro ao conectar/criar banco: {err}")
        return False
    return True

init_db()
