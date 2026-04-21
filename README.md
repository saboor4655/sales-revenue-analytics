# Sales & Revenue Analytics

---

## Project Overview

An end-to-end data analytics project analysing **568,552 e-commerce transactions** from the UCI Online Retail II dataset. The project covers the full analyst workflow with raw data ingestion, cleaning, SQL analysis, Excel modelling, and interactive Power BI dashboard, uncovering revenue trends, top products, customer behaviour, and actionable business recommendations.

---

## Dataset

| Attribute | Detail |
|---|---|
| **Source** | UCI Online Retail II (via Kaggle) |
| **Raw Rows** | 755,380 |
| **Clean Rows** | 568,552 |
| **Columns** | 13 (original 8 + 5 engineered) |
| **Period** | December 2009 – June 2011 |
| **Domain** | UK-based e-commerce retailer |

---

## Tools & Technologies

| Phase | Tool | Purpose |
|---|---|---|
| Phase 1 | Python (pandas) | Data cleaning & feature engineering |
| Phase 2 | SQL (SQLite) | Business question analysis |
| Phase 3 | Excel (openpyxl) | Revenue model & KPI summary |
| Phase 4 | Power BI | Interactive dashboard |

---

## Project Structure

```
sales-revenue-analytics/
│
├── 01_python/
│   └── retail_cleaning.py          # Data cleaning & feature engineering
│
├── 02_sql/
│   ├── retail_sql.py               # 10 SQL business queries
│   └── retail_sql_results.xlsx     # Query results  10 sheets
│
├── 03_excel/
│   └── retail_revenue_model.xlsx   # 4-sheet revenue model with live formulas
│
├── 04_powerbi/
│   └── retail_dashboard.pbix       # 3-page interactive dashboard
│
├── 05_presentation/
│   └── retail_presentation.pptx    # 14-slide project summary
│__
```

> **Note:** `retail_clean.csv` (568K rows) is not included in the repo. Run `01_python/retail_cleaning.py` with the raw dataset from Kaggle to regenerate it.

---

## Phase 1 — Data Cleaning (Python)

**Problems found in raw data:**
- 172,983 missing Customer IDs (~23% of rows)
- Cancellation invoices prefixed with "C"
- Negative quantities (returns/errors) min: -74,215
- Negative and zero unit prices
- `InvoiceDate` stored as object string
- `Customer ID` stored as float

**Cleaning steps applied:**
- Dropped rows missing Customer ID, Description, StockCode, Quantity, Price, Country
- Removed all cancellation invoices (prefix "C")
- Removed rows where Quantity ≤ 0 or Price ≤ 0
- Converted `InvoiceDate` to datetime
- Converted `Customer ID` to string

**Engineered features:**
- `Revenue` = Quantity × Price
- `Year`, `Month`, `Quarter` extracted from InvoiceDate
- `Month_Name` for readable labels

---

## Phase 2 — SQL Analysis (10 Business Questions)

| # | Question | Key Finding |
|---|---|---|
| Q1 | Revenue by year | 2010: £8.72M peak year |
| Q2 | Monthly revenue trend | Nov 2010 single best month at £1.17M |
| Q3 | Top 10 countries by revenue | UK: £10.46M (83% of total) |
| Q4 | Top 10 products by revenue | REGENCY CAKESTAND 3 TIER: £226K |
| Q5 | Top 10 products by quantity | WORLD WAR 2 GLIDERS: 84,614 units |
| Q6 | Top 10 customers by revenue | Customer 18102: £455K |
| Q7 | Revenue by quarter | Q4 2010 peak at £3.09M |
| Q8 | Unique customers per country | UK: 4,572, Germany: 84 |
| Q9 | Avg order value per country | Netherlands: £2,231, UK: £430 |
| Q10 | YoY monthly comparison | 2011 H1 mixed vs 2010 H1 |

> Note: `M` (Manual) and `POST` (Postage) stockcodes excluded from product analysis as they are non-product entries.

---

## Phase 3 - Excel Revenue Model

4-sheet workbook with live Excel formulas:

| Sheet | Contents |
|---|---|
| Summary | 8 KPIs — Total Revenue, Orders, Customers, AOV, top country/product/customer |
| Monthly P&L | 19 months with MoM Growth % and Avg Revenue per Order |
| Product Analysis | Top 10 products with Revenue Share % (vs total company revenue) |
| Country Analysis | Top 10 countries with Revenue Share % and Avg Order Value |

---

## Phase 4 — Power BI Dashboard

3-page interactive dashboard with cross-filtering and DAX measures:

**Page 1 — Revenue Overview**
- KPI cards: Total Revenue, Total Orders, Unique Customers, Avg Order Value
- Monthly revenue trend line chart (Jan–Dec, colour-coded by year)
- Revenue by country bar chart (Top 10)
- Revenue by quarter clustered column chart
- Year slicer

**Page 2 — Product & Customer Analysis**
- Top 10 products by revenue (Manual & Postage excluded)
- Revenue band distribution donut chart (Low / Mid / High)
- Top 10 customers by revenue
- Revenue by country filled map
- Country dropdown slicer

**Page 3 — Trends & Insights**
- YoY monthly revenue comparison line chart
- Quarterly revenue by year column chart
- Revenue band distribution by month stacked chart
- Revenue share by country treemap
- Key insights text box
- Year slicer

**DAX Measures created:**
```
Total Revenue = SUM(retail[revenue])
Total Orders = DISTINCTCOUNT(retail[invoice])
Total Customers = DISTINCTCOUNT(retail[customer_id])
Avg Order Value = DIVIDE([Total Revenue], [Total Orders])
Avg Revenue Per Customer = DIVIDE([Total Revenue], [Total Customers])
```

---

## Key Findings

1. **£12.56M total revenue** across 26,624 orders and 5,365 unique customers
2. **2010 was peak year** at £8.72M, Q4 alone generated £3.09M
3. **UK dominates at 83%** of all revenue, A highly concentrated market
4. **REGENCY CAKESTAND 3 TIER** is the #1 product at £226K revenue
5. **Customer 18102** spent £455K, likely a major wholesale account
6. **52% of orders are low-value** (< £50) but high-value orders (> £200) drive disproportionate revenue
7. **Netherlands has the highest avg order value** at £2,231 vs UK's £430, suggesting wholesale buying behaviour

---

## Recommendations

| # | Recommendation | Rationale |
|---|---|---|
| 1 | **Double Down on Q4** | Q4 consistently drives 35%+ of annual revenue — early promotions and inventory planning maximise this window |
| 2 | **Expand International Markets** | Netherlands (£2,231 AOV) and Australia (£1,686 AOV) show premium buying behaviour worth targeting |
| 3 | **VIP Customer Programme** | Top 10 customers = 18% of revenue, Dedicated account management could increase retention |
| 4 | **Upsell Low-Value Orders** | 52% of orders are under £50 — bundle deals could shift more customers into the Mid band |

---

## How to Run

**Phase 1 — Cleaning:**
```bash
python 01_python/retail_cleaning.py
```
Output: `retail_clean.csv` (saved to your local Downloads folder)

**Phase 2 — SQL:**
```bash
python 02_sql/retail_sql.py
```
Output: `02_sql/retail_sql_results.xlsx`

**Phase 3 — Excel Model:**
Open `03_excel/retail_revenue_model.xlsx` in Excel or LibreOffice.

**Phase 4 — Power BI:**
Open `04_powerbi/retail_dashboard.pbix` in Power BI Desktop.
Update the data source path to point to your local `retail_clean.csv`.

---

## Author

**Abdul Saboor**.
