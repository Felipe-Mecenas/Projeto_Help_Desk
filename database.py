import sqlite3

class Database:
    def __init__(self, db_name="helpdesk.db"):
        self.db_name = db_name

    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn

    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabela de Chamados (sem categoria)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chamados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT,
                prioridade TEXT,
                status TEXT DEFAULT 'Aberto',
                tecnico_id INTEGER,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data_registro TIMESTAMP,
                data_fechamento TIMESTAMP,
                FOREIGN KEY (tecnico_id) REFERENCES tecnicos(id)
            )
        """)

        # Tabela de Técnicos
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tecnicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL
            )
        """)

        # Cadastro da equipe fixa (sem especialidade)
        tecnicos = [
            ('Welida Costa',),
            ('Victor Henrique',),
            ('Felipe Monteiro',),
            ('Vinicius Baltazar',)
        ]
        
        cursor.execute("SELECT COUNT(*) FROM tecnicos")
        if cursor.fetchone()[0] == 0:
            cursor.executemany("INSERT INTO tecnicos (nome) VALUES (?)", tecnicos)
        
        conn.commit()
        conn.close()

database = Database()