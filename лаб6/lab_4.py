import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

url = 'https://ami.by/catalog/blankets.html'
html = requests.get(url).text
soup = BeautifulSoup (html, 'html.parser')

productName = soup.find_all('div', class_='itemtitle')
productPrice = soup.find_all('div', class_='Price')

# print(soup.prettify())
print(len(productName))
print(len(productPrice))

#2
fName = r"D:\Университет\2 курс\ВП\lab4_py.csv"
with open(fName, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(['Название', 'Цена'])

    for name, price in zip(productName, productPrice):
        writer.writerow([name.text.strip(), price.text.strip()])

print("Данные успешно сохранены в файле")

#3
data = pd.read_csv(fName)

data['Цена'] = data['Цена'].str.replace(' ', '')
data['Цена'] = pd.to_numeric(data['Цена'], errors='coerce')

sortedData = data.sort_values(by='Цена')
print(sortedData)

print(sortedData.head())

statisticsMetric = sortedData.describe()
print(statisticsMetric)

avgPrice = sortedData.groupby('Название')['Цена'].mean().reset_index()
print(avgPrice)

#4
plt.figure(figsize=(15, 15))

plt.subplot(1, 2, 1)
sns.histplot(data['Цена'], bins=20, kde=True)
plt.title('Гистограмма распределения цен')
plt.xlabel('Цена')
plt.ylabel('Частота')

plt.subplot(1,2,2)
sns.boxplot(y=data['Цена'])
plt.title('Распределние цен')
plt.ylabel('Цена')

plt.tight_layout()
plt.show()