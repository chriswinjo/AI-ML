# Superstore Sales Analysis

## Project Overview

This project is an Exploratory Data Analysis (EDA) of the Sample Superstore dataset using Python. The main goal is to clean the data, explore sales and profit trends, and find useful business insights using Pandas and data visualization libraries.

---

## Dataset

The dataset contains information about:

- Region
- State
- Category
- Sub-Category
- Sales
- Quantity
- Discount
- Profit

---

## Tools Used

- Python
- Pandas
- NumPy
- Seaborn
- Matplotlib
- Jupyter Notebook

---

## Project Steps

### 1. Data Loading

- Imported the dataset
- Viewed the data using `head()`, `tail()`, and `info()`

### 2. Data Cleaning

- Checked for missing values
- Checked for duplicate records
- Verified data types

### 3. Exploratory Data Analysis (EDA)

- Summary statistics
- Distribution of Sales and Profit
- Outlier detection using Box Plots
- Correlation Heatmap
- Category-wise and Region-wise analysis

### 4. GroupBy Analysis

- Total sales by region
- Total profit by category
- Top revenue-generating sub-categories by region

### 5. Feature Engineering

Created a new column:

- Revenue per Item = Sales / Quantity

---

## Key Findings

- Sales and Profit have a moderate positive relationship.
- Higher discounts generally reduce profit.
- Some regions generate higher sales than others.
- Different sub-categories contribute differently to revenue.
- Revenue per Item helps understand product performance.

---

## Skills Learned

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Visualization
- GroupBy Operations
- Feature Engineering
- Correlation Analysis
- Business Insights
- Pandas
- Seaborn
- Matplotlib

---

## Project Structure

```
Superstore-Sales-Analysis/
│
├── SampleSuperstore.csv
├── Superstore_Analysis.ipynb
├── README.md
└── images/
```

---

## Future Improvements

- Build an interactive dashboard using Plotly or Streamlit.
- Add more visualizations.
- Analyze customer and product-level performance using a more detailed dataset.

---

## Author

**Chriswin Joseph**