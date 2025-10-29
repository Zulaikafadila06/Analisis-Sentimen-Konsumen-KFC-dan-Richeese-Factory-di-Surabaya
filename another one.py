# import pandas as pd
# import matplotlib.pyplot as plt
# from imblearn.over_sampling import SMOTE
# from imblearn.under_sampling import RandomUnderSampler
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, ConfusionMatrixDisplay
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.model_selection import train_test_split
# import seaborn as sns
# from wordcloud import WordCloud
# # # Load dataset
# df = pd.read_csv('Sentiment_Analysis_KFC.csv')
# # df['brand'] = 'Richeese'

# # # Menghitung distribusi sentimen dalam bentuk persentase
# # sentiment_counts = df['sentiment_label'].value_counts(normalize=True) * 100

# # # Plot pie chart
# # plt.figure(figsize=(8, 8))
# # plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', colors=['skyblue', 'orange', 'green'])
# # plt.title('Distribusi Sentimen untuk Brand Richeese (Dalam Persentase)')
# # plt.show()




# # Pastikan sentimen sudah berupa kategori (misalnya: 'negative', 'neutral', 'positive')
# # Jika perlu, lakukan mapping atau pembersihan data pada kolom 'sentiment'

# # Preprocessing: Gabungkan semua ulasan berdasarkan sentimen
# negative_reviews = ' '.join(df[df['sentiment'] == 'negatif']['stemmed_tokens'])
# neutral_reviews = ' '.join(df[df['sentiment'] == 'netral']['stemmed_tokens'])
# positive_reviews = ' '.join(df[df['sentiment'] == 'positif']['stemmed_tokens'])

# # Generate word clouds untuk setiap kategori sentimen
# def generate_wordcloud(text, title):
#     wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
#     plt.figure(figsize=(10, 6))
#     plt.imshow(wordcloud, interpolation='bilinear')
#     plt.title(title)
#     plt.axis('off')
#     plt.show()

# # Word Cloud untuk sentimen negative
# generate_wordcloud(negative_reviews, 'Word Cloud: Negative Sentiment')

# # Word Cloud untuk sentimen neutral
# generate_wordcloud(neutral_reviews, 'Word Cloud: Neutral Sentiment')

# # Word Cloud untuk sentimen positive
# generate_wordcloud(positive_reviews, 'Word Cloud: Positive Sentiment')

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv('2.csv')

# Mengubah kolom 'stemmed_tokens' dari list string menjadi teks murni
df['stemmed_tokens'] = df['stemmed_tokens'].apply(lambda x: ' '.join(eval(x)))

# Preprocessing: Gabungkan semua ulasan berdasarkan sentimen
negative_reviews = ' '.join(df[df['sentiment'] == 'negative']['stemmed_tokens'])
neutral_reviews = ' '.join(df[df['sentiment'] == 'neutral']['stemmed_tokens'])
positive_reviews = ' '.join(df[df['sentiment'] == 'positive']['stemmed_tokens'])

# Generate word clouds untuk setiap kategori sentimen
def generate_wordcloud(text, title):
    if not text.strip():
        print(f"Tidak ada data untuk {title}")
        return
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.title(title)
    plt.axis('off')
    plt.show()

# Word Cloud untuk sentimen negative
generate_wordcloud(negative_reviews, 'Word Cloud: Negative Sentiment')

# Word Cloud untuk sentimen neutral
generate_wordcloud(neutral_reviews, 'Word Cloud: Neutral Sentiment')

# Word Cloud untuk sentimen positive
generate_wordcloud(positive_reviews, 'Word Cloud: Positive Sentiment')
