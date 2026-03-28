import pandas as pd

data={
    'edad':['20', '22', '19', '21'],
    'nota':['4.5', '3.8', '4.0', '4.2']
}

df = pd.DataFrame(data)

df['edad'] = df['edad'].astype(int)
df['nota'] = df['nota'].astype(float)

print(df.dtypes)