import pandas as pd
import re

file_path = 'data.KFC.csv' 
data = pd.read_csv(file_path)

def remove_punctuation(text):
    if isinstance(text, str):  
        return re.sub(r'[^\w\s]', '', text)
    return text

data['snippet'] = data['snippet'].apply(remove_punctuation)

print(data[['snippet']].head())

data.to_csv('cleaned data KFC.csv', index=False)  
