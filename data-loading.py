# Part 1: Data Loading and Exploration

import pandas as pd

# Load the dataset (make sure metadata.csv is in your working directory)
df = pd.read_csv("metadata.csv.zip")

# Examine first 5 rows
print("First 5 rows:")
print(df.head())

# DataFrame dimensions
print("\nShape of DataFrame (rows, columns):", df.shape)

# Data structure & column info
print("\nInfo about dataset:")
print(df.info())

# Missing values count
print("\nMissing values per column:")
print(df.isnull().sum())

# Basic statistics for numerical columns
print("\nDescriptive statistics:")
print(df.describe())


# Part 2: Cleaning and Preparation

# Handle missing data: drop columns with too many missing values (e.g., > 70%)
missing_percent = df.isnull().mean() * 100
cols_to_drop = missing_percent[missing_percent > 70].index
df_cleaned = df.drop(columns=cols_to_drop)

# Fill missing publish_time with a placeholder (or drop)
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')
df_cleaned = df_cleaned.dropna(subset=['publish_time'])  # drop rows without date

# Extract year from publish_time
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create new column: word count of abstract
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].astype(str).apply(lambda x: len(x.split()))

print("After cleaning:", df_cleaned.shape)

import matplotlib.pyplot as plt
from wordcloud import WordCloud

# 1. Count papers by year
year_counts = df_cleaned['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Publications")
plt.show()

# 2. Top journals publishing COVID-19 research
top_journals = df_cleaned['journal'].value_counts().head(10)
top_journals.plot(kind="bar")
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Journal")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45, ha="right")
plt.show()

# 3. Word frequency in titles
all_titles = " ".join(df_cleaned['title'].astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)

plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.show()

# 4. Distribution of papers by source
df_cleaned['source_x'].value_counts().head(10).plot(kind="bar")
plt.title("Top Sources of Publications")
plt.xlabel("Source")
plt.ylabel("Count")
plt.xticks(rotation=45, ha="right")
plt.show()

