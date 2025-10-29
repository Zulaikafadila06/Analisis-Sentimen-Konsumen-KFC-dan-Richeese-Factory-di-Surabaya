import pandas as pd

file_path = 'clear data kfc.csv'
with open(file_path, 'r', encoding='utf-8') as file:
    content = file.read()

content = content.replace('"', '')

output_path = 'KFC_Clear.csv'
with open(output_path, 'w', encoding='utf-8') as file:
    file.write(content)

print("File berhasil disimpan tanpa tanda kutip.")

