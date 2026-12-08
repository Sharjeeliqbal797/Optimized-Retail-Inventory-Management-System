import pandas as pd
from common import read_sheet, OUTPUTS

def main():
    products = read_sheet("Products")
    inventory = read_sheet("Inventory")
    risk = read_sheet("Inventory Risk")
    procurement = read_sheet("Procurement")
    suppliers = read_sheet("Supplier Scorecard")
    forecast_eval = read_sheet("Forecast Evaluation")
    pos = read_sheet("Purchase Orders")

    # Recalculate inventory position from base stock fields.
    inventory["inventory_position"] = (
        inventory["on_hand_units"] - inventory["reserved_units"] + inventory["incoming_units"]
    )
    inventory["inventory_value_on_hand"] = inventory["on_hand_units"] * inventory["unit_cost"]
    inventory_summary = inventory.merge(
        products[["sku_id", "product_name", "category", "primary_supplier_id"]],
        on="sku_id", how="left"
    )
    inventory_summary.to_csv(OUTPUTS / "inventory_position_by_sku.csv", index=False)

    # Export the workbook's precomputed inventory-risk and procurement analysis.
    risk.to_csv(OUTPUTS / "inventory_risk_by_sku.csv", index=False)
    procurement.to_csv(OUTPUTS / "procurement_recommendations.csv", index=False)
    forecast_eval.to_csv(OUTPUTS / "forecast_evaluation.csv", index=False)
    suppliers.to_csv(OUTPUTS / "supplier_scorecard.csv", index=False)

    # Purchase-order delivery KPI, using only rows with both expected and actual dates.
    pos["expected_delivery_date"] = pd.to_datetime(pos["expected_delivery_date"], errors="coerce")
    pos["actual_delivery_date"] = pd.to_datetime(pos["actual_delivery_date"], errors="coerce")
    delivered = pos.dropna(subset=["expected_delivery_date", "actual_delivery_date"]).copy()
    delivered["on_time"] = delivered["actual_delivery_date"] <= delivered["expected_delivery_date"]
    po_summary = pd.DataFrame([{
        "total_purchase_orders": len(pos),
        "orders_with_actual_delivery_date": len(delivered),
        "on_time_delivery_rate_from_po_dates": delivered["on_time"].mean() if len(delivered) else None,
        "total_ordered_units": pos["ordered_units"].sum()
    }])
    po_summary.to_csv(OUTPUTS / "purchase_order_kpis.csv", index=False)

    # One-page KPI summary for quick portfolio review.
    summary = pd.DataFrame([
        ("SKU count", products["sku_id"].nunique()),
        ("Daily sales records", len(read_sheet("Daily Sales"))),
        ("Supplier count", suppliers["supplier_id"].nunique()),
        ("Inventory units on hand", inventory["on_hand_units"].sum()),
        ("Inventory value on hand", inventory_summary["inventory_value_on_hand"].sum()),
        ("Purchase orders", len(pos)),
        ("Mean forecast MAPE (%)", forecast_eval["mape_pct"].mean()),
        ("Mean forecast accuracy (%)", forecast_eval["forecast_accuracy_pct"].mean()),
    ], columns=["metric", "value"])
    summary.to_csv(OUTPUTS / "scm_kpi_summary.csv", index=False)
    print(f"Analysis complete. CSV outputs saved in: {OUTPUTS}")

if __name__ == "__main__":
    main()
