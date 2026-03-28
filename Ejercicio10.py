import pandas as pd

data ={
    'cliente': ['Ana', 'Luis', None, 'Pedro', 'Pedro', 'Juan'],
    'edad': [25, None, 30, 150, 45, -5],
    'compras': [200000, 150000, None, 300000, 3000000, 1000000],
    'ciudad': ['cali', 'POPAYAN', None, 'Cali', 'cali', 'medellin']
}

df = pd.DataFrame(data)

df = df.drop_duplicates()

df['edad'] = df['edad'].fillna(df['edad'].median())
df.loc[(df['edad']< 0)| (df['edad'] > 100), 'edad'] = df['edad'].median()

df['compras'] = df['compras'].fillna(df['compras'].mean())

df['ciudad'] = df['ciudad'].fillna('Desconocido')
df['ciudad'] = df['ciudad'].str.strip().str.title()

print(df)
