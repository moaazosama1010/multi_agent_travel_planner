"""Load the local travel dataset and optional PDF guide."""
from pathlib import Path
import pandas as pd
from pypdf import PdfReader

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT_DIR / "data" / "travel_places.csv"
SAMPLE_GUIDE_FILE = ROOT_DIR / "data" / "travel_guide.txt"


def load_places(csv_path: str | Path = DATA_FILE) -> pd.DataFrame:
    """Read the places dataset and validate its required columns."""
    frame = pd.read_csv(csv_path)
    required = {"city", "place", "category", "description", "estimated_cost"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")
    frame["city"] = frame["city"].astype(str).str.strip()
    frame["estimated_cost"] = pd.to_numeric(frame["estimated_cost"], errors="coerce").fillna(0)
    return frame


def read_pdf(path: str | Path) -> str:
    """Extract text from a PDF file."""
    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()


def load_sample_guide() -> str:
    return SAMPLE_GUIDE_FILE.read_text(encoding="utf-8")
