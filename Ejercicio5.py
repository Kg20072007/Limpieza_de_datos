import pandas as pd

data={
    'ciudad': ['cali', 'POPAYAN', 'Medellin', 'Cali', 'popayan']
}

df= pd.DataFrame(data)

df['ciudad'] = df['ciudad'].str.strip().str.title()

print(df)