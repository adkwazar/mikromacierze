import pandas as pd


#otwieram plik z danymi i wyświetlam zwartość
df = pd.read_csv("GDS810.soft", sep="\t", header=0) 
print(df.head())
samples = df.columns[2:33]


#rysuje rozkład danych
import numpy as np
import matplotlib.pyplot as plt

print()
print("Surowe dane")
df[samples].boxplot(figsize=(15, 5))
plt.xticks(rotation=90)
plt.ylabel("Ekspresja")
plt.show()


print("Dane po zlogarytmowaniu")
df_log = df.copy()
df_log[samples] = np.log2(df_log[samples])

df_log[samples].boxplot(figsize=(15, 5))
plt.xticks(rotation=90)
plt.ylabel("Ekspresja log2")
plt.show()

print()
print()

######################################WYBIERAM KONKRETNY GEN, tutaj TP53
g = df_log[df_log["IDENTIFIER"] == "TP53"]
print(g)  # wszystkie sondy TP53

gen = g[g["ID_REF"].str.endswith("_at")].iloc[0]  # pierwsza sonda _at
##########################################

print()
print("Mediany i odchylenia standardowe dla wybranego genu")
print()

control = df_log.columns[2:11]
incipient = df_log.columns[11:18]
moderate = df_log.columns[18:26]
severe = df_log.columns[26:33]

grupy = {
    "Control": control,
    "Incipient AD": incipient,
    "Moderate AD": moderate,
    "Severe AD": severe
}

wyniki = {}

for nazwa, probki in grupy.items():
    wartosci = gen[probki].astype(float)
    wyniki[nazwa] = {
        "Mediana": wartosci.median(),
        "Odchylenie standardowe": wartosci.std()
    }

wyniki_df = pd.DataFrame(wyniki).T.round(2)
print(wyniki_df)


print()
print("Wyniki testu")
print()
from scipy.stats import kruskal

control = gen[control].astype(float)
incipient = gen[incipient].astype(float)
moderate = gen[moderate].astype(float)
severe = gen[severe].astype(float)

H, p = kruskal(control, incipient, moderate, severe, nan_policy="omit")

print("H-statistic:", H)
print("p-value:", p)

if p < 0.05:
    print("Różnica istotna statystycznie")
else:
    print("Brak istotnych różnic statystycznych")
