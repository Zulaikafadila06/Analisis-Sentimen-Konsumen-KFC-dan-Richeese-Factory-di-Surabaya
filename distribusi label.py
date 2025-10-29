import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Bener_Sentiment_Analysis.csv')

print(df.head())

print("Kolom yang tersedia:", df.columns)

label_counts = df['sentiment'].value_counts()

print("Distribusi Label Sentimen:")
print(label_counts)

label_counts.plot(kind='bar', color=['blue', 'orange'])
plt.title("Distribusi Label Sentimen")
plt.xlabel("Sentimen")
plt.ylabel("Jumlah")
plt.xticks(rotation=0)
plt.show()
