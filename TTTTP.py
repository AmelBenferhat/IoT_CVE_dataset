import pandas as pd

# قراءة الملف
df = pd.read_csv("IoT_CVE_dataset_API.csv")

# طباعة كل سجل بسطره مع ترقيم
for index, row in df.iterrows():
    print(f"{index + 1} : {row['CVE_ID']} | {row['Description']}")