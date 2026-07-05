"""Placeholder transformer for future Elliptic++-style datasets.

Place raw files under backend/data/raw/ellipticplusplus/ and adapt this script
to produce addresses.csv, transactions.csv, edges.csv, and clusters.csv under
backend/data/processed/.
"""

from pathlib import Path


def main() -> None:
    backend_dir = Path(__file__).resolve().parents[1]
    raw_dir = backend_dir / "data" / "raw" / "ellipticplusplus"
    processed_dir = backend_dir / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)
    print(f"Raw Elliptic++-style input directory: {raw_dir}")
    print("Transformer scaffold ready. Implement source-specific mappings before running in production.")


if __name__ == "__main__":
    main()
