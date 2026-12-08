# Methodology

## 1. Demand planning
The workbook provides SKU-level weekly forecast outputs and a forecast evaluation table. The evaluation metrics include MAE, RMSE, MAPE, forecast bias and forecast accuracy. These are treated as precomputed source outputs; the Python package exports them for analysis rather than claiming to recreate the forecasting process.

## 2. Inventory control
Inventory position is recalculated as:

`on_hand_units - reserved_units + incoming_units`

Inventory value on hand is calculated as:

`on_hand_units × unit_cost`

The workbook's Inventory Risk and Procurement sheets contain additional precomputed risk and replenishment fields.

## 3. Replenishment logic
The workbook's Formula Checks document the following rules:
- Lead-time demand = average daily demand × lead-time days
- Reorder point = lead-time demand + safety stock
- Inventory position = on-hand − reserved + incoming
- Target inventory = four-week forecast + safety stock

## 4. Procurement and supplier performance
Purchase orders are used to summarize order volume and delivery timeliness. Supplier Scorecard includes average lead time, on-time delivery rate, fulfilment rate, quality acceptance rate and freight cost.

## 5. Scenario analysis
The workbook includes precomputed scenarios with safety stock, reorder point, risk score and recommended order quantity. Treat scenario outputs as planning examples based on the workbook's assumptions.

## Limitations
The dataset is synthetic/sample data. Results are not evidence of real retailer performance. Validate assumptions and business rules before operational use.
