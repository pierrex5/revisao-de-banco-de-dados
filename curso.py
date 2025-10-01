import sqlite3

# Nome do arquivo do banco de dados
DB_FILE = 'curso_python.db'

def criar_e_popular_banco_curso():
    """Conecta ao BD, cria as tabelas e insere dados de exemplo para o curso."""

    conexao = sqlite3.connect(DB_FILE)
    cursor = conexao.cursor()

    print(f"Conexão estabelecida com sucesso. Criando tabelas no '{DB_FILE}'...")



    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Turmas (
            turma_id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_curso TEXT NOT NULL,
            data_inicio TEXT NOT NULL,
            instrutor TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Alunos (
            aluno_id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE,
            turma_id INTEGER,
            FOREIGN KEY (turma_id) REFERENCES Turmas(turma_id)
        );
    """)

    print("Tabelas 'Turmas' e 'Alunos' criadas.")

 
    turmas = [
        ('Python para Iniciantes', '2025-10-01', 'Prof. Ana'),
        ('Desenvolvimento Web com Django', '2025-11-05', 'Prof. Bruno')
    ]
    cursor.executemany("INSERT OR IGNORE INTO Turmas (nome_curso, data_inicio, instrutor) VALUES (?, ?, ?)", turmas)
    conexao.commit()

    cursor.execute("SELECT turma_id FROM Turmas WHERE nome_curso = 'Python para Iniciantes'")
    iniciantes_id = cursor.fetchone()[0]
    cursor.execute("SELECT turma_id FROM Turmas WHERE nome_curso = 'Desenvolvimento Web com Django'")
    django_id = cursor.fetchone()[0]

  
    alunos = [
        ('Julia Mendes', 'amo_um_tal_de_vitor@email.com', iniciantes_id),
        ('Ricardo Lima', 'ricardodamassa@email.com', django_id),
        ('Kauã Pierre', 'kauãpierreee@email.com', iniciantes_id)
    ]
    cursor.executemany("INSERT INTO Alunos (nome, email, turma_id) VALUES (?, ?, ?)", alunos)
    conexao.commit()

    print("Dados de exemplo inseridos com sucesso.")

    
    print("\n--- Lista de Alunos e Seus Cursos ---")

    consulta_sql = """
        SELECT 
            A.nome AS Aluno, 
            T.nome_curso AS Curso, 
            T.instrutor
        FROM 
            Alunos A
        JOIN 
            Turmas T ON A.turma_id = T.turma_id
        ORDER BY 
            T.nome_curso;
    """
    
    cursor.execute(consulta_sql)
    resultados = cursor.fetchall()
    
    for linha in resultados:
        print(f"Aluno: {linha[0]} | Curso: {linha[1]} | Instrutor: {linha[2]}")
    

    conexao.close()
    print("\nConexão com o banco de dados fechada.")

if __name__ == "__main__":
    criar_e_popular_banco_curso()