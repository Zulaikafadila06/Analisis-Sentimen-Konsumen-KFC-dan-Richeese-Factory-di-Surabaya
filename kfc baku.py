import pandas as pd
import nltk

nltk.download('punkt')

abbreviation_dict = {
    "knp": "kenapa",
    "dgn": "dengan",
    "gak": "tidak",
    "tdk": "tidak",
    "ngga": "tidak",
    "nga": "tidak",
    "ga": "tidak",
    "tp": "tapi",
    "dr": "dari",
    "prosotan": "perosotan",
    "sy": "saya",
    "lg": "lagi",
    "satu2nya": "satu-satunya",
    "utk": "untuk",
    "outdoor": "di luar",
    "indoor": "di dalam",
    "tmpt": "tempat",
    "strategiiiissssssdi": "strategis di",
    "malming": "malam minggu",
    "muntah2saki": "muntah-muntah sakit",
    "krasa": "terasa",
    "ky": "seperti",
    "kyk": "seperti",
    "bok3p": "porno",
    "hemph mantaaapppp": "mantap",
    "banget": "sekali",
    "bgt": "sekali",
    "kids": "anak",
    "friendly": "ramah",
    "happy": "senang",
    "moms": "ibu",
    "customer": "pelanggan",
    "antri": "antre",
    "antrianya": "antre",
    "krn": "karena",
    "klau": "kalau",
    "klo": "kalau",
    "ngeutamain": "mengutamakan",
    "postif": "positif",
    "mgkn": "mungkin",
    "ngebentak": "membentak",
    "ngantri": "antre",
    "blkng": "belakang",
    "lumayn": "lumayan",
    "antian": "antrean",
    "denger": "dengar",
    "recomendedada": "rekomendasi",
    "ssrng": "sering",
    "buru2": "terburu-buru", 
    "bersiiih": "bersih", 
    "slow": "lambat",
    "huhuhu": "sedih", 
    "juteeek": "jutek", 
    "gakbisa": "tidak bisa", 
}

def replace_abbreviations(text):
    words = nltk.word_tokenize(text)
    replaced_words = [abbreviation_dict.get(word, word) for word in words]  
    return ' '.join(replaced_words)

file_path = 'Stopwords_KFC.csv'
data = pd.read_csv(file_path)

data['snippet_baku'] = data['snippet'].apply(replace_abbreviations)

output_file_path = 'Baku_KFC2.csv'
data.to_csv(output_file_path, index=False)

print("Penggantian kata tidak baku selesai. File disimpan di:", output_file_path)

