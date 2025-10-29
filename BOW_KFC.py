import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

df = pd.read_csv("Stemmer_KFC.csv")

df['stemmed_tokens'] = df['stemmed_tokens'].apply(eval).apply(lambda x: " ".join(x))

count_vectorizer = CountVectorizer()

bow_matrix = count_vectorizer.fit_transform(df['stemmed_tokens'])

bow_df = pd.DataFrame(bow_matrix.toarray(), columns=count_vectorizer.get_feature_names_out())

print(bow_df)

bow_df.to_csv("BOW_KFC.csv", index=False)
print("Data Bag of Words disimpan ke 'BOW_KFC.csv'")

bow_df_loaded = pd.read_csv("BOW_KFC.csv")


word_frequencies = bow_df_loaded.sum(axis=0)

frequency_df = pd.DataFrame(word_frequencies, columns=['frequency'])
frequency_df.index.name = 'token'

sorted_frequency_df = frequency_df.sort_values(by='frequency', ascending=False).reset_index()

print(sorted_frequency_df.head(10))

sorted_frequency_df.to_csv("sorted_frequency_KFC.csv", index=False)
print("Frekuensi kata terurut disimpan ke 'sorted_frequency_KFC.csv'")
