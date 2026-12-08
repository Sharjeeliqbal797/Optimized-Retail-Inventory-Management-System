# Optimized Retail Inventory Management System

**SCM-focused portfolio project** covering retail demand planning, inventory control, replenishment, procurement and supplier performance.

## Repository Contents

```text
optimized-retail-inventory-management-system/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── scm_inventory_workbook.xlsx
│   └── csv/
├── src/
│   ├── common.py
│   ├── validate_data.py
│   └── analyze_inventory.py
├── sql/
│   └── scm_analysis_queries.sql
├── outputs/
└── docs/
    ├── methodology.md
    └── data_dictionary.md
```

## SCM Modules

1. Demand forecasting and forecast evaluation.
2. Inventory position and risk assessment.
3. Replenishment planning using safety stock and reorder point.
4. Procurement recommendations and purchase-order tracking.
5. Supplier performance scorecard.
6. Scenario analysis.

## Dataset Overview

The project uses a synthetic/sample retail dataset containing:
- 120 SKUs
- 43,800 daily sales records
- 12 suppliers
- 700 purchase orders

This is sample data, not actual company data.

## Technologies Used

- Microsoft Excel
- Python (Pandas, OpenPyXL)
- SQL

## Setup and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run data validation:

```bash
python src/validate_data.py
```

Run SCM analysis:

```bash
python src/analyze_inventory.py
```

The scripts read the Excel workbook and generate CSV summaries in the outputs folder.

## Core Business Logic

- Inventory Position = On-hand − Reserved + Incoming
- Inventory Value = On-hand Units × Unit Cost
- Lead-time Demand = Average Daily Demand × Lead Time
- Reorder Point = Lead-time Demand + Safety Stock

## Methodology Note

Forecast results and forecast evaluation are precomputed in the supplied workbook. The Python scripts validate data relationships and generate inventory and SCM KPI summaries. They do not independently train or recreate the forecasting model.

All results are based on synthetic/sample data and should be treated as portfolio demonstration outputs.

## Project Objective

To demonstrate how supply-chain analytics can support demand planning, inventory optimisation, replenishment decisions, procurement and supplier performance monitoring.
