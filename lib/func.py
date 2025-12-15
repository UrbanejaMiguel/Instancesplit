import pandas as pd
import numpy as np

def get_data(path):
    df=pd.read_excel(path)
    return df

def get_instances(rows,num):
    while True:
        try:
            n = int(num)
            if n <= 0:
                print("El número debe ser mayor que cero.")
            elif n > rows:
                print(f"El número de partes ({n}) es mayor que el número de filas ({rows}).")
                print("Elige un número menor o igual al número de filas")
            else:
                return n
        except ValueError:
            print("Por favor, introduce un número entero.")

def split_df(df,n,key):
    total = len(df)
    base = total // n
    extra = total % n
    sizes = np.array([base + 1]*extra + [base]*(n - extra))
    grupos = np.repeat(np.arange(1, n+1), sizes)
    Key = pd.Series(grupos, index=df.index).map(lambda i: f"{key}_{i}")
    return pd.concat([Key.rename('Key'), df], axis=1)

def export_csv(df,path):
    df.to_csv(f"{path.rsplit('/', 1)[0]}/BBDD.csv",index=False,encoding='utf-8-sig')
