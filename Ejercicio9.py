import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'Maria', 'Pedro', 'Juan', 'Laura'],
    'nota': [4.8, 3.9, 4.2, 2.7, 3.5, 4.0],
    'asistencia': [95, 60, 85, 70, 50, 90]
}

df = pd.DataFrame(data)

def estado(row):
    if row['nota'] >= 4.5 and row ['asistencia'] >= 90:
        return 'Excelente'
    elif row['nota'] >=4.0 and row ['asistencia'] >= 80:
        return 'Bueno'
    elif row ['nota'] >=3.0:
        return 'Regular'
    else:
        return 'Bajo'
    
df['estado_academico'] = df.apply(estado, axis=1)

print(df)
    