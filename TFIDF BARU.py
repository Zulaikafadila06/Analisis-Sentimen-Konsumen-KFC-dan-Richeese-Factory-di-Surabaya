# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer

# df = pd.read_csv('Sentiment_Analysis_KFC.csv')

# tfidf_vectorizer = TfidfVectorizer(max_features=5000)
# X_tfidf = tfidf_vectorizer.fit_transform(df['stemmed_tokens'])

# tfidf_df = pd.DataFrame(X_tfidf.toarray(), columns=tfidf_vectorizer.get_feature_names_out())

# df_tfidf = pd.concat([df.reset_index(drop=True), tfidf_df], axis=1)

# df_tfidf.to_csv('KFC_Sentiment_Analysis_TFIDF.csv', index=False)

# print("TF-IDF results have been added to the dataframe and saved to 'Bener_Sentiment_Analysis_with_TFIDF.csv'")

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, ConfusionMatrixDisplay
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
from imblearn.pipeline import Pipeline
import matplotlib.pyplot as plt

# 1. Load Dataset
file_path = 'Sentiment_Analysis_KFC.csv'  # Ganti dengan path file Anda
df = pd.read_csv(file_path)

# Pastikan kolom 'processed_text' ada, jika data Anda masih berupa token
if 'processed_text' not in df.columns:
    df['processed_text'] = df['stemmed_tokens'].apply(lambda x: " ".join(eval(x)) if isinstance(x, str) else x)

# 2. Split Dataset
X = df['processed_text']  # Fitur teks
y = df['sentiment']       # Label (positive, neutral, negative)

# Membagi data dengan stratifikasi
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 3. TF-IDF Vectorization
tfidf = TfidfVectorizer()
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# 4. SMOTE + Undersampling
# SMOTE dengan sampling_strategy untuk meningkatkan kelas minoritas menjadi 80% dari mayoritas
smote = SMOTE(sampling_strategy=0.8, random_state=42)

# Random undersampling untuk mengurangi kelas mayoritas
undersample = RandomUnderSampler(sampling_strategy=0.8, random_state=42)

# Pipeline untuk SMOTE + undersampling
resampling_pipeline = Pipeline(steps=[
    ('smote', smote),
    ('undersample', undersample)
])

# Terapkan pipeline pada data
X_resampled, y_resampled = resampling_pipeline.fit_resample(X_train_tfidf, y_train)

# 5. Train Random Forest Classifier
rf_model = RandomForestClassifier(random_state=42, n_estimators=100)
rf_model.fit(X_resampled, y_resampled)

# 6. Predict and Evaluate
y_pred = rf_model.predict(X_test_tfidf)

# Akurasi
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy after SMOTE + Undersampling: {accuracy:.2f}")

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['negative', 'neutral', 'positive']))

# Confusion Matrix
conf_matrix = confusion_matrix(y_test, y_pred, labels=['negative', 'neutral', 'positive'])
disp = ConfusionMatrixDisplay(confusion_matrix=conf_matrix, display_labels=['negative', 'neutral', 'positive'])
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix: Random Forest Classifier with SMOTE + Undersampling")
plt.show()

# 7. Visualize Resampled Data Distribution
resampled_distribution = pd.Series(y_resampled).value_counts()
resampled_distribution.plot(kind='bar', color=['blue', 'orange', 'green'])
plt.title("Distribution of Resampled Data")
plt.xlabel("Sentiment Classes")
plt.ylabel("Counts")
plt.xticks(rotation=0)
plt.show()
