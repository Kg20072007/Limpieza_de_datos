import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'Maria', 'Pedro', 'Juan'],
    'edad': [20, None, 19, 21, None],
    'nota': [4.5, 3.8, None, 4.2, 2.5]
}

df = pd.DataFrame(data)

df['edad'] = df['edad'].fillna(df['edad'].median())
df['nota'] = df['nota'].fillna(df['nota'].mean())

print(df)