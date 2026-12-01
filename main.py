from ativos_dep.src.pipelines.pipes import extract, transform, load

df_base, df_dados = extract()

job, html = transform(df_base, df_dados)

load(job, html)