from common import read_sheet

def main():
    products = read_sheet("Products")
    sales = read_sheet("Daily Sales")
    inventory = read_sheet("Inventory")
    suppliers = read_sheet("Supplier Scorecard")
    pos = read_sheet("Purchase Orders")

    checks = {
        "unique SKU master": products["sku_id"].is_unique,
        "sales SKU values map to product master": sales["sku_id"].isin(products["sku_id"]).all(),
        "inventory SKU values map to product master": inventory["sku_id"].isin(products["sku_id"]).all(),
        "PO SKU values map to product master": pos["sku_id"].isin(products["sku_id"]).all(),
        "PO suppliers map to supplier scorecard": pos["supplier_id"].isin(suppliers["supplier_id"]).all(),
        "non-negative sales units": (sales["units_sold"] >= 0).all(),
        "non-negative on-hand inventory": (inventory["on_hand_units"] >= 0).all(),
    }
    print("DATA VALIDATION")
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} | {name}")
    if not all(checks.values()):
        raise SystemExit("One or more data checks failed.")
    print(f"\nProducts: {len(products):,} | Sales rows: {len(sales):,} | Purchase orders: {len(pos):,}")

if __name__ == "__main__":
    main()
