import psycopg2
from faker import Faker
import random

# Configuração do gerador de dados em português
fake = Faker('pt_BR')

print("Iniciando a conexão com o banco de dados...")

try:
    # Conexão com o banco do Docker
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="ecommerce_db",
        user="dba_user",
        password="dba_password"
    )
    cursor = conn.cursor()
    print("Conectado com sucesso! Gerando registros...")

    # Gerar e Inserir 100 Clientes de teste
    status_opcoes = ['ativo', 'inativo', 'bloqueado']
    for _ in range(100):
        nome = fake.name()
        email = fake.email()
        data_cadastro = fake.date_time_between(start_date='-2y', end_date='now')
        status = random.choice(status_opcoes)
        
        cursor.execute(
            "INSERT INTO clientes (nome, email, data_cadastro, status) VALUES (%s, %s, %s, %s);",
            (nome, email, data_cadastro, status)
        )

    conn.commit()
    print("100 clientes inseridos com sucesso!")

    cursor.close()
    conn.close()
    print("Conexão encerrada.")

except Exception as e:
    print("Erro ao conectar ou inserir dados:", e)