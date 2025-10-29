# import pandas as pd

# file_path = 'Stemmer_KFC.csv'
# df = pd.read_csv(file_path)

# positive_words = ["enak", "cepat", "bersih", "luas", "ramah", "nyaman", "bagus", "jagonya", "suka", "sopan", "strategis", "mudah", "baik", "dekat", "senang", "mantap", "sabar", "senyum", "sigap", "asik", "murah", "rekomendasi", "recomended", "lancar", "harum", "teduh", "laku", "muas", "rame", "ok", "cocok", "favorite", "pas", "promo", "lancar", "tenang", "variasi", "sip", "bisa", "kenal", "fast", "gratis", "sippp"]
# negative_words = ["lambat", "kotor", "jelek","asin", "kurang", "aneh", "diare", "lama", "panas", "keras", "lama", "bodoh", "bau", "kecil", "jauh", "kecewa", "buruk", "mahal", "rugi", "risih", "panjang", "malah", "ribet", "diperbaiki", "malas", "encer", "susah", "sedih", "sinis", "lemot", "tapi", "parah", "kosong", "gerah", "jangan", "rusak", "judes", "lagi2", "ubah", "perhati", "batas", "nyata", "bosan", "panjg", "gila", "lalat", "belum", "licin"]

# def determine_sentiment(text):
#     text = text.lower() 
#     pos_count = sum(1 for word in positive_words if word in text)
#     neg_count = sum(1 for word in negative_words if word in text)
#     if pos_count > neg_count:
#         return "positive"
#     elif neg_count > pos_count:
#         return "negative"
#     else:
#         return "neutral"

# df['sentiment'] = df['snippet_baku'].apply(determine_sentiment)

# print(df[['snippet_baku', 'sentiment']].head())

# df.to_csv('Sentiment_Analysis_KFC.csv', index=False)
# print("Hasil analisis sentimen disimpan ke 'KFC_Sentiment_Analysis.csv'")

import pandas as pd
import re

file_path = 'Stemmer_KFC.csv'
df = pd.read_csv(file_path)

positive_words = ["enak", "cepat", "bersih", "luas", "ramah", "nyaman", "bagus", "jagonya", "suka", "sopan", "strategis", 
                  "mudah", "baik", "dekat", "senang", "mantap", "sabar", "senyum", "sigap", "asik", "murah", "rekomendasi", 
                  "recomended", "lancar", "harum", "teduh", "laku", "muas", "rame", "ok", "cocok", "favorite", "pas", "promo", 
                  "lancar", "tenang", "variasi", "sip", "bisa", "kenal", "fast", "gratis", "sippp", "lezat", "terjangkau", 
                  "terbaik", "reliable", "recommended"]

negative_words = ["lambat", "kotor", "jelek", "asin", "kurang", "aneh", "diare", "lama", "panas", "keras", "bodoh", "bau", 
                  "kecil", "jauh", "kecewa", "buruk", "mahal", "rugi", "risih", "panjang", "malah", "ribet", "diperbaiki", 
                  "malas", "encer", "susah", "sedih", "sinis", "lemot", "parah", "kosong", "gerah", "jangan", "rusak", 
                  "judes", "ubah", "perhati", "batas", "nyata", "bosan", "lalat", "belum", "licin", "bermasalah", 
                  "sangat mengecewakan", "tidak sepadan"]

def normalize_text(text):
    text = re.sub(r'(.)\\1{2,}', r'\\1', text)  # Menghapus pengulangan huruf berlebih
    return text

def determine_sentiment(text):
    text = normalize_text(text.lower())  # Normalisasi dan ke huruf kecil
    pos_count = sum(1 for word in positive_words if word in text)
    neg_count = sum(1 for word in negative_words if word in text)
    
    if "tidak" in text:
        pos_count, neg_count = neg_count, pos_count  # Membalikkan nilai jika ada kata negasi
    
    if pos_count > neg_count:
        return "positive"
    elif neg_count > pos_count:
        return "negative"
    else:
        return "neutral"

df['sentiment'] = df['snippet_baku'].apply(determine_sentiment)

print(df[['snippet_baku', 'sentiment']].head())

df.to_csv('1.csv', index=False)
print("Hasil analisis sentimen disimpan ke 'KFC_Sentiment_Analysis.csv'")
