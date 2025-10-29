import pandas as pd
import matplotlib.pyplot as plt
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, ConfusionMatrixDisplay
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

# 1. Load dataset
file_path = 'Sentiment_Analysis_KFC.csv'  # Ganti dengan path file Anda
df = pd.read_csv(file_path)

# Pastikan kolom 'processed_text' ada
if 'processed_text' not in df.columns:
    df['processed_text'] = df['stemmed_tokens'].apply(lambda x: " ".join(eval(x)) if isinstance(x, str) else x)

# 2. Split dataset
X = df['processed_text']
y = df['sentiment']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 3. Visualisasi Distribusi Sebelum Balancing
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)  # 1 baris, 2 kolom, grafik pertama
y_train.value_counts().plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title("Distribusi Data Sebelum Balancing")
plt.xlabel("Kelas Sentimen")
plt.ylabel("Jumlah")
plt.xticks(rotation=0)

# 4. TF-IDF Vectorization
tfidf = TfidfVectorizer()
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# 5. Combine SMOTE with Undersampling
smote = SMOTE(random_state=42)
undersampler = RandomUnderSampler(random_state=42)

X_smote, y_smote = smote.fit_resample(X_train_tfidf, y_train)
X_balanced, y_balanced = undersampler.fit_resample(X_smote, y_smote)

# Visualisasi Distribusi Setelah Balancing
plt.subplot(1, 2, 2)  # 1 baris, 2 kolom, grafik kedua
pd.Series(y_balanced).value_counts().plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title("Distribusi Data Setelah Balancing")
plt.xlabel("Kelas Sentimen")
plt.ylabel("Jumlah")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 6. Train Random Forest Classifier
rf_model = RandomForestClassifier(random_state=42, n_estimators=100)
rf_model.fit(X_balanced, y_balanced)

# 7. Predict and evaluate
y_pred = rf_model.predict(X_test_tfidf)

# Akurasi
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy after combining SMOTE and undersampling: {accuracy:.2f}")

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['negative', 'neutral', 'positive']))

# Confusion matrix
labels = ['negative', 'neutral', 'positive']
conf_matrix = confusion_matrix(y_test, y_pred, labels=labels)

disp = ConfusionMatrixDisplay(confusion_matrix=conf_matrix, display_labels=labels)
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix: Random Forest Classifier (SMOTE + Undersampling)")
plt.show()

