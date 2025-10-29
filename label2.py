import pandas as pd

file_path = 'Stemmer_KFC.csv'
df = pd.read_csv(file_path)

positive_words = ["enak", "cepat", "bersih", "luas", "ramah", "nyaman", "bagus", "jagonya", "suka", "sopan", "strategis", "mudah", "baik", "dekat", "senang", "mantap", "sabar", "senyum", "sigap", "asik", "murah", "rekomendasi", "recomended", "lancar", "harum", "teduh", "laku", "muas", "rame", "ok", "cocok", "favorite"]
negative_words = ["lambat", "kotor", "jelek","asin", "kurang", "aneh", "diare", "lama", "panas", "keras", "lama", "bodoh", "bau", "kecil", "jauh", "kecewa", "buruk", "mahal", "rugi", "risih", "panjang" "ribet", "diperbaiki", "malas", "encer", "susah", "sedih", "sinis", "lemot", "parah", "kosong", "gerah", "rusak", "judes", "bosan", "gila", "lalat"]

def determine_sentiment(text):
    text = text.lower() 
    pos_count = sum(1 for word in positive_words if word in text)
    neg_count = sum(1 for word in negative_words if word in text)
    if pos_count > neg_count:
        return "positif"
    elif neg_count > pos_count:
        return "negatif"
    else:
        return "netral"

df['sentiment_label'] = df['snippet_baku'].apply(determine_sentiment)

print(df[['snippet_baku', 'sentiment_label']].head())

df.to_csv('sentimen_KFC.csv', index=False)
print("Hasil analisis sentimen disimpan ke 'KFC_Sentiment_Analysis.csv'")

# import pandas as pd
# from gensim.models import Word2Vec
# import numpy as np

# # Load data
# df = pd.read_csv("Stemmer_KFC.csv")

# df['snippet_baku'] = df['snippet_baku'].apply(eval)

# positive_words = ["enak", "cepat", "bersih", "luas", "ramah", "nyaman", "bagus", "jagonya", "suka", "sopan", "strategis", "mudah", "baik", "dekat", "senang", "mantap", "sabar", "senyum", "sigap", "asik", "murah", "rekomendasi", "recomended", "lancar", "harum", "teduh", "laku", "muas", "rame", "ok", "cocok", "favorite"]
# negative_words = ["lambat", "kotor", "jelek","asin", "kurang", "aneh", "diare", "lama", "panas", "keras", "lama", "bodoh", "bau", "kecil", "jauh", "kecewa", "buruk", "mahal", "rugi", "risih", "panjang" "ribet", "diperbaiki", "malas", "encer", "susah", "sedih", "sinis", "lemot", "parah", "kosong", "gerah", "rusak", "judes", "bosan", "gila", "lalat"]


# def count_sentiment_words(tokens):
#     pos_count = sum(1 for word in tokens if word in positive_words)
#     neg_count = sum(1 for word in tokens if word in negative_words)
#     return (pos_count, neg_count)


# sentiment_counts = df['snippet_baku'].apply(count_sentiment_words)
# df['positive_count'] = sentiment_counts.apply(lambda x: x[0])
# df['negative_count'] = sentiment_counts.apply(lambda x: x[1])

# def determine_sentiment_label(row):
#     if row['positive_count'] > row['negative_count']:
#         return 'positif'
#     elif row['negative_count'] > row['positive_count']:
#         return 'negatif'
#     else:
#         return 'netral'

# df['sentiment_label'] = df.apply(determine_sentiment_label, axis=1)


# df.to_csv("sentimen_KFC.csv", index=False)

# print("Feature engineering selesai dan data disimpan ke 'engineered_features.csv'")