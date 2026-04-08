# 🎬 Movie Data Pipeline & Analysis

## 📌 Project Overview
This project is an end-to-end data pipeline that extracts movie information from the **TMDB API**, processes it using **Python**, and stores it in a **SQLite** database. It includes advanced SQL analysis and visual representations of the data.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Database:** SQLite
- **Libraries:** Pandas, SQLAlchemy, Matplotlib, Requests
- **Environment:** Conda

## 📊 Key Visualizations
### 1. Popularity by Language
![Popularity Chart](./popularity_chart.png)

### 2. Genre Distribution
![Genre Distribution](./genre_distribution.png)

## 🚀 Analytical Insights
I used **Advanced SQL (Window Functions)** to rank movies by popularity within their original language, identifying top-performing titles across different global markets.

## 📂 Project Structure
- `extract_load.py`: API connection and database population.
- `advanced_analysis.py`: SQL queries and data transformation.
- `visualizations.py`: Generation of analytical charts.
- `top_movies_report.csv`: Final exported analysis report.
