import pandas as pd
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

factory = StemmerFactory()
stemmer = factory.create_stemmer()

df = pd.read_csv("Tokenized_KFC.csv")

df['stemmed_tokens'] = df['tokens'].apply(lambda x: [stemmer.stem(token) for token in eval(x)])

df.to_csv("Stemmer_KFC2.csv", index=False)

print("Hasil stemming sudah disimpan di nama_file_stemmed.csv")