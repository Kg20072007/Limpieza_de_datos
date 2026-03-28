import pandas as pd

data ={
    'nombre':['Ana', 'Luis', 'Maria', 'Pedro', 'Juan'],
    'edad':[20, 22, 150, 19, 200]
}

df = pd.DataFrame(data)

mediana = df['edad'].median()

df.loc[df['edad'] >100, 'edad'] = mediana

print(df)