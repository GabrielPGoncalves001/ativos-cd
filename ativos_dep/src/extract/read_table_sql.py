import pandas as pd
from conectar_banco import main_db
from ..utils.config import (DB_USER, DB_PASSWORD, DB)

def read_query_placeholders(lista, nome_query):
    
    ids = ', '.join(f':id{i}' for i in range(len(lista)))

    params = {}
    for i, valor in enumerate(lista):
        params[f'id{i}'] = valor

    with main_db(DB_USER,DB_PASSWORD,DB) as conn:
        with open(fr'S:\price\RELATORIOS\ATIVOS_CD_INATIVO_REDE_SEM_ESTOQUE\ativos_dep\src\database\{nome_query}') as sql:
            query = sql.read()
            query = query.replace("(placeholders)",f"({ids})")
            try:
                df = pd.read_sql(query, conn, params=params)
                print(f'[OK] Query {nome_query} lida com sucesso.')
                return df
            except Exception as e:
                raise Exception(f'[ERRO] Erro tentando ler a query: {nome_query}') from e

def read_query(nome_query):
    with main_db(DB_USER,DB_PASSWORD,DB) as conn:
        with open(fr'S:\price\RELATORIOS\ATIVOS_CD_INATIVO_REDE_SEM_ESTOQUE\ativos_dep\src\database\{nome_query}') as sql:
            query = sql.read()
            try:
                df = pd.read_sql(query, conn)
                print(f'[OK] Query {nome_query} lida com sucesso.')
                return df
            except Exception as e:
                raise Exception(f'[ERRO] Erro tentando ler a query: {nome_query}') from e

