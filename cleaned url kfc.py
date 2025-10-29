import pandas as pd
import re

file_path = 'cleaned data KFC.csv'
data = pd.read_csv(file_path)

def remove_url(text):
    if isinstance(text, str):
        url_pattern = r'http[s]?://\S+|www\.\S+'
        return re.sub(url_pattern, '', text)
    return text  

for column in data.columns:
    if data[column].dtype == 'object':
        data[column] = data[column].apply(remove_url)

output_path = 'KFC_no_urls.csv'
data.to_csv(output_path, index=False)

output_path
