# import pandas as pd

# input_file = 'KFC_Clear.csv'
# output_file = 'KFC_Cleaned_Format2.csv'

# def clean_csv(input_file, output_file):
#     try:
#         df = pd.read_csv(input_file)
        
#         required_columns = ['snippet']
        
#         if not all(col in df.columns for col in required_columns):
#             missing_cols = [col for col in required_columns if col not in df.columns]
#             raise ValueError(f"Kolom yang hilang: {', '.join(missing_cols)}")

#         df_cleaned = df.dropna(subset=required_columns)
        
#         df_cleaned.to_csv(output_file, index=False)
#         print(f"File CSV yang sudah dibersihkan telah disimpan ke: {output_file}")
#     except Exception as e:
#         print(f"Terjadi kesalahan: {e}")

# clean_csv(input_file, output_file)

import pandas as pd

input_file = 'KFC_Clear.csv'
output_file = 'KFC_Cleaned_Format2.csv'

def clean_csv(input_file, output_file):
    try:
        # Membaca file CSV input
        df = pd.read_csv(input_file)
        
        # Kolom yang dibutuhkan
        required_columns = ['snippet']
        
        # Memeriksa apakah kolom 'snippet' ada di file input
        if not all(col in df.columns for col in required_columns):
            missing_cols = [col for col in required_columns if col not in df.columns]
            raise ValueError(f"Kolom yang hilang: {', '.join(missing_cols)}")
        
        # Memfilter hanya kolom 'snippet' dan menghapus baris yang kosong
        df_cleaned = df[required_columns].dropna(subset=required_columns)
        
        # Menyimpan file CSV yang telah dibersihkan
        df_cleaned.to_csv(output_file, index=False)
        print(f"File CSV yang sudah dibersihkan telah disimpan ke: {output_file}")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

clean_csv(input_file, output_file)
