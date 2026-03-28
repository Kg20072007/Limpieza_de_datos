import pandas as pd

data = {
    'nombre': ['Ana', None, 'María', 'Pedro'],
    'edad': [20, 22, None, 21],
    'nota': [4.5, 3.8, None, 4.2]
}

df = pd.DataFrame(data)

print("Valores nulos:")
print(df.isnull())

print("\nCantidad de nulos por columna:")
print(df.isnull().sum())