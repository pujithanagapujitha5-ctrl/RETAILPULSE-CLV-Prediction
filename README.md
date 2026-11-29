# RETAILPULSE
## AI-Based Customer Lifetime Value Prediction and Business Analytics System

### Project Overview
RETAILPULSE is a customer analytics system that analyzes retail transaction data to understand customer purchasing behavior, segment customers, and estimate customer spending.

### Objectives
- Analyze customer purchasing patterns.
- Perform RFM analysis.
- Segment customers based on behavior.
- Build a baseline machine learning model.
- Display business insights through an interactive dashboard.

### Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit

### Dataset
Online Retail Dataset containing transaction details such as Customer ID, Invoice, Quantity, Price, and Invoice Date.

### Project Modules
1. Data Cleaning and Preprocessing
2. RFM Analysis
3. Customer Segmentation
4. Model Development
5. Interactive Streamlit Dashboard

### Dashboard Features
- Business Overview
- Customer Insights
- Individual Customer Search
- Model Performance
- Customer Predictions
- CSV Download

### Model Performance
- R² Score: 0.686
- Mean Absolute Error: £780.67

*Note: The current baseline model estimates historical customer spending. These metrics do not establish future customer lifetime value prediction accuracy.*

### How to Run the Project

Install dependencies:

```bash
pip install pandas numpy matplotlib scikit-learn streamlit openpyxl
```

Run the dashboard:

```bash
py -3.13 -m streamlit run app.py
```

### Conclusion
RETAILPULSE helps businesses understand customer behavior, identify customer segments, and explore spending patterns through data analytics and an interactive dashboard.