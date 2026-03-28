import pandas as pd

data = {
    'cliente': ['A', 'B', 'C', 'D', 'E', 'F'],
    'total_compras': [120000, 450000, 800000, 250000, 600000, 300000]
}

df = pd.DataFrame(data)

def segmento(valor):
    if valor >= 700000:
        return 'Premium'
    elif valor >= 400000:
        return 'Oro'
    elif valor >= 200000:
        return 'Plata'
    else:
        return 'Bronce'

df['segmento'] = df['total_compras'].apply(segmento)

print(df)