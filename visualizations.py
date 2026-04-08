import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

engine = create_engine('sqlite:///streaming_data.db')

query = "SELECT original_language, AVG(popularity) as avg_pop FROM movies_raw GROUP BY original_language"
df = pd.read_sql(query, engine)

plt.figure(figsize=(10, 6))
plt.bar(df['original_language'], df['avg_pop'], color='skyblue')

plt.title('Average Popularity by Language', fontsize=14)
plt.xlabel('Language', fontsize=12)
plt.ylabel('Avg Popularity', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.savefig('popularity_chart.png') 
plt.show()

# --- GRÁFICA 2: DISTRIBUCIÓN POR GÉNERO ---

query_genres = """
SELECT main_genre, COUNT(*) as count 
FROM movies_raw 
WHERE main_genre IS NOT NULL 
GROUP BY main_genre 
ORDER BY count DESC
"""
df_genres = pd.read_sql(query_genres, engine)

plt.figure(figsize=(12, 8))

plt.barh(df_genres['main_genre'].iloc[::-1], df_genres['count'].iloc[::-1], color='teal')

plt.title('Movie Distribution by Genre', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Number of Movies', fontsize=12)
plt.ylabel('Genre', fontsize=12)
plt.tight_layout() 


plt.savefig('genre_distribution.png', dpi=300)
print("\n--- Genre distribution chart saved as 'genre_distribution.png' ---")
plt.show()