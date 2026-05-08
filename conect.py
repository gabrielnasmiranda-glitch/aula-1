import sqlite3

def update(parametro01, parametro02):

    conn = sqlite3.connect('banco_de_dados.db')
    sql = conn.cursor()
    sql.execute('''INSERT INTO estoque (nome, qtd) VALUES (?, ?)''', (parametro01, parametro02))
    conn.commit()
    conn.close()