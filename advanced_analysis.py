import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///streaming_data.db')

query = """
SELECT 
    title, 
    original_language, 
    popularity,
    RANK() OVER (PARTITION BY original_language ORDER BY popularity DESC) as rank_per_lang
FROM movies_raw
WHERE popularity IS NOT NULL
"""

df_ranked = pd.read_sql(query, engine)

top_per_lang = df_ranked[df_ranked['rank_per_lang'] == 1]
print("\n--- The Top Movie of Each Language ---")
print(top_per_lang)

top_per_lang.to_csv('top_movies_report.csv', index=False)

print("\n--- Report successfully exported to 'top_movies_report.csv' ---")