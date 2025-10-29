import pandas as pd
import matplotlib.pyplot as plt

# Load dataset ulasan KFC dan Richeese
kfc_file_path = 'sentimen_KFC.csv'  # Path file ulasan KFC
richeese_file_path = 'sentimenricheese.csv'  # Path file ulasan Richeese

kfc_reviews = pd.read_csv(kfc_file_path)
richeese_reviews = pd.read_csv(richeese_file_path)

# Pastikan kolom 'sentiment_label' dan 'snippet' ada
print("Contoh data KFC:")
print(kfc_reviews[['sentiment_label', 'snippet']].head())
print("Contoh data Richeese:")
print(richeese_reviews[['sentiment_label', 'snippet']].head())

# Hitung distribusi sentimen berdasarkan proporsi
kfc_sentiment_dist = kfc_reviews['sentiment_label'].value_counts(normalize=True) * 100
richeese_sentiment_dist = richeese_reviews['sentiment_label'].value_counts(normalize=True) * 100

# Gabungkan distribusi sentimen untuk perbandingan
comparison = pd.DataFrame({
    'Sentiment': ['negatif', 'netral', 'positif'],
    'KFC (%)': [kfc_sentiment_dist.get(sentiment, 0) for sentiment in ['negatif', 'netral', 'positif']],
    'Richeese (%)': [richeese_sentiment_dist.get(sentiment, 0) for sentiment in ['negatif', 'netral', 'positif']]
}).fillna(0)

print("\nPerbandingan Proporsi Sentimen:")
print(comparison)

# Visualisasi perbandingan proporsi
sentiments = comparison['Sentiment']
kfc_percentage = comparison['KFC (%)']
richeese_percentage = comparison['Richeese (%)']

x = range(len(sentiments))
bar_width = 0.4

plt.bar(x, kfc_percentage, width=bar_width, label='KFC', color='blue', align='center')
plt.bar([p + bar_width for p in x], richeese_percentage, width=bar_width, label='Richeese', color='orange', align='center')

plt.xticks([p + bar_width / 2 for p in x], sentiments)
plt.xlabel('Sentiment')
plt.ylabel('Percentage')
plt.title('Sentiment Distribution: KFC vs Richeese')
plt.legend()
plt.show()

# Analisis Ulasan Berdasarkan Aspek Produk (contoh menggunakan kata kunci)
aspects = {
    'Product Quality': ['taste', 'delicious', 'fresh', 'quality'],
    'Service': ['service', 'staff', 'friendly', 'fast'],
    'Price': ['price', 'affordable', 'expensive'],
    'Packaging': ['packaging', 'box', 'container'],
}

# Fungsi untuk memfilter ulasan berdasarkan kata kunci untuk aspek tertentu
def filter_aspect_reviews(reviews, keywords):
    filtered_reviews = reviews[reviews.str.contains('|'.join(keywords), case=False, na=False)]
    return filtered_reviews

# Filter ulasan KFC dan Richeese berdasarkan aspek
kfc_aspect_reviews = {aspect: filter_aspect_reviews(kfc_reviews['snippet'], keywords) for aspect, keywords in aspects.items()}
richeese_aspect_reviews = {aspect: filter_aspect_reviews(richeese_reviews['snippet'], keywords) for aspect, keywords in aspects.items()}

# Menampilkan hasil filter
for aspect in aspects.keys():
    print(f"\nKFC - {aspect}: {len(kfc_aspect_reviews[aspect])} ulasan")
    print(f"Richeese - {aspect}: {len(richeese_aspect_reviews[aspect])} ulasan")
