from pathlib import Path

import pandas as pd

from app.core.config import settings


REQUIRED_FILES = {
    "addresses": "addresses.csv",
    "transactions": "transactions.csv",
    "edges": "edges.csv",
    "clusters": "clusters.csv",
}


def _dataset_dir() -> Path:
    processed = settings.data_dir / "processed"
    demo = settings.data_dir / "demo"
    processed_files = [processed / filename for filename in REQUIRED_FILES.values()]
    demo_files = [demo / filename for filename in REQUIRED_FILES.values()]

    if all(path.exists() for path in processed_files):
        return processed
    if all(path.exists() for path in demo_files):
        return demo

    missing = [str(path) for path in demo_files if not path.exists()]
    raise FileNotFoundError(
        "Demo data is missing. Run `cd backend && python scripts/generate_demo_data.py`. "
        f"Missing files: {', '.join(missing)}"
    )


def _load_csv(name: str) -> pd.DataFrame:
    path = _dataset_dir() / REQUIRED_FILES[name]
    return pd.read_csv(path)


def load_addresses() -> pd.DataFrame:
    return _load_csv("addresses")


def load_transactions() -> pd.DataFrame:
    return _load_csv("transactions")


def load_edges() -> pd.DataFrame:
    return _load_csv("edges")


def load_clusters() -> pd.DataFrame:
    return _load_csv("clusters")
