import sqlite3
import customtkinter as ctk
from tkinter import messagebox

# =========================
# CONFIGURAÇÕES INICIAIS
# =========================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================
# BANCO DE DADOS
# =========================
conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
""")
conn.commit()

# =========================
# FUNÇÕES DO SISTEMA
# =========================

def cadastrar():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "" or password == "":
        messagebox.showwarning("Erro", "Preencha todos os campos")
        return

    try:
        cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        messagebox.showinfo("Sucesso", "Usuário cadastrado!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Erro", "Usuário já existe")

def login():
    username = entry_user.get()
    password = entry_pass.get()

    cursor.execute("SELECT * FROM usuarios WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()

    if user:
        messagebox.showinfo("Sucesso", f"Bem-vindo, {username}!")
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos")

# =========================
# INTERFACE
# =========================
app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("400x300")

frame = ctk.CTkFrame(app)
frame.pack(pady=40, padx=40, fill="both", expand=True)

label_title = ctk.CTkLabel(frame, text="Login", font=("Arial", 24))
label_title.pack(pady=10)

entry_user = ctk.CTkEntry(frame, placeholder_text="Usuário")
entry_user.pack(pady=10)

entry_pass = ctk.CTkEntry(frame, placeholder_text="Senha", show="*")
entry_pass.pack(pady=10)

btn_login = ctk.CTkButton(frame, text="Entrar", command=login)
btn_login.pack(pady=10)

btn_cadastrar = ctk.CTkButton(frame, text="Cadastrar", command=cadastrar)
btn_cadastrar.pack(pady=5)

app.mainloop()

# =========================
# FECHAR CONEXÃO
# =========================
conn.close()