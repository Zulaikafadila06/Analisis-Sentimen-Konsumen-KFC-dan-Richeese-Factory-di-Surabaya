import pandas as pd
import re

file_path = 'KFC_Cleaned_Format.csv'
data = pd.read_csv(file_path, encoding='utf-8')

words_to_remove = r'\b(yang|dan|yg|jg|juga|nya|lah|jd|sih|jadi|aja|lalu|tahun|di|tempat|ada|untuk|tidak|buat|saya|dari|ini|karena)\b'

def remove_words(text):
    if isinstance(text, str): 
        text = re.sub(words_to_remove, '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s+', ' ', text).strip()
    return text

data = data.applymap(remove_words)

output_path = 'Stopwords_KFC.csv'
data.to_csv(output_path, index=False, encoding='utf-8')

print("File berhasil disimpan tanpa kata-kata yang sering muncul di setiap baris.")