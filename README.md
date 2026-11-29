# 🛒 Automated Retail Operations & Multi-Branch Supply Chain Intelligence
> **End-to-End Automated ETL Pipeline, Schema Drift Normalization, and Executive Power BI Scorecard Across 4 Regional Retail Hubs**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![ETL Pipeline](https://img.shields.io/badge/Pipeline-Automated_Ingestion-5B5BD6?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

---

## 📌 Executive Summary

In national multi-branch retail enterprises, operational data routinely originates from disparate Point-of-Sale (POS) systems across regional branches. When branch managers export weekly transaction logs with inconsistent column headers (**Schema Drift**)—such as mixing Indonesian and English terms or varied date timestamps—business intelligence teams waste dozens of hours every week manually wrangling CSVs, delaying inventory replenishment and strategic pricing decisions.

This project delivers an enterprise-grade **Automated Data Engineering & Operations Analytics Pipeline** ingesting **13,022 transactions** across 4 core regional hubs (**Jakarta, Surabaya, Bandung, and Medan**) over a 4-week operating cycle (October 2024). 

By implementing an automated Python ETL processor with canonical schema normalization, financial COGS/Gross Profit enrichment, and an executive-grade interactive **Power BI Scorecard**, this solution reduces report latency from days to seconds with **1-Click Live Auto-Refresh**.

---

## 📊 Executive Power BI Dashboard

![Nusantara Retail Operations Scorecard](assets/dashboard_overview.png)

### 🎨 Design System & UI/UX Principles
* **Executive Scorecard Aesthetic**: Modeled after modern enterprise SaaS design systems with soft cool canvas (`#F4F5FA`), crisp 1px floating white cards (`#E2E8F0`), and 10px rounded corners.
* **Semantic Color Discipline**: Monochromatic Indigo (`#5B5BD6`) as the core visual anchor, paired with Amber Orange (`#F59E0B`) strictly reserved for pre-attentive alerts:
  * 🟧 **18:00 Evening Peak Hour** in Store Footfall (staffing reallocation trigger).
  * 🟧 **Staples & Cooking** in Category Performance (lowest gross margin warning: 22.8%).
  * ⚠️ **Oct 20 Surge** in Daily Trajectory (payday promotional anomaly).
* **Honest Statistical Scaling**: All continuous axes enforce a true zero baseline (`Min = 0`) to avoid misleading visual distortion, complemented by dashed benchmark target lines (`29.3%`).
* **Micro-Interaction Command Center**: Slicer button array featuring active-state transitions (`#0F172A` fill), single-click "Select all / All weeks", and custom rounded branch dropdown filter.

---

## 💡 Key Business Insights

### 1. Regional Revenue Concentration (Jakarta Leads at 31.5%)
* **Jakarta Central Megastore** leads national sales volume, contributing **Rp 231.2M (31.5% Revenue Share)** across 13,022 transactions.
* **Surabaya Regional Depot** follows closely at **27.2%**, with **Bandung** (**22.8%**) and **Medan** (**18.5%**) fulfilling mid-tier volume.
* **Operational Action**: Supply chain allocation and central distribution center (DC) safety stock should follow a 3:3:2:2 regional tiering ratio to optimize buffer inventory.

<p align="center">
  <img src="assets/01_revenue_by_branch.png" alt="Revenue by Branch Analysis" width="85%">
</p>

### 2. Operational Rush Hours & Cashier Shift Optimization
* Hourly customer density analysis pinpoints two distinct daily peaks:
  * **Midday Surge (12:00 – 13:00 WIB)**: 1,060+ transactions (lunchtime convenience shopping).
  * **Evening Rush (17:00 – 19:00 WIB)**: Over **3,937 transactions** concentrated in a 3-hour window, with absolute peak volume at **18:00 WIB (1,496 transactions)**.
* **Operational Action**: Store managers must stagger part-time cashier shifts to overlap specifically from 16:30 to 19:30 WIB to eliminate checkout bottleneck queues.

<p align="center">
  <img src="assets/03_hourly_traffic.png" alt="Hourly Store Footfall Traffic Analysis" width="85%">
</p>

### 3. The Category Margin Paradox (Traffic Drivers vs Profit Engines)
* Category profitability reveals sharp strategic divergence:
  * **Dairy & Frozen** (Rp 179.3M, 28.5% margin) and **Fresh & Produce** (Rp 167.4M, 32.6% margin) generate the largest gross profit volume.
  * **Staples & Cooking** delivers the lowest gross margin (**22.8%**), operating as an essential price-sensitive "traffic generator".
* **Operational Action**: Protect retail basket margins by strategically co-locating high-margin impulse items (Snacks & Beverages at 34% margin) adjacent to essential staples aisles.

<p align="center">
  <img src="assets/02_margin_by_category.png" alt="Category Margin Contribution Analysis" width="85%">
</p>

### 4. Price Elasticity vs Margin Matrix
* The Product Portfolio Scatter Matrix uncovers an inverse correlation between retail price points and gross margin percentages.
* Everyday low-ticket SKUs (e.g., Mineral Water, Snacks at <Rp 15,000) command margins exceeding **40%**, while bulk items (>Rp 80,000, such as 5kg Premium Rice) operate on slim 16%–20% markups.

---

## 🔄 Automated Schema Drift Resolution

Each regional branch exports weekly CSV transaction logs with inconsistent column headers, variable timestamps, and localized naming conventions. The Python ETL pipeline (`scripts/run_etl.py`) implements a canonical mapping dictionary to ingest heterogeneous batches seamlessly:

| Canonical Target | Jakarta POS (`week_0X_jakarta.csv`) | Surabaya POS (`week_0X_surabaya.csv`) | Bandung POS (`week_0X_bandung.csv`) | Medan POS (`week_0X_medan.csv`) |
| :--- | :--- | :--- | :--- | :--- |
| **`transaction_id`** | `tx_number` | `id_transaksi` | `transaction_id` | `tx_id` |
| **`timestamp`** | `date_time` | `tgl_transaksi` | `timestamp` | `date` |
| **`branch`** | `branch_location` | `nama_cabang` | `branch_name` | `store_location` |
| **`product_id`** | `item_id` | `kode_sku` | `product_sku` | `sku` |
| **`quantity`** | `units_sold` | `jumlah_terjual` | `qty_sold` | `quantity` |
| **`unit_price`** | `selling_price` | `harga_satuan_rp` | `unit_price_idr` | `price_per_unit` |
| **`payment_method`**| `payment_type` | `metode_bayar` | `payment_method` | `payment` |

---

## 📐 Power BI DAX Formulas Reference

The dashboard calculations are powered by robust, production-grade DAX measures designed to handle dynamic aggregations, dynamic formatting, and conditional color assignment:

| Measure Name | DAX Expression | Business Objective |
| :--- | :--- | :--- |
| **Gross Revenue** | `FORMAT(DIVIDE(SUM('retail_sales_consolidated'[total_revenue]), 1000000), "Rp #,##0.0") & "M"` | Formats national sales volume in Millions IDR for KPI cards |
| **Total Gross Profit** | `FORMAT(DIVIDE(SUM('retail_sales_consolidated'[gross_profit]), 1000000), "Rp #,##0.0") & "M"` | Aggregates cumulative gross profit margin volume |
| **Product Margin %** | `DIVIDE(SUM('retail_sales_consolidated'[gross_profit]), SUM('retail_sales_consolidated'[total_revenue]), 0)` | Numeric percentage measure (formatted as `0.0%`) for Scatter & Bar Y-axes |
| **Revenue Share %** | `DIVIDE(SUM('retail_sales_consolidated'[total_revenue]), CALCULATE(SUM('retail_sales_consolidated'[total_revenue]), ALL('retail_sales_consolidated'[branch])), 0)` | Evaluates regional market share per hub against national total |
| **Branch Revenue** | `DIVIDE(SUM('retail_sales_consolidated'[total_revenue]), 1000000)` | Numeric measure with custom format `"Rp " #,##0.0 "M"` enabling table Data Bars |
| **Branch Profit** | `DIVIDE(SUM('retail_sales_consolidated'[gross_profit]), 1000000)` | Numeric measure with custom format `"Rp " #,##0.0 "M"` for table profitability |
| **Hourly Bar Color** | `IF(COUNT('retail_sales_consolidated'[transaction_id]) >= 1400, "#F59E0B", "#5B5BD6")` | Conditionally illuminates 18:00 peak rush hour in Amber Orange |
| **Category Bar Color** | `IF(SELECTEDVALUE('retail_sales_consolidated'[category]) = "Staples & Cooking", "#F59E0B", "#5B5BD6")` | Highlights lowest margin category (22.8%) as an executive alert |

---

## 🏗️ Project Architecture & Data Pipeline

```mermaid
flowchart TD
    subgraph Data Sources ["Regional POS Batch Files (Weekly)"]
        J["Jakarta Hub<br/>(tx_number, date_time)"]
        S["Surabaya Hub<br/>(id_transaksi, tgl_transaksi)"]
        B["Bandung Hub<br/>(transaction_id, timestamp)"]
        M["Medan Hub<br/>(tx_id, date)"]
    end

    subgraph ETL Engine ["Automated Python ETL Pipeline (scripts/run_etl.py)"]
        CANON["1. Canonical Schema Normalizer<br/>(Resolves Schema Drift)"]
        ENRICH["2. COGS & Profit Enrichment<br/>(Merges product_master.csv)"]
        HEALTH["3. Inventory Health Classifier<br/>(Stock Coverage Ratio Scoring)"]
    end

    subgraph Processed Layer ["Clean Structured Datasets"]
        P1["data/processed/<br/>retail_sales_consolidated.csv<br/>(13,022 Rows)"]
        P2["data/processed/<br/>inventory_health_consolidated.csv<br/>(SKU Stock Health)"]
    end

    subgraph BI Layer ["Executive Decision Layer"]
        PBI["Power BI Desktop<br/>retail_supply_chain_pipeline.pbix"]
        DASH["Executive Operations Scorecard<br/>(1-Click Auto-Refresh Enabled)"]
    end

    J & S & B & M --> CANON
    CANON --> ENRICH
    ENRICH --> HEALTH
    HEALTH --> P1 & P2
    P1 & P2 -->|1-Click Refresh| PBI
    PBI --> DASH
```

---

## 🎯 Strategic Business Recommendations

| Strategic Pillar | Recommended Action | Business Impact |
| :--- | :--- | :--- |
| **Labor & Staffing** | Stagger cashier shift scheduling to deploy 100% register coverage between **16:30 – 19:30 WIB**. | Reduces peak checkout wait times by estimated 35%, cutting cart abandonment. |
| **Cross-Merchandising** | Bundle essential **Staples & Cooking** items (22.8% margin) with high-margin sauces, beverages, or spices (35%+ margin). | Lifts average basket margin from 29.2% toward 31.0% without losing traffic. |
| **Inventory Buffers** | Maintain a minimum 21-day stock buffer in **Jakarta** and **Surabaya** regional distribution hubs. | Mitigates stockout risk during end-of-month payday surges (Oct 20 spike). |
| **Digital Adoption** | Continue expanding QRIS and e-wallet cashier integration (capturing 38%+ of transactions). | Accelerates transaction processing time per basket to under 45 seconds. |

---

## 📂 Repository Structure

```text
retail-supply-chain-pipeline/
├── assets/
│   ├── dashboard_overview.png           # Executive dashboard high-resolution screenshot
│   ├── retail_supply_chain_pipeline.pbix # Production Power BI workbook
│   ├── 01_revenue_by_branch.png         # Exploratory data analysis visualization
│   ├── 02_margin_by_category.png        # Category margin contribution analysis
│   └── 03_hourly_traffic.png            # Hourly footfall traffic curve
├── data/
│   ├── raw_batches/                     # 16 weekly CSV batches (Weeks 1–4 across 4 branches)
│   ├── incoming_week4_batch/            # Week 4 batches for live auto-refresh simulation
│   ├── processed/
│   │   ├── retail_sales_consolidated.csv # Clean, normalized sales master (13,022 rows)
│   │   └── inventory_health_consolidated.csv # SKU-level inventory health metrics
│   └── product_master.csv               # 27 retail SKUs with COGS, retail price, target stock
├── notebooks/
│   └── 01_automated_etl_pipeline.ipynb  # Interactive Jupyter ETL & EDA walkthrough
├── scripts/
│   ├── generate_branch_batches.py       # Batch data generator simulating branch schema drift
│   └── run_etl.py                       # Automated batch ingestion and feature pipeline
├── .gitignore                           # Git ignore rules for data hygiene
└── README.md                            # Comprehensive enterprise project documentation
```

---

## 🚀 How to Run the Pipeline

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Adnin03/retail-supply-chain-pipeline.git
   cd retail-supply-chain-pipeline
   ```

2. **Set up Python environment & dependencies:**
   ```bash
   pip install pandas numpy matplotlib
   ```

3. **Execute automated ETL ingestion:**
   ```bash
   python scripts/run_etl.py
   ```

4. **Launch Power BI Dashboard:**
   * Open `assets/retail_supply_chain_pipeline.pbix` in Power BI Desktop.
   * Click **Home $\rightarrow$ Refresh** to watch the scorecard ingest all batch updates automatically!

---

**Author:** [Adnin Danil Azkia](https://adnin03.github.io) · Data Analyst & BI Developer  
**Portfolio:** [adnin03.github.io](https://adnin03.github.io) · **LinkedIn:** [Adnin Danil Azkia](https://linkedin.com/in/adnin-danil-azkia)
