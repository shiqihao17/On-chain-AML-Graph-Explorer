from app.services.clustering import find_address_cluster
from app.services.data_loader import load_addresses
from app.services.graph_builder import get_graph
from app.services.risk_engine import calculate_risk_score


DISCLAIMER = (
    "This report is generated for educational and compliance research purposes only. "
    "Risk scores and clusters are heuristic-based and should not be used as sole evidence "
    "for enforcement, attribution, or financial decisions."
)


def generate_report(address_id: str) -> str:
    graph = get_graph()
    if address_id not in graph:
        raise KeyError(address_id)

    addresses = {row["address_id"]: row for row in load_addresses().to_dict("records")}
    row = addresses[address_id]
    risk = calculate_risk_score(address_id)
    features = risk["features"]
    cluster = find_address_cluster(address_id)

    explanation = "\n".join(f"- {item}" for item in risk["explanation"])

    return f"""# On-chain AML Investigation Report

## 1. Target Address

- Address ID: `{address_id}`
- Label: `{row.get("label", "unknown")}`
- First seen: {row.get("first_seen", "n/a")}
- Last seen: {row.get("last_seen", "n/a")}

## 2. Risk Summary

- Risk score: {risk["risk_score"]}
- Risk level: {risk["risk_level"]}
- Total inflow: {float(row.get("total_inflow", 0) or 0):.4f}
- Total outflow: {float(row.get("total_outflow", 0) or 0):.4f}
- Transaction count: {int(row.get("tx_count", 0) or 0)}

## 3. Key Graph Metrics

- In degree: {features["in_degree"]}
- Out degree: {features["out_degree"]}
- PageRank: {features["pagerank"]}
- Shortest distance to illicit: {features["shortest_distance_to_illicit"]}
- Illicit neighbor ratio: {features["illicit_neighbor_ratio"]}

## 4. Fund Flow Analysis

- Fund concentration score: {features["fund_concentration_score"]}
- Transaction frequency score: {features["tx_frequency_score"]}

## 5. Related Address Cluster

- Cluster ID: {cluster["cluster_id"]}
- Method: {cluster["method"]}
- Confidence: {cluster["confidence"]}
- Cluster size: {cluster["summary"]["size"]}
- Illicit addresses in cluster: {cluster["summary"]["illicit_count"]}
- Cluster risk score: {cluster["summary"]["cluster_risk_score"]}

## 6. Risk Explanation

{explanation}

## 7. Limitations

- Results are based on generated demo data unless processed data has been provided.
- Labels, clusters, and scores are heuristic research signals.
- Graph proximity does not establish ownership, attribution, intent, or wrongdoing.

## 8. Compliance Research Disclaimer

{DISCLAIMER}
"""
