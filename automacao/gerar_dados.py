import psycopg2
from faker import Faker
import random

fake = Faker('pt_BR')

print("Iniciando a conexão para gerar pedidos...")

try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="ecommerce_db",
        user="dba_user",
        password="dba_password"
    )
    cursor = conn.cursor()
    
    # 1. Buscar os IDs dos clientes que já existem no banco
    cursor.execute("SELECT id FROM clientes;")
    clientes_existentes = [linha[0] for linha in cursor.fetchall()]
    
    if not clientes_existentes:
        print("[ERRO] Não foram encontrados clientes no banco. Rode o script anterior primeiro.")
    else:
        print(f"Sucesso! Encontrei {len(clientes_existentes)} clientes no banco.")
        print("Gerando pedidos para esses clientes...")
        
        status_pedido_opcoes = ['pendente', 'pago', 'cancelado', 'enviado']
        
        # Vamos gerar 300 pedidos distribuídos entre os seus 100 clientes
        for _ in range(300):
            cliente_id = random.choice(clientes_existentes) # Escolhe um cliente que já existe
            data_pedido = fake.date_time_between(start_date='-1y', end_date='now')
            valor_total = round(random.uniform(20.00, 800.00), 2)
            status_pedido = random.choice(status_pedido_opcoes)
            
            cursor.execute(
                "INSERT INTO pedidos (cliente_id, data_pedido, valor_total, status_pedido) VALUES (%s, %s, %s, %s);",
                (cliente_id, data_pedido, valor_total, status_pedido)
            )
        
        conn.commit()
        print("[SUCESSO] 300 pedidos gerados e vinculados aos clientes atuais!")

    cursor.close()
    conn.close()

except Exception as e:
    print("Erro ao inserir pedidos:", e)