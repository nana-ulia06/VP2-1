import matplotlib.pyplot as plt
from wordcloud import WordCloud
from PIL import Image
import numpy as np

with open('text.txt', 'r', encoding='utf-8') as file:
    text = file.read()

mask = np.array(Image.open('mikki_mouse.png'))

wordcloud = WordCloud(width=500, height=500, background_color='white',
mask=mask, contour_color='black', contour_width=1).generate(text)

plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()