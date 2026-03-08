# %%
import pandas as pd
import matplotlib.pyplot as plt

# %%
# Membaca dataset
data = pd.read_csv("tips.csv")

# %%
# Menampilkan 5 data teratas
print(data.head())

# %%
# Visualisasi persentase pemberi tip berdasarkan gender
gender_counts = data['sex'].value_counts()

plt.figure(figsize=(6,6))
plt.pie(gender_counts, 
        labels=gender_counts.index, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=['lightblue','lightpink'])

plt.title("Persentase Pemberi Tip Berdasarkan Gender")
plt.show()