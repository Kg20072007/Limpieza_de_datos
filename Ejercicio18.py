import pandas as pd

data = {
    'Product_ID': ['P001','P002','P003','P004','P005','P006'],
    'Product_Name': ['laptop gaming','MOUSE INALAMBRICO','Teclado Mecanico','monitor 4k','AURICULARES GAMER','silla ergonomica'],
    'Category': ['Electronica','Accesorio','Electronica','electronica','accesorio','Mobiliario'],
    'Price_USD': [1200.50,45.99,89.99,350.00,129.99,299.99],
    'Weight_g': [2500,150,800,5500,350,12500],
    'Stock': [15,120,45,28,67,12],
    'Rating': ['4.5/5','3.8/5','4.2/5','4.7/5','4.0/5','4.9/5']
}

df = pd.DataFrame(data)

df['Product_Name'] = df['Product_Name'].str.title()

df['Category'] = df['Category'].str.title()

df['Price_EUR'] = (df['Price_USD'] * 0.92).round(2)

df['Weight_kg'] = (df['Weight_g'] / 1000).round(3)

df['Rating'] = df['Rating'].str.replace('/5','').astype(float)

def stock_status(s):
    if s < 20:
        return 'Bajo'
    elif s <= 50:
        return 'Medio'
    else:
        return 'Alto'

df['Stock_Status'] = df['Stock'].apply(stock_status)

print(df)