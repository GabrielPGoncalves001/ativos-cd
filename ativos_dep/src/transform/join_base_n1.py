import pandas as pd

def merge_n1(df_base, df_n1, on='SEQPRODUTO', how='inner'):
    if on not in df_base.columns or on not in df_n1.columns:
        raise KeyError('[ERRO] Coluna utilizada como chave de relacionamento não existe em alguma das tabelas na hora do merge.') 
    try:
        df = pd.merge(df_base,
                      df_n1,
                      on=on,
                      how=how)
        print(f'[OK] Merge com a tabela de nível 1 feito com sucesso.')
        return df
    except Exception as e:
        raise('[ERRO] Erro tentando cruzar a tabela de N1 com a tabela base.') from e