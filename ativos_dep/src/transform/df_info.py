
def default_df(df):
    df = df[['SEQPRODUTO','SEQFAMILIA','DESCCOMPLETA','N1','NROEMPRESA']]
    print('[OK] DF informativo para anexo criado com sucesso.')
    return df