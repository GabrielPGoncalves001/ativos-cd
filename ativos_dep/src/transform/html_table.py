
import pandas as pd

def generate_table_html(df):
    df = df.to_html(index=False, border='1',justify='center')
    print('[OK] Tabela do HTML gerada com sucesso.')
    return df