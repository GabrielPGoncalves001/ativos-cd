
def groupby_df(df, nivel_detalhe, coluna1, coluna2):
    if df is None or df.empty:
        raise ValueError('[ERRO] Tabela parametrizada na def de agrupar está vazia.')
    
    try:
        df_agrupado = ( 
            df.groupby([nivel_detalhe], as_index=False)
            .agg(QTD_PRODUTO=(coluna1,'count'),
                 DEPS=(coluna2, lambda x: ', '.join(x.astype(str)))
                 )

        )
        print(f'[OK] Tabela com dados agrupados a nível de {nivel_detalhe} feita com sucesso.')
        return df_agrupado
    
    except Exception as e:
        raise('[ERRO] Erro tentando agrupar os dados da tabela.') from e
