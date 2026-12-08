from pathlib import Path

# Project root: parent folder of src/
ROOT_DIR = Path(__file__).resolve().parents[1]

# Main Excel dataset
WORKBOOK_PATH = ROOT_DIR / "data" / "scm_inventory_workbook.xlsx"

# Folder for generated CSV reports
OUTPUT_DIR = ROOT_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def get_workbook_path() -> Path:
    """Return the path to the SCM Excel workbook."""
    if not WORKBOOK_PATH.exists():
        raise FileNotFoundError(
            f"Workbook not found: {WORKBOOK_PATH}. "
            "Make sure it is saved inside the data/ folder."
        )
    return WORKBOOK_PATH
