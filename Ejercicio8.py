import pandas as pd

data = {
    'id': [1, 2, 3, 3, 4, 5],
    'nombre': ['Ana', 'Luis', None, 'Maria', 'Pedro', 'Juan'],
    'edad': [20, None, 150, 19, 21, 200],
    'nota': [4.5, 3.8, None, 4.0, None, 2.5],
    'ciudad': ['cali ', 'POPAYAN', None, 'Cali ', ' popayan', 'Medellin']
}

df = pd.DataFrame(data)

df = df.drop_duplicates()

df['nombre'] = df['nombre'].fillna('Desconocido')

df['edad'] = df['edad'].fillna(df['edad'].median())
df.loc[df['edad'] > 100, 'edad'] = df['edad'].median()

df['nota'] = df['nota'].fillna(df['nota'].mean())

df['ciudad'] = df['ciudad'].fillna('Desconocido')
df['ciudad'] = df['ciudad'].str.strip().str.title()

df['estado'] = df['nota'].apply(lambda x: 'Aprobado' if x >= 4 else 'Reprobado')

print(df)