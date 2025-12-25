Project Overview:

This project focuses on exploratory data analysis (EDA) of a marketing campaign dataset to understand customer behavior, campaign effectiveness and purchasing patterns.
The goal is to extract actionable insights that can help businesses improve campaign performance and customer targeting.

The dataset contains customer demographics, purchase behavior, web activity, and campaign response information.

Dataset Information:

Rows: ~2,200 customers
Columns: Customer demographics, purchase channels, web activity, and campaign acceptance indicators

Project Structure:

Marketing_Campaign_Analysis
│
├── data/
│   ├── raw/                # Original dataset
│   └── processed/          # Cleaned & processed dataset
│
├── scripts/
│   ├── data_cleaning.py
│   ├── memory_optimization.py
│   ├── eda.py
│   ├── visualizations.py
│   └── main.py
│
├── eda_figures/             # All EDA plots
│
├── README.md

What I did in this project?

1. Data Understanding & Cleaning:
I explored column meanings and data types and cleaned column names and standardized formats and ensures no missing or invalid values that can effect analysis.

2. Memory Optimization:
I downcasted numerical columns and converted categorical columns to efficient data type and it improved memory usage for scalability.

3. Exploratory Data Analysis (EDA):

Campaign-wise purchase analysis
Customer engagement distribution
Website visits vs website purchases
Age-based purchasing behavior
Education-level impact on purchases

4. Feature Engineering

Created total campaigns accepted per customer
Created buyer type (one-time vs repeat buyer)
Calculated web conversion rate
Created age and age groups column for better demographic analysis

Key Insights:

1. Campaign 4 generated the highest number of purchases, while Campaign 2 significantly underperformed.
2. Most customers did not accept any campaign, and only around 20% accepted one or more campaigns.
3. 75% of customers show zero campaign engagement, indicating low responsiveness overall.
4. Middle-aged customers show higher purchase activity compared to younger and older age groups.
5. Customers with higher education levels tend to make more purchases on average.
6. Website visits do not always translate into purchases, highlighting conversion inefficiencies.

Tools I Used:

Python
Pandas
NumPy
Matplotlib
Seaborn

Purpose of this project:
This project was built as a portfolio EDA project to demonstrate:

Real-world data handling
Analytical thinking
Clean structuring of analysis code
Insight-driven storytelling

Future Improvements:

Add advanced visualizations
Apply statistical testing
Build predictive models
Improve campaign performance recommendations