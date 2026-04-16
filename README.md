# IMDb Movie Industry Insights (2006-2016)

## 📌 Project Overview
An end-to-end data analysis project investigating factors that drive movie success. This project combines **Python** for data engineering/EDA and **Power BI** for interactive business intelligence.

## 📊 Dashboard Preview
![Dashboard Screenshot](Dashboard_Screenshot.png)

## 🚀 Key Features
* **Data Cleaning (Python):** Handled missing values via median imputation and performed genre "explosion" for granular analysis.
* **Exploratory Data Analysis:** Identified correlations between revenue, runtime, and audience sentiment.
* **Interactive Dashboard (Power BI):** Developed DAX measures and Top-N filters to track director and genre performance.

## 💡 Key Business Insights
1. **Quality vs. Quantity:** The Action genre has the highest volume, but Animation holds the highest average rating.
2. **Success Drivers:** Audience votes show a stronger correlation with Revenue ($0.61$) than critical Metascores ($0.14$).
3. **Top Talent:** Identified the top 10 directors based on average ratings, filtered for statistical significance (min. 2 movies).

## 🛠️ Tech Stack
* **Language:** Python 3.x (Pandas, Seaborn, Matplotlib)
* **Tool:** Power BI Desktop
* **Dataset:** IMDb movies
