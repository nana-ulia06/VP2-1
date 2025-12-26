import matplotlib.pyplot as plt
from wordcloud import WordCloud
from PIL import Image
import numpy as np
import re

stop_words = {"и", "в", "на", "с", "по", "за", "из", "у", "не", "что", "как", "но", "или", "а", "же", "для"}

with open('text.txt', 'r', encoding='utf-8') as file:
    text = file.read()

words = re.findall(r'\b\w+\b', text.lower())  # Разбиваем текст на слова
filtered_text = " ".join([word for word in words if word not in stop_words])  # Удаляем стоп-слова

mask = np.array(Image.open('mikki_mouse.png'))

wordcloud = WordCloud(width=500, height=500, background_color='white',
mask=mask, contour_color='black', contour_width=1).generate(filtered_text)

plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()