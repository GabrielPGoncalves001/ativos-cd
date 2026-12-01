import io
from email.message import EmailMessage



def gerenate_table_attachment(df):
    if df.empty or df is None:
        return None
    buffer = io.BytesIO()

    df.to_excel(buffer, index=False)
    buffer.seek(0)
    return buffer.getvalue()
    

def generate_html_message(anexo, html_table, destino, titulo):

    html = f'''
        <!DOCTYPE html>
        <html lang="pt-br">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Ativos CD Inativos</title>
            </head>
            <body style="text-align: center;">
                <h2>Ativos CD inativos lojas com estoque zerado</h2>

                <p>
                    Segue resumo de itens que serão inativados nos CD 999 e 991.
                </p>

                <p>
                    Em anexo, tabela com mais detalhes de quais produtos serão inativados.
                </p>

                {html_table}

            </body>
        </html>
            '''

    msg = EmailMessage()

    msg['Subject'] = titulo
    msg['From'] = 'naoresponda@asun.com.br'
    msg['To'] = destino

    msg.set_content('Segue relatório de ativos CD inativos.')

    msg.add_alternative(html, subtype='html')

    msg.add_attachment(
        anexo,
        maintype='application',
        subtype='vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        filename='ativos_cd_inativo_rede_estoque_zerado.xlsx'
    )

    return msg
