import pandas as pd
import matplotlib.pyplot as plt

# CSV file read karo
df = pd.read_csv("books.csv")

df["Price"] = df["Price"].str.replace("Â£", "", regex=False)
df["Price"] = df["Price"].astype(float)

# Top 10 books
top10 = df.head(10)

# Bar Chart
plt.figure(figsize=(12,5))
plt.bar(top10["Book Name"], top10["Price"])

plt.title("Top 10 Book Prices")
plt.xlabel("Book Name")
plt.ylabel("Price")
plt.xticks(rotation=90)

plt.tight_layout()

# Image save
plt.savefig("book_prices.png")

# Show graph
plt.show()

print("Data Visualization Completed Successfully!")