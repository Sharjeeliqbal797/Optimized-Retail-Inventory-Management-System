-- Optimized Retail Inventory Management System
-- SQLite-compatible starter queries.
-- Import the CSV files from data/csv into tables with matching names first.

-- 1. Inventory position and on-hand value by SKU
SELECT
    i.sku_id,
    p.product_name,
    p.category,
    i.on_hand_units,
    i.reserved_units,
    i.incoming_units,
    (i.on_hand_units - i.reserved_units + i.incoming_units) AS inventory_position,
    (i.on_hand_units * i.unit_cost) AS inventory_value_on_hand
FROM inventory i
LEFT JOIN products p ON p.sku_id = i.sku_id
ORDER BY inventory_value_on_hand DESC;

-- 2. Daily demand summary by SKU
SELECT
    sku_id,
    SUM(units_sold) AS total_units_sold,
    AVG(units_sold) AS avg_daily_units,
    COUNT(*) AS sales_days
FROM daily_sales
GROUP BY sku_id
ORDER BY total_units_sold DESC;

-- 3. Supplier performance overview
SELECT
    supplier_id,
    supplier_name,
    avg_lead_time_days,
    on_time_delivery_rate,
    fulfilment_rate,
    quality_acceptance_rate,
    unit_freight_cost
FROM supplier_scorecard
ORDER BY on_time_delivery_rate DESC;

-- 4. Purchase-order delivery performance from actual dates
SELECT
    supplier_id,
    COUNT(*) AS delivered_pos,
    SUM(CASE WHEN date(actual_delivery_date) <= date(expected_delivery_date)
             THEN 1 ELSE 0 END) AS on_time_pos,
    1.0 * SUM(CASE WHEN date(actual_delivery_date) <= date(expected_delivery_date)
                   THEN 1 ELSE 0 END) / COUNT(*) AS on_time_rate
FROM purchase_orders
WHERE actual_delivery_date IS NOT NULL
  AND expected_delivery_date IS NOT NULL
GROUP BY supplier_id
ORDER BY on_time_rate DESC;

-- 5. Forecast evaluation by demand profile
SELECT
    demand_profile,
    AVG(mae) AS avg_mae,
    AVG(rmse) AS avg_rmse,
    AVG(mape_pct) AS avg_mape_pct,
    AVG(forecast_bias) AS avg_bias,
    AVG(forecast_accuracy_pct) AS avg_accuracy_pct
FROM forecast_evaluation
GROUP BY demand_profile
ORDER BY avg_mape_pct;

-- 6. Procurement recommendations by category
SELECT
    category,
    COUNT(*) AS sku_count,
    SUM(recommended_order_qty) AS total_recommended_units
FROM procurement
GROUP BY category
ORDER BY total_recommended_units DESC;
