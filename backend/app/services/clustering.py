import networkx as nx
from typing import Optional

from app.services.data_loader import load_addresses, load_clusters
from app.services.graph_builder import get_graph


def _address_records() -> dict[str, dict]:
    return {row["address_id"]: row for row in load_addresses().to_dict("records")}


def calculate_cluster_risk(cluster_addresses: list[str]) -> float:
    records = _address_records()
    if not cluster_addresses:
        return 0.0
    illicit_count = sum(1 for address in cluster_addresses if records.get(address, {}).get("label") == "illicit")
    return round(illicit_count / len(cluster_addresses) * 100, 2)


def _simple_address_risk(address_id: str, cluster_risk: float) -> float:
    records = _address_records()
    row = records.get(address_id, {})
    label = row.get("label", "unknown")
    if label == "illicit":
        return 100.0
    label_base = 10.0 if label == "licit" else 35.0
    tx_score = min(float(row.get("tx_count", 0) or 0) / 50 * 100, 100)
    return round(min(100.0, label_base + tx_score * 0.25 + cluster_risk * 0.45), 2)


def _cluster_from_csv(address_id: str) -> Optional[tuple[str, str, float, list[str]]]:
    clusters = load_clusters()
    if address_id not in set(clusters["address_id"]):
        return None

    target = clusters.loc[clusters["address_id"] == address_id].iloc[0]
    cluster_id = target["cluster_id"]
    cluster_rows = clusters[clusters["cluster_id"] == cluster_id]
    confidence = round(float(cluster_rows["confidence"].mean()), 2)
    return (
        str(cluster_id),
        str(target.get("cluster_method", "demo_cluster")),
        confidence,
        list(cluster_rows["address_id"]),
    )


def _heuristic_cluster(address_id: str) -> tuple[str, str, float, list[str]]:
    graph = get_graph()
    ego = nx.ego_graph(graph.to_undirected(), address_id, radius=1)
    center_neighbors = set(ego.nodes()) - {address_id}
    selected = {address_id}

    for candidate in graph.nodes:
        if candidate == address_id:
            continue
        candidate_neighbors = set(graph.predecessors(candidate)) | set(graph.successors(candidate))
        shared = len(center_neighbors & candidate_neighbors)
        mutual = graph.has_edge(address_id, candidate) and graph.has_edge(candidate, address_id)
        if mutual or shared >= 2:
            selected.add(candidate)

    if len(selected) < 3:
        selected.update(list(center_neighbors)[:5])

    return ("heuristic_cluster", "heuristic_mutual_shared_counterparties", 0.58, sorted(selected))


def find_address_cluster(address_id: str) -> dict:
    graph = get_graph()
    if address_id not in graph:
        raise KeyError(address_id)

    cluster_info = _cluster_from_csv(address_id) or _heuristic_cluster(address_id)
    cluster_id, method, confidence, addresses = cluster_info
    records = _address_records()
    cluster_risk = calculate_cluster_risk(addresses)

    address_rows = [
        {
            "address_id": current,
            "label": records.get(current, {}).get("label", "unknown"),
            "risk_score": _simple_address_risk(current, cluster_risk),
            "tx_count": int(records.get(current, {}).get("tx_count", 0) or 0),
        }
        for current in addresses
    ]

    illicit_count = sum(1 for item in address_rows if item["label"] == "illicit")
    unknown_count = sum(1 for item in address_rows if item["label"] == "unknown")
    licit_count = sum(1 for item in address_rows if item["label"] == "licit")

    return {
        "cluster_id": cluster_id,
        "method": method,
        "confidence": confidence,
        "addresses": address_rows,
        "summary": {
            "size": len(address_rows),
            "illicit_count": illicit_count,
            "unknown_count": unknown_count,
            "licit_count": licit_count,
            "cluster_risk_score": cluster_risk,
        },
    }
