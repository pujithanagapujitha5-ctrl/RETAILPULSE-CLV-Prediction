
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

doc = Document()

# Page setup
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Font setup
styles = doc.styles
styles["Normal"].font.name = "Times New Roman"
styles["Normal"].font.size = Pt(12)

for style_name in ["Heading 1", "Heading 2"]:
    styles[style_name].font.name = "Times New Roman"

# Page number footer
for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    run._r.addnext(field)


def add_heading(text):
    doc.add_heading(text, level=1)


def add_para(text):
    p = doc.add_paragraph(text)
    p.paragraph_format.line_spacing = 1.5


def add_chart(filename, caption):
    path = os.path.join("reports", filename)

    if os.path.exists(path):
        doc.add_picture(path, width=Inches(5.8))
        p = doc.add_paragraph(caption)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        add_para("Chart not found: " + filename)


# 1. Title Page
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.add_run("\n\n\nRETAILPULSE\n").bold = True
title.add_run(
    "AI-Based Customer Lifetime Value Prediction\n\n"
).bold = True
title.add_run(
    "INTERNSHIP PROJECT REPORT\n\n\n"
)
title.add_run("Submitted by: [YOUR NAME]\n")
title.add_run("Student ID: [YOUR STUDENT ID]\n")
title.add_run("College: [YOUR COLLEGE NAME]\n")
title.add_run("Department: [YOUR DEPARTMENT]\n\n")
title.add_run("Internship ID: AI-ML-078\n")
title.add_run("Academic Year: 2026–2027")
doc.add_page_break()

# 2. Declaration and Acknowledgement
add_heading("2. Declaration")
add_para(
    "I hereby declare that the project titled RETAILPULSE - "
    "AI-Based Customer Lifetime Value Prediction is prepared "
    "as part of my internship project work. The implementation "
    "and results presented in this report are based on the "
    "project work carried out by me."
)
add_para("Student Signature: ____________________")
add_heading("Acknowledgement")
add_para(
    "I express my sincere gratitude to my institution, faculty "
    "members, internship coordinators and everyone who supported "
    "me during the development of this project."
)
doc.add_page_break()

# 3. Abstract
add_heading("3. Abstract")
add_para(
    "RETAILPULSE is a customer analytics project that applies "
    "machine learning techniques to estimate customer lifetime "
    "value using historical retail transaction data. The project "
    "uses the Online Retail dataset and performs data cleaning, "
    "customer-level aggregation, RFM analysis, feature engineering "
    "and regression modelling. Gradient Boosting and XGBoost are "
    "compared using regression evaluation metrics. A Flask-based "
    "application provides individual customer estimation and "
    "batch CSV prediction. A Streamlit dashboard and visualizations "
    "support customer segmentation and business analysis."
)

# 4. Table of Contents
add_heading("4. Table of Contents")
sections = [
    "1. Title Page",
    "2. Declaration and Acknowledgement",
    "3. Abstract",
    "4. Table of Contents",
    "5. List of Abbreviations, Figures and Tables",
    "6. Introduction",
    "7. Problem Statement",
    "8. Existing System",
    "9. Proposed System",
    "10. Objectives",
    "11. Scope of Work",
    "12. Literature Survey",
    "13. Methodology",
    "14. Results and Discussion",
    "15. Conclusion",
    "16. Future Scope",
    "17. References",
    "18. Dataset Link"
]
for item in sections:
    add_para(item)

# 5. Lists
add_heading("5. List of Abbreviations, Figures and Tables")
add_para("CLV - Customer Lifetime Value")
add_para("RFM - Recency, Frequency and Monetary")
add_para("ML - Machine Learning")
add_para("CSV - Comma Separated Values")
add_para("RMSE - Root Mean Squared Error")
add_para("MAE - Mean Absolute Error")
add_para("R² - Coefficient of Determination")
add_para("Figures: Customer segments, CLV distribution, model comparison and diagnostic charts.")
add_para("Tables: Model evaluation and customer feature summaries.")

# 6. Introduction
add_heading("6. Introduction")
add_para(
    "Customer Lifetime Value is an important concept in retail "
    "analytics. It represents an estimate of the value associated "
    "with a customer over a defined relationship or analysis "
    "period. Understanding customer purchase patterns helps "
    "businesses study customer engagement, spending behaviour "
    "and retention opportunities."
)
add_para(
    "Retail transaction data contains useful information such "
    "as invoice dates, quantities, unit prices and customer "
    "identifiers. Machine learning and data analytics can "
    "transform this information into customer-level insights."
)

# 7. Problem Statement
add_heading("7. Problem Statement")
add_para(
    "Retail businesses often manage large volumes of transaction "
    "records. Analysing each customer manually is difficult. "
    "The project addresses the need for a systematic approach "
    "to clean transaction data, summarize customer behaviour, "
    "estimate a formula-derived CLV measure and present results "
    "through an accessible application."
)

# 8. Existing System
add_heading("8. Existing System")
add_para(
    "Traditional customer analysis may rely on spreadsheets "
    "and manual calculations. Such processes can be time-consuming "
    "and may not provide consistent customer-level summaries. "
    "The proposed project automates data preparation, feature "
    "engineering, model evaluation and prediction presentation."
)

# 9. Proposed System
add_heading("9. Proposed System")
add_para(
    "The proposed RETAILPULSE system consists of data ingestion, "
    "data cleaning, RFM analysis, feature engineering, regression "
    "model training, evaluation, visualization and web deployment."
)
add_para(
    "System flow: Online Retail Dataset -> Data Cleaning -> "
    "RFM Analysis -> Feature Engineering -> Model Training -> "
    "Model Evaluation -> Flask Prediction Application."
)
add_para(
    "The Flask application accepts individual customer inputs "
    "and CSV files for batch prediction. The Streamlit dashboard "
    "provides additional analytical views."
)

# 10. Objectives
add_heading("10. Objectives")
for item in [
    "Load and inspect the Online Retail dataset.",
    "Clean missing and invalid transaction records.",
    "Calculate customer-level RFM features.",
    "Engineer features for customer value analysis.",
    "Train and compare Gradient Boosting and XGBoost.",
    "Evaluate models using R², MAE and RMSE.",
    "Generate visualizations for analytical interpretation.",
    "Develop a Flask interface for individual and batch estimation."
]:
    add_para(item)

# 11. Scope
add_heading("11. Scope of Work")
add_para(
    "The project focuses on historical retail transaction "
    "analysis, customer segmentation, formula-derived CLV "
    "estimation and web-based presentation. The current target "
    "is derived from historical Monetary, Recency and Frequency "
    "features. Therefore, the model estimates that constructed "
    "target and should not be interpreted as independently "
    "validated future revenue."
)

# 12. Literature Survey
add_heading("12. Literature Survey")
add_para(
    "RFM analysis is a widely used framework for summarizing "
    "customer behaviour through recency, frequency and monetary "
    "value. Regression methods such as Gradient Boosting and "
    "XGBoost can model relationships between engineered features "
    "and a numerical target. Standardization and cross-validation "
    "are common practices in machine learning workflows."
)
add_para(
    "The Online Retail dataset provides transaction-level "
    "information suitable for exploratory analysis and customer "
    "behaviour studies."
)

# 13. Methodology
add_heading("13. Methodology")
add_heading("13.1 Dataset")
add_para(
    "The project uses the UCI Online Retail dataset containing "
    "retail transaction records. The data includes invoice "
    "numbers, stock codes, descriptions, quantities, invoice "
    "dates, unit prices, customer identifiers and country."
)
add_heading("13.2 Data Cleaning")
add_para(
    "The data preparation process handles missing customer "
    "identifiers, cancellation records, invalid quantities "
    "and non-positive unit prices. Transaction value is "
    "calculated from quantity and unit price."
)
add_heading("13.3 RFM Analysis")
add_para(
    "Recency represents the number of days since the customer's "
    "last purchase. Frequency represents purchase activity, "
    "and Monetary represents historical spending."
)
add_heading("13.4 Feature Engineering")
add_para(
    "Additional features include total quantity, average order "
    "value, customer tenure, logarithmic monetary value and "
    "RFM scores."
)
add_heading("13.5 Target Construction")
add_para(
    "The project constructs a weighted CLV target using "
    "historical monetary value, a recency factor and logarithmic "
    "frequency. Since these same historical variables are also "
    "model inputs, evaluation measures the ability to reproduce "
    "the constructed formula rather than predict independent "
    "future customer revenue."
)
add_heading("13.6 Model Training")
add_para(
    "Gradient Boosting Regressor and XGBoost Regressor are "
    "trained using a training and testing split. StandardScaler "
    "and GridSearchCV are used in the model development pipeline."
)
add_heading("13.7 Evaluation")
add_para(
    "R², Mean Absolute Error and Root Mean Squared Error are "
    "used to assess test performance. Three-fold cross-validation "
    "is used to examine consistency across folds."
)

# 14. Results and Discussion
add_heading("14. Results and Discussion")
add_para(
    "The project generates customer segmentation, spending "
    "distribution, model comparison, feature importance and "
    "prediction diagnostic visualizations. The following "
    "figures are generated from the local project outputs."
)

charts = [
    ("customer_segments.png", "Figure 1: Customer Segmentation"),
    ("monetary_distribution.png", "Figure 2: Monetary Distribution"),
    ("recency_frequency.png", "Figure 3: Recency versus Frequency"),
    ("model_comparison.png", "Figure 4: Model Comparison"),
    ("feature_importance.png", "Figure 5: Feature Importance"),
    ("actual_vs_predicted.png", "Figure 6: Actual versus Predicted"),
    ("residual_plot.png", "Figure 7: Residual Plot"),
    ("clv_distribution.png", "Figure 8: CLV Distribution"),
    ("correlation_heatmap.png", "Figure 9: Correlation Heatmap")
]

for filename, caption in charts:
    add_chart(filename, caption)

add_heading("14.1 Model Evaluation")
comparison_path = "reports/model_comparison.csv"

if os.path.exists(comparison_path):
    df = __import__("pandas").read_csv(comparison_path)
    table = doc.add_table(rows=1, cols=len(df.columns))
    table.style = "Table Grid"

    for i, col in enumerate(df.columns):
        table.rows[0].cells[i].text = str(col)

    for _, row in df.iterrows():
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)

add_para(
    "The evaluation values shown in the model comparison table "
    "should be interpreted in the context of the constructed "
    "historical CLV target. Very high R² values do not establish "
    "future revenue forecasting accuracy when target components "
    "are also included as input features."
)

# 15. Conclusion
add_heading("15. Conclusion")
add_para(
    "RETAILPULSE demonstrates a complete workflow for retail "
    "transaction cleaning, customer-level feature engineering, "
    "RFM analysis, regression model comparison, visualization "
    "and web application development. The project provides "
    "individual and batch estimation functionality. The current "
    "target construction limitation is documented to support "
    "accurate interpretation of model results."
)

# 16. Future Scope
add_heading("16. Future Scope")
for item in [
    "Use a time-based split to predict spending in a future period.",
    "Prevent target leakage by using only information available before the prediction date.",
    "Evaluate predictions against actual future customer spending.",
    "Add model monitoring and periodic retraining.",
    "Improve batch processing and downloadable analytics.",
    "Add user authentication and database integration."
]:
    add_para(item)

# 17. References
add_heading("17. References")
add_para("UCI Machine Learning Repository - Online Retail Dataset.")
add_para("Scikit-learn documentation - https://scikit-learn.org/")
add_para("XGBoost documentation - https://xgboost.readthedocs.io/")
add_para("Flask documentation - https://flask.palletsprojects.com/")
add_para("Streamlit documentation - https://docs.streamlit.io/")

# 18. Dataset Link - Last Section
add_heading("18. Dataset Link")
add_para(
    "UCI Online Retail Dataset:\n"
    "https://archive.ics.uci.edu/dataset/352/online+retail"
)

# Save report
output = "RETAILPULSE_Project_Report.docx"
doc.save(output)

print("Project report created successfully:", output)
