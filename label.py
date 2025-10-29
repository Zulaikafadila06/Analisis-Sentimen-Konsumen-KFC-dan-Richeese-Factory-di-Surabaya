# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer

# # # Load data dari CSV
# df = pd.read_csv("RicheeseStemmed.csv")


# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval).apply(lambda x: " ".join(x))

# # Inisialisasi TF-IDF Vectorizer
# tfidf_vectorizer = TfidfVectorizer()

# # Transformasi teks menggunakan TF-IDF
# tfidf_matrix = tfidf_vectorizer.fit_transform(df['stemmed_tokens'])

# # Melihat hasil TF-IDF
# print("Fitur TF-IDF:", tfidf_vectorizer.get_feature_names_out())
# print("Representasi TF-IDF:\n", tfidf_matrix.toarray())

# import pandas as pd
# from gensim.models import Word2Vec

# # Load data dari CSV
# df = pd.read_csv("RicheeseStemmed.csv")

# # Mengubah kolom 'stemmed_tokens' menjadi format list untuk Word2Vec
# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval)

# # Melatih model Word2Vec pada token yang ada
# model_word2vec = Word2Vec(sentences=df['stemmed_tokens'], vector_size=100, window=5, min_count=1, sg=0)

# # Membuat rata-rata vektor Word2Vec untuk setiap dokumen
# def avg_word2vec(tokens, model, vector_size):
#     # Jika token kosong, return vektor nol
#     if len(tokens) == 0:
#         return [0] * vector_size
#     # Hitung rata-rata vektor
#     vectors = [model.wv[token] for token in tokens if token in model.wv]
#     return sum(vectors) / len(vectors) if vectors else [0] * vector_size

# # Menambahkan kolom 'word2vec_avg' dengan rata-rata vektor per dokumen
# df['word2vec_avg'] = df['stemmed_tokens'].apply(lambda tokens: avg_word2vec(tokens, model_word2vec, 100))

# # Menyimpan kolom 'word2vec_avg' ke CSV dengan mengonversinya ke string
# df['word2vec_avg'] = df['word2vec_avg'].apply(lambda x: ','.join(map(str, x)))
# df.to_csv("word2vecbaru.csv", index=False)

# # Menguji model dengan kata 'enak'
# test_word = 'enak'
# if test_word in model_word2vec.wv:
#     word_vector = model_word2vec.wv[test_word]
#     print(f"Vektor untuk kata '{test_word}':\n{word_vector}")
# else:
#     print(f"Kata '{test_word}' tidak ditemukan dalam model Word2Vec.")

# print("Hasil Word2Vec rata-rata per dokumen sudah disimpan di word2vecbaru.csv")


# import pandas as pd

# # Load data dari CSV
# df = pd.read_csv("RicheeseStemmed.csv")

# # Mengubah kolom 'stemmed_tokens' dari string menjadi list
# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval)

# # Membuat set untuk menyimpan vocabulary unik
# vocabulary = set()

# # Mengumpulkan semua token dari setiap baris di kolom 'stemmed_tokens'
# for tokens in df['stemmed_tokens']:
#     vocabulary.update(tokens)

# # Mengubah set menjadi list dan mengurutkan
# vocabulary = sorted(list(vocabulary))

# # Menampilkan vocabulary
# print("Vocabulary:", vocabulary)

# # Menyimpan vocabulary ke file CSV
# vocab_df = pd.DataFrame(vocabulary, columns=['vocabulary'])
# vocab_df.to_csv("vocabulary.csv", index=False)

# import pandas as pd
# from collections import Counter

# # Load data dari CSV
# df = pd.read_csv("RicheeseStemmed.csv")

# # Mengubah kolom 'stemmed_tokens' dari string menjadi list
# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval)

# # Menghitung frekuensi kemunculan setiap token
# all_tokens = [token for tokens in df['stemmed_tokens'] for token in tokens]
# token_frequency = Counter(all_tokens)

# # Mengubah hasil frekuensi ke dalam DataFrame
# frequency_df = pd.DataFrame(token_frequency.items(), columns=['token', 'frequency'])

# # Mengurutkan berdasarkan frekuensi
# frequency_df = frequency_df.sort_values(by='frequency', ascending=False).reset_index(drop=True)

# # Menampilkan frekuensi kemunculan
# print(frequency_df)

# # Menyimpan frekuensi ke file CSV
# frequency_df.to_csv("token_frequency.csv", index=False)

# import pandas as pd
# from gensim.models import Word2Vec
# import numpy as np

# # Load data
# df = pd.read_csv("RicheeseStemmed.csv")

# # Konversi string list di kolom 'stemmed_tokens' ke format list
# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval)

# # Daftar kata positif dan negatif
# positive_words = {'enak', 'bagus', 'nyaman', 'murah', 'puas', 'mantap','suka','bersih','ramah','cepat','baik','luas',
#                   'nikmat','nagih','asik','murah','juara','strategis','keren','empuk','lezat','senang',
#                   'gurih'}
# negative_words = {'mahal', 'buruk', 'tidak', 'kurang', 'jelek','lama','kecewa','salah','macet','kecil','susah',
#                   'sedikit','kotor','males','aneh','jutek','judes','gosong'}

# # Step 1: Bangun model Word2Vec dari data stemmed_tokens
# model_word2vec = Word2Vec(sentences=df['stemmed_tokens'], vector_size=100, window=5, min_count=1, sg=0)

# # Fungsi untuk menghitung rata-rata Word2Vec per ulasan
# def calculate_word2vec_avg(tokens):
#     vectors = [model_word2vec.wv[word] for word in tokens if word in model_word2vec.wv]
#     return np.mean(vectors, axis=0) if vectors else np.zeros(model_word2vec.vector_size)

# # Step 2: Hitung jumlah kata positif dan negatif
# def count_sentiment_words(tokens):
#     pos_count = sum(1 for word in tokens if word in positive_words)
#     neg_count = sum(1 for word in tokens if word in negative_words)
#     if pos_count > neg_count:
#         return "positive"
#     elif neg_count> pos_count:
#         return "negative"
#     else:
#         return "neutral"

# # Step 3: Terapkan fungsi-fungsi ini ke data
# df['positive_count'], df['negative_count'] = zip(*df['stemmed_tokens'].apply(count_sentiment_words))
# df['word2vec_avg'] = df['stemmed_tokens'].apply(calculate_word2vec_avg)

# # Step 4: Gabungkan fitur-fitur ini untuk diproses dalam model
# # Anda bisa menyimpan `positive_count`, `negative_count`, dan `word2vec_avg` ke dalam file CSV baru
# feature_df = df[['positive_count', 'negative_count']]
# word2vec_df = pd.DataFrame(df['word2vec_avg'].tolist(), columns=[f'word2vec_{i}' for i in range(100)])
# final_df = pd.concat([feature_df, word2vec_df], axis=1)

# # Save to CSV
# final_df.to_csv("engineered_features.csv", index=False)

# print("Feature engineering selesai dan data disimpan ke 'engineered_features.csv'")

# import pandas as pd
# from gensim.models import Word2Vec
# import numpy as np

# # Load data
# df = pd.read_csv("RicheeseStemmed.csv")

# df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval)

# positive_words = {'enak', 'bagus', 'nyaman', 'murah', 'puas', 'mantap', 'suka', 'bersih', 'ramah', 'cepat', 'baik', 
#                   'luas', 'nikmat', 'nagih', 'asik', 'murah', 'juara', 'strategis', 'keren', 'empuk', 'lezat', 
#                   'senang', 'gurih'}
# negative_words = {'mahal', 'buruk', 'tidak', 'kurang', 'jelek', 'lama', 'kecewa', 'salah', 'macet', 'kecil', 'susah', 
#                   'sedikit', 'kotor', 'males', 'aneh', 'jutek', 'judes', 'gosong',lama, pedesnya, rame, terlalu, panjang, agak, biasa, sayang, habis, kecewa, padahal}




# def count_sentiment_words(tokens):
#     pos_count = sum(1 for word in tokens if word in positive_words)
#     neg_count = sum(1 for word in tokens if word in negative_words)
#     return (pos_count, neg_count)


# sentiment_counts = df['stemmed_tokens'].apply(count_sentiment_words)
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


# df.to_csv("sentimenricheese.csv", index=False)

# print("Feature engineering selesai dan data disimpan ke 'engineered_features.csv'")

import pandas as pd
from gensim.models import Word2Vec
import numpy as np

# Load data CSV positif dan negatif
positive_data = pd.read_csv("formatted_positive_words.csv", header=None, names=['word'])
negative_data = pd.read_csv("formatted_negative_words.csv", header=None, names=['word'])

# Normalisasi kata positif dan negatif
positive_data['word'] = positive_data['word'].str.strip().str.lower()
negative_data['word'] = negative_data['word'].str.strip().str.lower()

# Ambil kata positif dan negatif
positive_words = set(positive_data['word'])
negative_words = set(negative_data['word'])

# Load data utama
main_data = pd.read_csv("Stemmer_KFC.csv")

# Konversi string list di kolom 'stemmed_tokens' ke format list
main_data['stemmed_tokens'] = main_data['stemmed_tokens'].apply(eval)

# Normalisasi token di kolom 'stemmed_tokens'
main_data['stemmed_tokens'] = main_data['stemmed_tokens'].apply(lambda tokens: [token.strip().lower() for token in tokens])

# Fungsi untuk menghitung jumlah kata positif dan negatif
def count_sentiment_words(tokens):
    pos_count = sum(1 for word in tokens if word in positive_words)
    neg_count = sum(1 for word in tokens if word in negative_words)
    return (pos_count, neg_count)

# Hitung jumlah kata positif dan negatif
sentiment_counts = main_data['stemmed_tokens'].apply(count_sentiment_words)
main_data['positive_count'] = sentiment_counts.apply(lambda x: x[0])
main_data['negative_count'] = sentiment_counts.apply(lambda x: x[1])

# Tentukan label sentimen berdasarkan jumlah kata
def determine_sentiment_label(row):
    if row['positive_count'] > row['negative_count']:
        return 'positif'
    elif row['negative_count'] > row['positive_count']:
        return 'negatif'
    else:
        return 'netral'

main_data['sentiment_label'] = main_data.apply(determine_sentiment_label, axis=1)

# Simpan hasil ke file CSV
main_data.to_csv("sentimen_kfc_updated.csv", index=False)

print("Data sentimen diperbarui dan disimpan ke 'sentimen_richeese_updated.csv'")
