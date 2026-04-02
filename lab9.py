import pandas as pd

data = {
    "name":["A","B","C","D"],
    "marks":[90, None, 70, 85]
}

df = pd.DataFrame(data)

# handle missing
df["marks"].fillna(df["marks"].mean(), inplace=True)

print(df)

# filtering
print(df[df["marks"] > 80])

print("Mean:", df["marks"].mean())
print("Median:", df["marks"].median())