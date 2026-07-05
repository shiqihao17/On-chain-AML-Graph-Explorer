from __future__ import annotations

import csv
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path


SEED = 4242
ADDRESS_COUNT = 90
EDGE_COUNT = 190
BASE_DATE = date(2024, 1, 1)


def _write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    random.seed(SEED)
    backend_dir = Path(__file__).resolve().parents[1]
    demo_dir = backend_dir / "data" / "demo"

    addresses = [f"addr_{index:03d}" for index in range(1, ADDRESS_COUNT + 1)]
    illicit = set(addresses[:5])
    licit = set(addresses[20:40])

    cluster_specs = {
        "cluster_01": addresses[0:8],
        "cluster_02": addresses[8:16],
        "cluster_03": addresses[16:24],
        "cluster_04": addresses[24:36],
        "cluster_05": addresses[36:50],
        "cluster_06": addresses[50:64],
        "cluster_07": addresses[64:78],
        "cluster_08": addresses[78:90],
    }
    high_risk_clusters = {"cluster_01", "cluster_02", "cluster_03"}

    edges: list[dict] = []
    transactions: list[dict] = []
    tx_index = 1

    def add_edge(source: str, target: str, amount: float, day_offset: int, label: str) -> None:
        nonlocal tx_index
        tx_id = f"tx_{tx_index:04d}"
        timestamp = (BASE_DATE + timedelta(days=day_offset)).isoformat()
        rounded_amount = round(amount, 6)
        transactions.append(
            {
                "tx_id": tx_id,
                "timestamp": timestamp,
                "amount": rounded_amount,
                "label": label,
            }
        )
        edges.append(
            {
                "source_address": source,
                "target_address": target,
                "tx_id": tx_id,
                "amount": rounded_amount,
                "timestamp": timestamp,
            }
        )
        tx_index += 1

    planned_paths = [
        ("addr_006", "addr_041", "addr_002"),
        ("addr_007", "addr_042", "addr_043", "addr_003"),
        ("addr_012", "addr_044", "addr_004"),
        ("addr_018", "addr_045", "addr_046", "addr_001"),
        ("addr_034", "addr_047", "addr_005"),
        ("addr_055", "addr_048", "addr_049", "addr_002"),
    ]
    for path in planned_paths:
        for source, target in zip(path, path[1:]):
            add_edge(source, target, random.uniform(3.5, 18.0), random.randint(0, 45), "suspicious_path")

    for cluster_id, members in cluster_specs.items():
        for source, target in zip(members, members[1:] + members[:1]):
            amount = random.uniform(0.5, 9.5) if cluster_id not in high_risk_clusters else random.uniform(5, 25)
            add_edge(source, target, amount, random.randint(0, 75), "cluster_transfer")
        if cluster_id in high_risk_clusters:
            for _ in range(5):
                source, target = random.sample(members, 2)
                add_edge(source, target, random.uniform(8, 30), random.randint(0, 75), "high_risk_cluster")

    while len(edges) < EDGE_COUNT:
        source, target = random.sample(addresses, 2)
        source_index = int(source.split("_")[1])
        target_index = int(target.split("_")[1])
        if source in licit and target in illicit:
            continue
        label = "routine"
        amount = random.uniform(0.05, 6.0)
        if source_index <= 24 or target_index <= 24:
            label = "elevated"
            amount = random.uniform(1.5, 14.0)
        add_edge(source, target, amount, random.randint(0, 95), label)

    inflow = defaultdict(float)
    outflow = defaultdict(float)
    tx_count = defaultdict(int)
    first_seen: dict[str, str] = {}
    last_seen: dict[str, str] = {}
    for edge in edges:
        source = edge["source_address"]
        target = edge["target_address"]
        amount = float(edge["amount"])
        timestamp = edge["timestamp"]
        outflow[source] += amount
        inflow[target] += amount
        tx_count[source] += 1
        tx_count[target] += 1
        for address in (source, target):
            first_seen[address] = min(first_seen.get(address, timestamp), timestamp)
            last_seen[address] = max(last_seen.get(address, timestamp), timestamp)

    address_rows = []
    for address in addresses:
        label = "unknown"
        if address in illicit:
            label = "illicit"
        elif address in licit:
            label = "licit"
        entity_id = f"entity_{((int(address.split('_')[1]) - 1) // 4) + 1:03d}"
        address_rows.append(
            {
                "address_id": address,
                "label": label,
                "entity_id": entity_id,
                "first_seen": first_seen.get(address, BASE_DATE.isoformat()),
                "last_seen": last_seen.get(address, (BASE_DATE + timedelta(days=95)).isoformat()),
                "total_inflow": round(inflow[address], 6),
                "total_outflow": round(outflow[address], 6),
                "tx_count": tx_count[address],
            }
        )

    cluster_rows = []
    for cluster_id, members in cluster_specs.items():
        method = "demo_high_risk_cluster" if cluster_id in high_risk_clusters else "demo_behavioral_cluster"
        confidence = 0.86 if cluster_id in high_risk_clusters else 0.72
        for member in members:
            cluster_rows.append(
                {
                    "cluster_id": cluster_id,
                    "address_id": member,
                    "cluster_method": method,
                    "confidence": confidence,
                }
            )

    _write_csv(
        demo_dir / "addresses.csv",
        address_rows,
        ["address_id", "label", "entity_id", "first_seen", "last_seen", "total_inflow", "total_outflow", "tx_count"],
    )
    _write_csv(demo_dir / "transactions.csv", transactions, ["tx_id", "timestamp", "amount", "label"])
    _write_csv(
        demo_dir / "edges.csv",
        edges,
        ["source_address", "target_address", "tx_id", "amount", "timestamp"],
    )
    _write_csv(
        demo_dir / "clusters.csv",
        cluster_rows,
        ["cluster_id", "address_id", "cluster_method", "confidence"],
    )
    print(f"Generated {len(address_rows)} addresses, {len(transactions)} transactions, and {len(edges)} edges in {demo_dir}")


if __name__ == "__main__":
    main()
