import pandas as pd
import re
from nltk.tokenize import word_tokenize
import nltk

nltk.download('punkt')

file_path = 'Baku_KFC.csv'
data = pd.read_csv(file_path)

print(data.columns)

teks_kolom = 'snippet_baku'  

def bersihkan_dan_tokenisasi(teks):
    teks = teks.lower()
    teks = re.sub(r'[^\w\s]', '', teks)
    tokens = word_tokenize(teks)
    return tokens

data['tokens'] = data[teks_kolom].apply(bersihkan_dan_tokenisasi)

print(data[['tokens']])

data.to_csv('Tokenized_KFC2.csv', index=False)