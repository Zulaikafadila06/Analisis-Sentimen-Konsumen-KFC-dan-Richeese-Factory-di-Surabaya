import pandas as pd

# List kata positif dan negatif
positive_words = [
    "enak", "cepat", "bersih", "luas", "ramah", "nyaman", "bagus", "jagonya", "suka", "sopan", 
    "strategis", "mudah", "baik", "dekat", "senang", "mantap", "sabar", "senyum", "sigap", "asik", 
    "murah", "rekomendasi", "recomended", "lancar", "harum", "teduh", "laku", "muas", "rame", "ok", 
    "cocok", "favorite", "pas", "promo", "tenang", "variasi", "sip", "bisa", "kenal", "fast", "gratis", 
    "sippp", "lezat", "terjangkau", "terbaik", "reliable", "recommended"
]

negative_words = [
    "lambat", "kotor", "jelek", "asin", "kurang", "aneh", "diare", "lama", "panas", "keras", 
    "bodoh", "bau", "kecil", "jauh", "kecewa", "buruk", "mahal", "rugi", "risih", "panjang", 
    "malah", "ribet", "diperbaiki", "malas", "encer", "susah", "sedih", "sinis", "lemot", "parah", 
    "kosong", "gerah", "jangan", "rusak", "judes", "ubah", "perhati", "batas", "nyata", "bosan", 
    "lalat", "belum", "licin", "bermasalah", "sangat mengecewakan", "tidak sepadan"
]

# Membuat DataFrame
positive_df = pd.DataFrame({"kata": positive_words, "label": "positif"})
negative_df = pd.DataFrame({"kata": negative_words, "label": "negatif"})

# Menggabungkan DataFrame positif dan negatif
sentimen_kfc_df = pd.concat([positive_df, negative_df], ignore_index=True)

# Menyimpan ke file CSV
sentimen_kfc_df.to_csv("kata_sentimen_kfc.csv", index=False)

print("File sentimen_kfc.csv berhasil dibuat!")
