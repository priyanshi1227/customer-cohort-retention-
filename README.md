🚚 Delivery Operations Analytics & Automation System

An end-to-end data analytics project that analyzes food delivery operations using **Python, MySQL, and Power BI**. The project transforms raw delivery data into actionable business insights through data cleaning, feature engineering, SQL analytics, and interactive dashboards.

Project Overview 

This project simulates a real-world Delivery Operations Analytics system similar to those used by food delivery platforms.

The workflow includes:

* Data Cleaning using Pandas
* Feature Engineering
* Business KPI Generation
* MySQL Database & SQL Analytics
* Interactive Power BI Dashboard
* Operational Performance Analysis


 🛠️ Tech Stack

| Technology   | Purpose                             |
| ------------ | ----------------------------------- |
| Python       | Data Cleaning & Feature Engineering |
| Pandas       | Data Manipulation                   |
| NumPy        | Numerical Operations                |
| MySQL        | Data Storage & Analytics            |
| Power BI     | Dashboard & Visualization           |
| Git & GitHub | Version Control                     |

---

## 📂 Project Structure

```text
Delivery-Operations-Analytics/
│
├── data/
│   ├── raw/
│   │      train.csv
│   └── processed/
│          cleaned_delivery.csv
│          delivery_features.csv
│          final_delivery_dataset.csv
│          dashboard_kpis.csv
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   ├── 04_KPI_Analysis.ipynb
│   └── 05_Driver_Analytics.ipynb
│
├── scripts/
│   ├── clean_data.py
│   ├── feature_engineering.py
│   ├── generate_business_columns.py
│   └── create_kpis.py
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_create_table.sql
│   ├── 03_load_data.sql
│   ├── 04_basic_queries.sql
│   ├── 05_intermediate_queries.sql
│   ├── 06_advanced_queries.sql
│   ├── 07_views.sql
│   └── 08_indexes.sql
│
├── outputs/
├── powerbi/
├── images/
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## 🔄 Project Workflow

```text
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Business Column Generation
      │
      ▼
MySQL Database
      │
      ▼
SQL Analytics
      │
      ▼
Power BI Dashboard
```

---

## Features

* Data Cleaning Pipeline
* Missing Value Handling
* Feature Engineering
* Business KPI Generation
* Driver Performance Analysis
* Customer Analytics
* Restaurant Analytics
* Revenue Analysis
* Traffic & Weather Analysis
* Operational Dashboard
* 30+ Business SQL Queries
* Interactive Power BI Dashboard

---

##  Key Performance Indicators

* Total Orders
* Total Revenue
* Average Order Value
* Average Delivery Time
* On-Time Delivery %
* Average Driver Rating
* Driver Performance Score
* Customer Spending
* Restaurant Revenue
* Payment Method Analysis

---

##  Dashboard Pages

### Executive Overview

* Revenue
* Orders
* Delivery Time
* Ratings
* On-Time Delivery

### Delivery Performance

* Traffic Analysis
* Weather Analysis
* Peak Hours
* Delivery Speed

### Driver Analytics

* Driver Leaderboard
* Driver Revenue
* Driver Ratings
* Efficiency Analysis

### Customer Analytics

* Payment Analysis
* Customer Spending
* Revenue Distribution

### Restaurant Analytics

* Restaurant Performance
* Revenue by Restaurant
* Order Distribution

### Operations Dashboard

* SLA
* Festival Analysis
* Distance Analysis
* Order Status

---

##  How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Install Packages

```bash
pip install -r requirements.txt
```

### Run Python Pipeline

```bash
python scripts/clean_data.py
python scripts/feature_engineering.py
python scripts/generate_business_columns.py
python scripts/create_kpis.py
```

### MySQL

Run SQL files in the following order:

1. 01_create_database.sql
2. 02_create_table.sql
3. 03_load_data.sql
4. 04_basic_queries.sql
5. 05_intermediate_queries.sql
6. 06_advanced_queries.sql
7. 07_views.sql
8. 08_indexes.sql

### Power BI

Import:

* final_delivery_dataset.csv
* dashboard_kpis.csv

Create interactive dashboards.

---

## Dataset

Food Delivery Dataset (Kaggle)

---

##  Future Improvements

* Real-Time Dashboard
* Delivery Time Prediction
* Customer Segmentation
* Route Optimization
* Demand Forecasting
* Automated ETL Pipeline
* Cloud Deployment

---

## 👤 Author

**Priyanshi Rawat**

* GitHub: *https://github.com/priyanshi1227*
