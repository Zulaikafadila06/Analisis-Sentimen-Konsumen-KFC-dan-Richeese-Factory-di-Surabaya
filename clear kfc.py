import pandas as pd

file_path = 'KFC_no_urls.csv'
data = pd.read_csv(file_path)

selected_columns = data[['page', 'name', 'rating', 'date', 'snippet']]

output_path = 'clear data kfc.csv'
selected_columns.to_csv(output_path, index=False)

print("File berhasil disimpan tanpa kolom link dan thumbnail.")