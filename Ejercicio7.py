import pandas as pd

data={
    'nombre':['Ana', 'Luis', 'Maria', 'Pedro'],
    'nota':[4.5, 3.8, 4.0, 2.9]
}

df= pd.DataFrame(data)

df['estado'] = df['nota'].apply(lambda x: 'Aprobado' if x >= 4 else 'Reprobado')

print(df)