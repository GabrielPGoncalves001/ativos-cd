from ..utils.config import PATH_SALVAR
import os

def load_relatorio_dep(df):
    cam = os.path.join(PATH_SALVAR,'MIXASUN.csv')
    
    try:
        df.to_csv(cam, index=False)
        print(f'[OK] Base import salva como {cam}.')
    except Exception as e:
        raise (f'[ERRO] Erro tentando salvar base em {PATH_SALVAR}') from e 
    