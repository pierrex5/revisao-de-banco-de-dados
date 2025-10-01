import sqlite3


conexao = sqlite3.connect('basquete_simples.db')
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Jogadores (
        id INTEGER PRIMARY KEY,
        nome TEXT,
        posicao TEXT
    );
""")

cursor.execute("INSERT INTO Jogadores (nome, posicao) VALUES (?, ?)", ('Nikola Jokic', 'Pivo'))

cursor.execute("SELECT * FROM Jogadores")
jogador = cursor.fetchone()

conexao.commit()
conexao.close()

print("--- Ação Concluída ---")
print("Banco de dados 'basquete_simples.db' criado.")
print("Jogador inserido:", jogador)