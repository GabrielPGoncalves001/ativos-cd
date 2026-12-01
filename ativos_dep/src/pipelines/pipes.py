from ..extract.read_table_sql import read_query, read_query_placeholders

from ..transform.join_base_n1 import merge_n1
from ..transform.data_group_df import groupby_df
from ..transform.html_table import generate_table_html
from ..transform.df_info import default_df

from ..email.message_html import generate_html_message, gerenate_table_attachment
from ..email.send_email import email_send

from ..load.load_df import load_relatorio_dep

def extract():
    df_job = read_query('ROTINA_ATIVOS_SOMENTE_CD.sql')
    df_relatorio = read_query_placeholders(df_job['SEQPRODUTO'],'DADOS_PRODUTO.sql')

    return df_job, df_relatorio

def transform(df1, df2):
    df_merge = merge_n1(df1, df2)
    df_agrupado = groupby_df(df_merge, 'N1','SEQPRODUTO','NROEMPRESA')
    tabela_html = generate_table_html(df_agrupado)
    df_info = default_df(df_merge)
    
    tabela_anexo = gerenate_table_attachment(df_info)
    html = generate_html_message(tabela_anexo, tabela_html,'pricing@asun.com.br','[PUSH] Ativo CD Inativo rede + sem estoque')

    return df1, html

def load(df1, message):
    load_relatorio_dep(df1)
    email_send(message)
