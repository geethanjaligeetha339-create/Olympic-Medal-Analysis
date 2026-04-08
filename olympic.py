# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Step 1: Create Sample Dataset
# -------------------------------
data = {
    "Country": ["India", "USA", "China", "India", "USA", "China",
                "UK", "Germany", "Japan", "Australia"],
    "Year": [2012, 2012, 2012, 2016, 2016, 2016,
             2016, 2016, 2016, 2016],
    "Gold": [0, 46, 38, 0, 46, 26, 27, 17, 12, 8],
    "Silver": [2, 28, 27, 1, 37, 18, 23, 10, 8, 11],
    "Bronze": [4, 29, 23, 1, 38, 26, 17, 15, 21, 10]
}

df = pd.DataFrame(data)

# Add Total column
df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]

# Save dataset (optional)
df.to_csv("olympics.csv", index=False)

# -------------------------------
# Step 2: Load Dataset
# -------------------------------
df = pd.read_csv("olympics.csv")

print("Dataset Preview:\n", df.head())

# -------------------------------
# Step 3: Group Data by Country
# -------------------------------
country_medals = df.groupby("Country")[["Gold", "Silver", "Bronze", "Total"]].sum()

# Top 10 countries
top10 = country_medals.sort_values(by="Total", ascending=False).head(10)

print("\nTop 10 Countries:\n", top10)

# -------------------------------
# Step 4: Bar Chart (Total Medals)
# -------------------------------
plt.figure()
top10["Total"].plot(kind="bar")
plt.title("Top 10 Countries by Total Olympic Medals")
plt.xlabel("Country")
plt.ylabel("Total Medals")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# Step 5: Stacked Bar Chart
# -------------------------------
plt.figure()
top10[["Gold", "Silver", "Bronze"]].plot(kind="bar", stacked=True)
plt.title("Medal Distribution (Top Countries)")
plt.xlabel("Country")
plt.ylabel("Medals")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# Step 6: Heatmap
# -------------------------------
plt.figure()
sns.heatmap(top10[["Gold", "Silver", "Bronze"]], annot=True)
plt.title("Heatmap of Medal Counts")
plt.show()

# -------------------------------
# Step 7: Year-wise Trend
# -------------------------------
yearly = df.groupby("Year")["Total"].sum()

plt.figure()
yearly.plot(marker='o')
plt.title("Total Medals Over Years")
plt.xlabel("Year")
plt.ylabel("Total Medals")
plt.grid()
plt.show()

# -------------------------------
# Step 8: Country-specific Analysis (India)
# -------------------------------
india = df[df["Country"] == "India"]

plt.figure()
plt.plot(india["Year"], india["Total"], marker='o')
plt.title("India Olympic Medal Trend")
plt.xlabel("Year")
plt.ylabel("Total Medals")
plt.grid()
plt.show()