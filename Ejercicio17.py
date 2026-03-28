import pandas as pd

data = {
    'Employee_ID': ['E001','E002','E003','E004','E005','E002','E006'],
    'Name': ['Ana Garcia','Luis Martinez',None,'Carlos Lopez','Maria Sanchez','Luis Martinez',None],
    'Department': ['Sales','IT','IT','HR','Sales','IT','Finance'],
    'Salary': [45000,52000,None,38000,47000,52000,42000],
    'Join_Date': ['2020-01-15','2019-03-20','2021-05-10',None,'2020-11-30','2019-03-20','2022-02-15'],
    'Performance_Score': [8.5,9.0,7.5,8.0,7.0,9.0,None]
}

df = pd.DataFrame(data)

df = df.drop_duplicates()

df['Name'] = df['Name'].fillna('Empleado Desconocido')

df['Salary'] = df.groupby('Department')['Salary'].transform(lambda x: x.fillna(x.median()))

fecha_comun = df['Join_Date'].mode()[0]
df['Join_Date'] = df['Join_Date'].fillna(fecha_comun)

df['Performance_Score'] = df.groupby('Department')['Performance_Score'].transform(lambda x: x.fillna(x.mean()))

print(df)