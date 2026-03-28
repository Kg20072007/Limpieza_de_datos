import pandas as pd

data = {
    'producto': ['A', 'B', 'C', 'D'],
    'precio': [25000, 40000, 15000, 30000],
    'cantidad': [5, 3, 10, 4]
}

df = pd.DataFrame(data)

df['total_venta'] = df['precio'] * df['cantidad']

df['descuento'] = df['total_venta'].apply(lambda x: 0.10 if x >= 200000 else 0.05)

df['valor_final'] = df['total_venta'] - (df['total_venta'] * df['descuento'])

print(df)