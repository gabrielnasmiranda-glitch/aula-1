import customtkinter as ctk # importa a biblioteca customtkinter, e renomeia como ctk
import json # importa a biblioteca json, que é uma biblioteca com a função de guardar os dados na memória Ram para caso feche o programa os dado não são perdidos
import os # importa a biblioteca os, que tem a função de verificar se um arquivo existe ou não, e outras funções relacionadas a arquivos e diretórios
import sqlite3 # importa a biblioteca sqlite3, que é uma biblioteca para trabalhar com bancos de dados SQLite
ARQUIVO = "estoque.json"
id = [] # variável para guardar o id do produto, para evitar duplicação de nomes
# -------------------------
# Funções de armazenamento dos dados
# -------------------------
def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    return []

def salvar_dados(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

estoque = carregar_dados()

# -------------------------
# Funções do sistema
# -------------------------
def adicionar_produto():
    nome = entry_nome.get()
    quantidade = entry_qtd.get()
    
    if nome and quantidade.isdigit():
        conn = sqlite3.connect('banco_de_dados.db')
        sql = conn.cursor()
        sql.execute('''update estq set qtd = qtd + ? where nome = ?''', (int(quantidade), nome))
        conn.commit()
        conn.close()
        # produto = {
        #     "nome": nome,
        #     "quantidade": int(quantidade),
        # }
        
        # estoque.append(produto)
        # salvar_dados(estoque)
        # atualizar_lista()

        # entry_nome.delete(0, "end")
        # entry_qtd.delete(0, "end")



def atualizar_lista():
    lista.delete("0.0", "end")
    for p in estoque:
        if p["quantidade"] > 0:
            lista.insert("end", f"{id}-{p['nome']} : {p['quantidade']}\n")
    entry_nome.delete(0, "end")
    entry_qtd.delete(0, "end")

def remover_produto():
    nome = entry_nome.get()
    quantidade = int(entry_qtd.get())
    for p in estoque:   
        if p["nome"] == nome:   
            if p["quantidade"] >= quantidade:
                p["quantidade"] = p["quantidade"] - quantidade
                salvar_dados(estoque)
                atualizar_lista()
            break
        if p["quantidade"] <= 0:
            estoque.remove(p)
            salvar_dados(estoque)
            atualizar_lista()
            break
      

saida = []
def saida_produto():
  
    nome = entry_nome.get()
    quantidade = entry_qtd.get()
    quantidade = int(quantidade)
    for p in estoque:   
        if p["nome"] == nome:   
                # diminui do estoque
            p["quantidade"] = p["quantidade"] - quantidade

            # registra no histórico
            registro = {
                "nome": nome,
                "quantidade": quantidade
            }
            saida.append(registro)

        estoque.remove(p)
        salvar_dados(estoque)
        atualizar_lista()
        atualizar_saida()
        entry_nome.delete(0, "end")
        entry_qtd.delete(0, "end")
        return

def atualizar_saida():
    lista_saidas.delete("0.0", "end")
    for p in saida:
        lista_saidas.insert("end", f"{id}-{p['nome']} - {p['quantidade']}\n")

            

# -------------------------
# Interface
# -------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Gestor de Estoque")
app.geometry("500x400")

app.grid_columnconfigure(0, weight=1)
titulo = ctk.CTkLabel(app, text="Sistema de Estoque", font=("Arial", 20))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

entry_nome = ctk.CTkEntry(app, placeholder_text="Nome do Produto")
entry_nome.grid(row=1, column=0, columnspan=2, pady=5)

entry_qtd = ctk.CTkEntry(app, placeholder_text="Quantidade")
entry_qtd.grid(row=2, column=0, columnspan=2, pady=5)

btn_add = ctk.CTkButton(app, text="Adicionar", command=adicionar_produto)
btn_add.grid(row=3, column=0, columnspan=2, pady=5)

btn_remover = ctk.CTkButton(app, text="Remover", command=remover_produto)
btn_remover.grid(row=4, column=0, columnspan=2, pady=5)

lista = ctk.CTkTextbox(app, width=400, height=200)
lista.grid(row=5, column=0, columnspan=2, pady=10)


atualizar_lista()

# -------------------------
# INTERFACE (USANDO GRID)
# -------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Gestor de Estoque")
app.geometry("600x500")

# CONFIGURAÇÃO DO GRID
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

# -------------------------
# TÍTULO
# -------------------------
titulo = ctk.CTkLabel(app, text="Sistema de Estoque", font=("Arial", 20))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

# -------------------------
# ENTRADAS
# -------------------------
entry_nome = ctk.CTkEntry(app, placeholder_text="Nome do Produto")
entry_nome.grid(row=1, column=0, columnspan=2, padx=20, pady=5, sticky="ew")

entry_qtd = ctk.CTkEntry(app, placeholder_text="Quantidade")
entry_qtd.grid(row=2, column=0, columnspan=2, padx=20, pady=5, sticky="ew")

# -------------------------
# BOTÕES
# -------------------------
btn_add = ctk.CTkButton(app, text="Adicionar", command=adicionar_produto)
btn_add.grid(row=3, column=0, padx=10, pady=5, sticky="ew")

btn_remover = ctk.CTkButton(app, text="Remover", command=remover_produto)
btn_remover.grid(row=3, column=1, padx=10, pady=5, sticky="ew")

btn_saida = ctk.CTkButton(app, text="Saída de Produto", command=saida_produto)
btn_saida.grid(row=4, column=0, columnspan=2, padx=20, pady=5, sticky="ew")

# -------------------------
# LISTA DE ESTOQUE
# -------------------------
label_lista = ctk.CTkLabel(app, text="Estoque")
label_lista.grid(row=5, column=0, columnspan=2)

lista = ctk.CTkTextbox(app, height=150)
lista.grid(row=6, column=0, columnspan=2, padx=20, pady=5, sticky="nsew")

# -------------------------
# HISTÓRICO DE SAÍDAS
# -------------------------
label_saida = ctk.CTkLabel(app, text="Histórico de Saídas")
label_saida.grid(row=7, column=0, columnspan=2)

lista_saidas = ctk.CTkTextbox(app, height=150)
lista_saidas.grid(row=8, column=0, columnspan=2, padx=20, pady=5, sticky="nsew")

# FAZER LINHAS EXPANDIREM
app.grid_rowconfigure(6, weight=1)
app.grid_rowconfigure(8, weight=1)
app.mainloop()