import pandas as pd

dane = {
    "postac": [
        "Rycerz A", "Rycerz  B", "Rycerz C",
        "Mag A", "Mag B", "Mag C",
        "Lucznik A", "Lucznik B", "Lucznik C"
    ],
    "klasa": [
        "Wojownik", "Wojownik", "Wojownik",
        "Mag", "Mag", "Mag",
        "Lucznik", "Lucznik", "Lucznik"
    ],
    "atak": [70, 75, 65, 95, 100, 90, 85, 82, 88],
    "obrona": [90, 85, 95, 35, 30, 40, 50, 55, 45],
    "wygrane": [6, 7, 5, 8, 7, 6, 7, 6, 8]
}

df = pd.DataFrame(dane)
df.loc[df["postac"] == "Mag B", "atak"] = 90
print("Zadanie 1 NAZWY POSTACI : ")
print(df[["klasa", "postac","atak", "wygrane"]])
print()
print("Zadanie 2 ŚREDNI ATAK k: ")
print(df["atak"].mean())
print()

print("Zadanie 3 NAJWIĘSZKA ILOŚĆ WYGRANYCH: ")
print(df["wygrane"].max())
print("------------------------------------------------")

print("Zadanie 4: Zmiana ataku Rycerza A na 100")
df_zad4 = df.copy()
df_zad4.loc[df_zad4["postac"] == "Rycerz A", "atak"] = 100
print("Średni atak po zmianie: ")
print(df_zad4["atak"].mean())
print("------------------------------------------------")

print("Zadanie 5 POSTACIE KTÓRE WYGRAŁY MINIMUM 7 RAZY : ")
print()
print(df[df["wygrane"] >= 7])
print("------------------------------------------------")

print("Zadanie 6 Obrażenia od największych do najmniejszych")
print()
print(df.sort_values("atak", ascending=False))
print("------------------------------------------------")

print("Zadanie 7 ŚREDNI ATAK KAŻDEJ KLASY")
print()
print(df.groupby("klasa")["atak"].mean())
print("------------------------------------------------")

print("Zadanie 8 ZMIANA ATAK MAGA B NA 90 I NOWY ŚREDNI ATAK MAGÓW")
print()
df.loc[df["postac"] == "Mag B", "atak"] = 90
print(df.groupby("klasa")["atak"].mean())
print("------------------------------------------------")