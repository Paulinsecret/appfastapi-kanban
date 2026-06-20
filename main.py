# Arquivo: main.py (na raiz do projeto)

# Importamos a função que você acabou de criar lá na pasta de configuração
from app.config.database import create_db_and_tables

def main():
    print("Iniciando a criação do banco de dados...")
    
    # Executa o comando que lê os modelos e cria as tabelas
    create_db_and_tables()
    
    print("Banco de dados inicializado com sucesso!")

# Garante que o script só vai rodar se for executado diretamente
if __name__ == "__main__":
    main()