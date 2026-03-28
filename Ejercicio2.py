import pandas as pd

data = {
    'id': [1, 2, 3, 3, 4, 5, 5],
    'nombre': ['Ana', 'Luis', 'Maria', 'Maria', 'Pedro', 'Juan', 'Juan'],
    'edad': [20, 22, 19, 19, 21, 23, 23]
}

df = pd.DataFrame(data)

print("Duplicados:")
print(df[df.duplicated()])

df = df.drop_duplicates()

print("\nDataFrame sin duplicados:")
print(df)   