import pandas as pd

data = {
    'Order_ID': [101,102,103,104,105,106,107],
    'Customer Name': ['Juan Perez','Maria Lopez',None,'Carlos Ruiz','Ana Gomez','Luis Fernandez','Maria Lopez'],
    'Product': ['Laptop','Mouse','Keyboard','Monitor','Tablet','Laptop','mouse'],
    'Price': ['$1,200.50','25.99','45.00','350','550.75','$1,200.50','25.99'],
    'Quantity': [1,2,1,1,1,1,2],
    'Order Date': ['2023-01-15','2023-01-15','2023-01-16','15/01/2023','2023-01-17','2023-01-15','2023-01-15'],
    'City': ['Madrid','Barcelona','barcelona','VALENCIA','Sevilla','Madrid','Barcelona']
}

df = pd.DataFrame(data)

print(df.head(3))
print(df.isnull().sum())
print(df[df.duplicated()])
print(df.nunique())
print(df.info())