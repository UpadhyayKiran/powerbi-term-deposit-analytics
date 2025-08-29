
# Power BI Term Deposit Analytics

![Dashboard Overview](images/dashboard.png)

This repository contains my **Power BI mini-project** analyzing a Portuguese bank’s direct marketing campaign to identify key factors influencing term deposit subscriptions.  
It demonstrates skills in **data cleaning, visualization, Python scripting, and insight generation**.

---

## Project Overview
The dataset contains **45,211 records** and **16 attributes** related to demographics, previous campaign interactions, and subscription status (`y`).  
The analysis focuses on:
- Cleaning missing values (notably in `age`)
- Detecting outliers with a Python-based boxplot
- Imputing missing ages by job category using group mean
- Visualizing key metrics with interactive Power BI dashboards

---

## Key Visuals
- **Pie Chart:** Distribution of subscriptions (`y`) by `job`
- **Bar Chart:** Record counts by `education` level
- **Box Plot (Python Visual):** Detecting outliers in `age`
- **Line Chart:** Campaign trends by `month` and `contact` type

---

## Skills Demonstrated
- **Data Cleaning:** Handled missing and inconsistent values using Python
- **Visualization:** Built interactive dashboards with Power BI
- **Python Scripting:** Integrated Python visuals for custom analytics
- **Insights Generation:** Derived actionable insights for decision-making

---

## Usage
1. Clone this repository  
   ```bash
   git clone https://github.com/<your-username>/powerbi-term-deposit-analytics.git
   cd powerbi-term-deposit-analytics
    ```

2. Open `powerbi_term_deposit_analytics.pbix` in **Power BI Desktop**.
3. View or update the visuals as needed.
4. Refer to `docs/DVT_Mini_Project-Approach.pdf` for project requirements.

---

## Exported Report

* A PDF version of the dashboard is available in:
  `reports/Kiran_Upadhyay.pdf`

---

## Insights Highlight

* **Jobs:** Admin and blue-collar workers dominate the dataset but have lower subscription rates.
* **Age Outliers:** Several records above age 70 were detected and reviewed.
* **Seasonality:** Higher subscription rates observed during certain months, indicating campaign timing impact.


