# Cafe Sales Data Analysis

## Project Overview
This project focuses on analyzing a Cafe Sales dataset using Python. The main objective is to clean and explore sales data, identify customer purchasing patterns, and discover useful business insights.

## Dataset
- **Dataset:** Cafe Sales Dirty Data
- **Source:** [Kaggle – Cafe Sales Dirty Data](https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training)
- **Data includes:** Transaction ID, Item, Quantity, Price Per Unit, Total Spent, Payment Method, Location, and Transaction Date.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Workflow

### 1. Data Loading
Imported the dataset using Pandas.

### 2. Data Inspection
- Examined rows and columns.
- Checked data types.
- Identified missing values and duplicates.
- Inspected inconsistent entries.

### 3. Data Cleaning
- Handled missing and invalid values.
- Converted numerical columns into appropriate data types.
- Converted transaction dates into datetime format.
- Removed duplicate records where appropriate.

### 4. Exploratory Data Analysis
- Analyzed popular products.
- Examined payment methods.
- Studied order locations.
- Analyzed spending and purchase quantities.
- Explored daily revenue trends.

### 5. Data Visualization
Created charts using Matplotlib and Seaborn to understand sales patterns.

### 6. Business Insights
Identified eight business insights related to product popularity, payment preferences, customer spending, and revenue trends.

## How to Run the Project

1. Clone this repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Install the required libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```

3. Open Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

4. Open `cafe_sales_analysis.ipynb` and run all cells.

## Project Structure

```text
DATA_ANALYSIS/
│
├── cafe_sales_analysis.ipynb
├── README.md
└── cafe_sales.csv
```

*Note: Update the dataset filename in this structure to match your actual filename.*

## Conclusion
This project demonstrates the use of Python for data cleaning, exploratory data analysis, and visualization. It provides insights into cafe sales patterns and shows how data analytics can support business decision-making.

## Author
Soumili Ghosh