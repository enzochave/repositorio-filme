import os
import psycopg2


def get_connection():
    # O Render fornece a URL completa do banco.
    # Se não encontrar a variável 'DATABASE_URL', ele usa a string local para testes.
    db_url = os.environ.get("DATABASE_URL", "postgresql://postgres:1234@localhost:5432/catalogo_filmes")

    conn = psycopg2.connect(db_url)
    return conn