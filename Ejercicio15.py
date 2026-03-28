import pandas as pd

data = {
    'estudiante': ['Ana','Luis','María','Pedro','Juan','Laura','Sofia'],
    'nota1': [4.5,3.8,4.0,2.5,3.0,4.7,None],
    'nota2': [4.2,3.5,None,3.0,2.8,4.8,4.0],
    'asistencia': [95,70,80,60,50,98,85]
}

df = pd.DataFrame(data)

promedio_general = df[['nota1','nota2']].mean().mean()

df['nota1'] = df['nota1'].fillna(promedio_general)
df['nota2'] = df['nota2'].fillna(promedio_general)

df['promedio'] = (df['nota1'] + df['nota2']) / 2

df['estado'] = df['promedio'].apply(lambda x: 'Aprobado' if x >= 3 else 'Reprobado')

def rendimiento(p):
    if p >= 4.5:
        return 'Excelente'
    elif p >= 4:
        return 'Bueno'
    elif p >= 3:
        return 'Regular'
    else:
        return 'Bajo'

df['rendimiento'] = df['promedio'].apply(rendimiento)

print(df.describe())
print(df)