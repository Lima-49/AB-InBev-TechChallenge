
import os
import psycopg2
from dotenv import load_dotenv
import logging

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DbUtils:
    def __init__(self):
        self.host = os.getenv("POSTGRES_HOST", "localhost")
        self.port = os.getenv("POSTGRES_PORT", "5432")
        self.database = os.getenv("POSTGRES_DB")
        self.user = os.getenv("POSTGRES_USER")
        self.password = os.getenv("POSTGRES_PASSWORD")

    def get_db_connection(self):
        try:
            conn = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            logger.info("Conexão com o banco de dados estabelecida com sucesso.")
            return conn
        except Exception as e:
            logger.error(f"Erro ao conectar ao banco de dados: {e}")
            raise

    def create_bronze_table(self, cursor):
            # Criação da tabela caso ela não exista
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bronze_breweries (
                    id VARCHAR(255) PRIMARY KEY,
                    name VARCHAR(255),
                    brewery_type VARCHAR(255),
                    address_1 VARCHAR(255),
                    address_2 VARCHAR(255),
                    address_3 VARCHAR(255),
                    city VARCHAR(255),
                    state_province VARCHAR(255),
                    postal_code VARCHAR(20),
                    country VARCHAR(50),
                    longitude FLOAT,
                    latitude FLOAT,
                    phone VARCHAR(50),
                    website_url VARCHAR(255),
                    state VARCHAR(255),
                    street VARCHAR(255)
                );
            """)

    def insert_row(self, table_name, row_dict):
        try:
            conn = self.get_db_connection()
            columns = ', '.join(row_dict.keys())
            values = ', '.join(['%s'] * len(row_dict))
            sql = f"INSERT INTO {table_name} ({columns}) VALUES ({values})"
            with conn:
                with conn.cursor() as cur:
                    try:
                        self.create_bronze_table(cur)
                        cur.execute(sql, list(row_dict.values()))
                    except psycopg2.errors.UniqueViolation:
                        logger.warning(f"Duplicate entry for id {row_dict['id']}. Skipping insertion.")
            conn.close()
            logger.info(f"Linha inserida com sucesso na tabela {table_name}.")
        except Exception as e:
            logger.error(f"Erro ao inserir linha na tabela {table_name}: {e}")
            raise