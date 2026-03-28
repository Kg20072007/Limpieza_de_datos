import pandas as pd

data = {
    'cliente': ['Ana', 'Luis', 'María', 'Pedro', 'Juan'],
    'ingreso': [3000000, 1800000, 4500000, 1200000, 2500000],
    'deuda': [500000, 1500000, 1000000, 900000, 400000]
}

df = pd.DataFrame(data)

df['ratio_deuda'] = df['deuda'] / df['ingreso']

def riesgo(r):
    if r < 0.2:
        return 'Bajo'
    elif r <= 0.5:
        return 'Medio'
    else:
        return 'Alto'

df['riesgo'] = df['ratio_deuda'].apply(riesgo)

print(df)