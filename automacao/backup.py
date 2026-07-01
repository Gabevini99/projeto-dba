import os
import subprocess
from datetime import datetime

# Configurações do Banco
DB_USER = "dba_user"
DB_PASSWORD = "dba_password"
DB_NAME = "ecommerce_db"
DB_CONTAINER = "dba_optimization_project" # Nome padrão do seu container

# Define o nome do arquivo com a data e hora atual
data_atual = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nome_arquivo = f"backup_{DB_NAME}_{data_atual}.sql"

# Caminho onde o backup será salvo (vai criar uma pasta externa de segurança)
pasta_backup = "../backups"
if not os.path.exists(pasta_backup):
    os.makedirs(pasta_backup)

caminho_final = os.path.join(pasta_backup, nome_arquivo)

print(f"Iniciando o backup do banco {DB_NAME}...")

# Comando que se conecta ao Docker e extrai os dados (pg_dump)
comando = f"docker exec -e PGPASSWORD={DB_PASSWORD} {DB_CONTAINER} pg_dump -U {DB_USER} {DB_NAME} > {caminho_final}"

try:
    subprocess.run(comando, shell=True, check=True)
    print(f"[SUCESSO] Backup realizado com sucesso!")
    print(f"Salvo em: {os.path.abspath(caminho_final)}")
except Exception as e:
    print(f"[ERRO] Falha ao realizar o backup: {e}")