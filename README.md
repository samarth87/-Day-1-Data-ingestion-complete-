<div align="center">

# 📊 Mutual Fund Analytics

### End-to-End Mutual Fund Data Analytics & Performance Analysis Platform

**A data-driven analytics project for exploring, cleaning, analyzing and evaluating mutual fund performance using Python, SQL, statistical analysis and visualization.**

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Database-336791?style=for-the-badge\&logo=postgresql\&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge\&logo=pandas\&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge\&logo=jupyter\&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge\&logo=github\&logoColor=white)

<br>

**📈 Data Engineering • Exploratory Data Analysis • Performance Analytics • Financial Insights**

</div>

---

## 🧭 Overview

**Mutual Fund Analytics** is an end-to-end data analytics project focused on transforming mutual fund data into meaningful financial insights.

The project covers the complete analytics workflow:

**Raw Data → Data Cleaning → Data Validation → Database → EDA → Performance Analysis → Visualizations → Insights**

The objective is to make mutual fund data easier to understand and analyze by examining important factors such as fund performance, NAV trends, returns, risk-related indicators and fund characteristics.

This project was developed as part of the **Bluestock Mutual Fund Analytics Capstone**.

---

## 🎯 Project Objectives

The main objectives of this project are to:

* 📥 Collect and organize mutual fund datasets
* 🧹 Clean and standardize raw financial data
* 🔍 Perform exploratory data analysis
* 📊 Analyze mutual fund performance
* 📈 Study NAV and historical trends
* 🗄️ Store structured data in a relational database
* 🧪 Validate data quality and consistency
* 📉 Generate analytical charts and reports
* 💡 Extract meaningful insights from financial data
* 📝 Document the complete analytics workflow

---

## 🔎 What Does This Project Analyze?

The project focuses on several important dimensions of mutual fund analytics.

### 📌 Fund Master Data

Analysis of fundamental information related to mutual fund schemes, including:

* Fund / scheme information
* Categories and classifications
* Fund characteristics
* Scheme-level attributes

### 📌 NAV Analysis

Historical NAV data is processed and analyzed to understand:

* NAV movement
* Historical trends
* Data consistency
* Fund-level performance patterns

### 📌 Performance Analytics

The project examines mutual fund performance using historical data and analytical calculations.

This helps answer questions such as:

* Which funds have performed strongly?
* How does performance vary across funds?
* What are the historical return patterns?
* Which funds show consistent performance?

### 📌 Exploratory Data Analysis

EDA is used to identify:

* Distribution patterns
* Missing values
* Outliers
* Data inconsistencies
* Fund-level trends
* Relationships between important variables

---

# 🏗️ Project Architecture

```text
                    ┌─────────────────────┐
                    │     Raw Data        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Data Ingestion    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Data Cleaning &     │
                    │ Standardization     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Data Validation &   │
                    │ Quality Checks      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   SQLite Database   │
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    ▼                     ▼
          ┌─────────────────┐   ┌──────────────────┐
          │ Exploratory     │   │ Performance      │
          │ Data Analysis   │   │ Analytics        │
          └────────┬────────┘   └────────┬─────────┘
                   │                     │
                   └──────────┬──────────┘
                              ▼
                    ┌─────────────────────┐
                    │ Charts & Reports    │
                    └─────────────────────┘
```

---

# 🛠️ Technology Stack

| Technology                | Purpose                              |
| ------------------------- | ------------------------------------ |
| 🐍 **Python**             | Data processing and analytics        |
| 🐼 **Pandas**             | Data cleaning and manipulation       |
| 📓 **Jupyter Notebook**   | Exploratory and analytical work      |
| 🗄️ **SQL / SQLite**      | Structured data storage and querying |
| 📊 **Data Visualization** | Charts and analytical insights       |
| 📁 **CSV / Data Files**   | Source and processed datasets        |
| 🔧 **Python Scripts**     | Automation of data pipeline          |
| 📝 **Markdown**           | Documentation                        |

---

# 📂 Repository Structure

```text
Mutual-fund-Analytics/
│
├── 📁 charts/
│   └── Generated visualizations
│
├── 📁 data/
│   └── Raw and processed datasets
│
├── 📁 notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Performance_Analytics.ipynb
│   └── fund_master_analysis.ipynb
│
├── 📁 outputs/
│   └── Analytical outputs
│
├── 📁 reports/
│   ├── data_quality_notes.txt
│   └── data_quality_summary.txt
│
├── 📁 sql/
│   └── SQL scripts and database queries
│
├── 📄 clean_nav.py
├── 📄 clean_performance.py
├── 📄 clean_transactions.py
├── 📄 create_database.py
├── 📄 data_dictionary.md
├── 📄 data_ingestion.py
├── 📄 live_nav_fetch.py
├── 📄 load_data.py
├── 📄 run_pipeline.py
├── 📄 verify_data.py
├── 📄 check_tables.py
│
├── 🗄️ bluestock_mf.db
├── 📋 requirements.txt
├── 📊 Mutual Funds Analytics.pptx
├── 📄 Bluestock Mutual Fund Analytics Platform.docx
└── 📖 README.md
```

The repository currently contains dedicated notebooks for **EDA, performance analytics and fund-master analysis**, along with scripts for ingestion, cleaning, database creation/loading and verification.

---

# 🔄 Data Pipeline

The project follows a structured ETL-style workflow.

### 1️⃣ Data Ingestion

Raw mutual fund datasets are brought into the analytics workflow using the ingestion scripts.

```text
Raw Dataset
     ↓
Data Ingestion
     ↓
Staging / Processing
```

### 2️⃣ Data Cleaning

The project includes dedicated cleaning scripts for different datasets.

```text
Raw Data
   ↓
Missing Value Handling
   ↓
Data Standardization
   ↓
Duplicate / Invalid Record Checks
   ↓
Clean Dataset
```

### 3️⃣ Data Validation

Data-quality checks are performed before analytical processing.

The repository contains dedicated verification scripts and data-quality reports to identify potential issues in the datasets.

### 4️⃣ Database Creation

Cleaned data is organized into a structured database for easier querying and analysis.

```text
Clean Data
     ↓
Database Tables
     ↓
SQL Queries
     ↓
Analytics
```

### 5️⃣ Analysis

The cleaned and structured data is analyzed using Python and Jupyter notebooks.

### 6️⃣ Visualization & Reporting

Analytical results are converted into charts, outputs and reports to make the findings easier to interpret.

---

# 📊 Analytical Modules

## 🔬 Exploratory Data Analysis

The EDA module focuses on understanding the underlying data.

Key areas include:

* Dataset structure
* Data distributions
* Missing values
* Data quality
* Fund categories
* NAV-related patterns
* Historical trends
* Outlier identification

📓 Notebook:

`notebooks/EDA_Analysis.ipynb`

---

## 📈 Performance Analytics

The performance module evaluates mutual fund performance using historical data.

It helps analyze:

* Historical returns
* NAV performance
* Fund-level comparisons
* Performance trends
* Relative performance patterns

📓 Notebook:

`notebooks/Performance_Analytics.ipynb`

---

## 🏦 Fund Master Analysis

The fund-master analysis focuses on understanding the structure and characteristics of the mutual fund universe.

📓 Notebook:

`notebooks/fund_master_analysis.ipynb`

---

# 🗃️ Database

The project includes a dedicated SQLite database:

```text
bluestock_mf.db
```

The database provides a structured foundation for:

* Storing cleaned mutual fund information
* Running SQL queries
* Supporting analytical workflows
* Maintaining organized datasets

SQL-related resources are available under:

```text
/sql
```

---

# 🧹 Data Quality

Data quality is an important component of this project.

The repository contains:

```text
reports/
├── data_quality_notes.txt
└── data_quality_summary.txt
```

These reports document observations and checks related to the underlying datasets.

The project also contains validation utilities such as:

```text
verify_data.py
check_tables.py
```

---

# 📊 Project Outputs

The project generates analytical outputs and visualizations that can be used to understand mutual fund trends and performance.

Generated resources are organized into:

```text
charts/
outputs/
reports/
```

This separation keeps raw data, analytical processing and final outputs organized.

---

# 💡 Key Questions This Project Helps Answer

The analytics workflow is designed to help investigate questions such as:

> 📌 How do different mutual funds perform over time?

> 📌 What patterns can be identified from historical NAV data?

> 📌 How does performance differ across fund categories?

> 📌 Are there data-quality issues that could affect analysis?

> 📌 Which funds or categories show stronger historical performance?

> 📌 What trends become visible after cleaning and visualizing the data?

---

# 🚀 How to Run the Project

## 1. Clone the Repository

```bash
git clone https://github.com/samarth87/Mutual-fund-Analytics.git
```

```bash
cd Mutual-fund-Analytics
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Run the Data Pipeline

```bash
python run_pipeline.py
```

Individual processing scripts can also be executed when required:

```bash
python data_ingestion.py
python clean_nav.py
python clean_performance.py
python clean_transactions.py
python create_database.py
python load_data.py
python verify_data.py
```

---

# 📓 Explore the Notebooks

The easiest way to explore the analytical work is through the Jupyter notebooks.

### 🔬 Exploratory Data Analysis

```text
notebooks/EDA_Analysis.ipynb
```

### 📈 Performance Analytics

```text
notebooks/Performance_Analytics.ipynb
```

### 🏦 Fund Master Analysis

```text
notebooks/fund_master_analysis.ipynb
```

---

# 📚 Documentation

Additional project documentation is included in the repository:

* `data_dictionary.md`
* `reports/data_quality_notes.txt`
* `reports/data_quality_summary.txt`
* `Bluestock Mutual Fund Analytics Platform.docx`
* `Mutual Funds Analytics.pptx`

---

# 🎓 Skills Demonstrated

This project demonstrates practical experience in:

### Data Analytics

* Data cleaning
* Data transformation
* Exploratory data analysis
* Statistical analysis
* Data visualization
* Financial data analysis

### Data Engineering

* ETL workflow
* Data ingestion
* Data validation
* Database creation
* Data loading
* Pipeline execution

### Database & SQL

* Relational data organization
* SQL querying
* SQLite database management
* Data verification

### Python

* Pandas
* Data processing
* Automation scripts
* Analytical notebooks

### Financial Analytics

* Mutual fund analysis
* NAV analysis
* Performance evaluation
* Historical trend analysis

---

# 🌟 Why This Project Matters

Mutual fund datasets can contain large amounts of historical and categorical information that are difficult to interpret directly.

This project demonstrates how raw financial data can be transformed into a structured analytical solution:

```text
Raw Financial Data
        ↓
Clean & Reliable Data
        ↓
Structured Database
        ↓
Exploratory Analysis
        ↓
Performance Analytics
        ↓
Visual Insights
        ↓
Better Understanding of Funds
```

The project therefore combines **data engineering + analytics + financial domain knowledge** into one end-to-end solution.

---

# 🔮 Future Enhancements

Potential improvements include:

* [ ] Interactive Streamlit dashboard
* [ ] Live NAV monitoring
* [ ] Advanced mutual fund screener
* [ ] Risk-adjusted performance metrics
* [ ] SIP return calculator
* [ ] XIRR analysis
* [ ] Portfolio-level analytics
* [ ] Fund comparison dashboard
* [ ] Automated data refresh
* [ ] API-based data ingestion
* [ ] Interactive charts
* [ ] Cloud deployment

---

# ⚠️ Disclaimer

This project is created for **educational, analytical and portfolio purposes**.

The analysis should **not be considered financial or investment advice**. Historical performance does not guarantee future returns.

---

# 👨‍💻 Author

<div align="center">

### **Samarth Sehdev**

Computer Science Engineering Student | Data Analytics | AI/ML Enthusiast

<br>

[![GitHub](https://img.shields.io/badge/GitHub-samarth87-181717?style=for-the-badge\&logo=github)](https://github.com/samarth87)

</div>

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a star!

**Built with Python • SQL • Data Analytics • Financial Analysis**

</div>














