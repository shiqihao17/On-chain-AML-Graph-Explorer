import math
from typing import Optional

import networkx as nx

from app.services.clustering import calculate_cluster_risk, find_address_cluster
from app.services.data_loader import load_addresses
from app.services.graph_builder import get_graph


def _address_table() -> dict[str, dict]:
    return {row["address_id"]: row for row in load_addresses().to_dict("records")}


def _distance_score(distance: Optional[int]) -> float:
    if distance == 0:
        return 100.0
    if distance == 1:
        return 85.0
    if distance == 2:
        return 65.0
    if distance == 3:
        return 40.0
    return 10.0


def _nearest_illicit_distance(graph: nx.DiGraph, address_id: str) -> Optional[int]:
    illicit_nodes = [node for node, data in graph.nodes(data=True) if data.get("label") == "illicit"]
    if not illicit_nodes:
        return None
    undirected = graph.to_undirected()
    distances: list[int] = []
    for node in illicit_nodes:
        try:
            distances.append(nx.shortest_path_length(undirected, source=address_id, target=node))
        except nx.NetworkXNoPath:
            continue
    return min(distances) if distances else None


def _pagerank_scores(graph: nx.DiGraph) -> dict[str, float]:
    if graph.number_of_nodes() == 0:
        return {}

    nodes = list(graph.nodes())
    node_count = len(nodes)
    damping = 0.85
    scores = {node: 1.0 / node_count for node in nodes}
    outgoing_weight = {
        node: sum(float(data.get("amount", 0) or 0) for _, _, data in graph.out_edges(node, data=True))
        for node in nodes
    }

    for _ in range(80):
        dangling_score = sum(scores[node] for node in nodes if outgoing_weight[node] == 0)
        next_scores = {
            node: (1 - damping) / node_count + damping * dangling_score / node_count
            for node in nodes
        }
        for source, target, data in graph.edges(data=True):
            weight = float(data.get("amount", 0) or 0)
            if outgoing_weight[source] > 0:
                next_scores[target] += damping * scores[source] * (weight / outgoing_weight[source])
        delta = sum(abs(next_scores[node] - scores[node]) for node in nodes)
        scores = next_scores
        if delta < 1e-8:
            break

    return scores


def calculate_graph_features(address_id: str) -> dict:
    graph = get_graph()
    if address_id not in graph:
        raise KeyError(address_id)

    records = _address_table()
    row = records.get(address_id, {})
    neighbors = set(graph.predecessors(address_id)) | set(graph.successors(address_id))
    illicit_neighbors = [
        neighbor for neighbor in neighbors if graph.nodes[neighbor].get("label") == "illicit"
    ]
    illicit_neighbor_ratio = len(illicit_neighbors) / len(neighbors) if neighbors else 0.0

    total_outflow = float(row.get("total_outflow", 0) or 0)
    outgoing_amounts = [float(data.get("amount", 0) or 0) for _, _, data in graph.out_edges(address_id, data=True)]
    largest_outflow = max(outgoing_amounts) if outgoing_amounts else 0.0
    fund_concentration_score = (largest_outflow / total_outflow * 100) if total_outflow else 0.0

    pagerank = _pagerank_scores(graph)
    max_pr = max(pagerank.values()) if pagerank else 0.0
    normalized_pagerank_score = (pagerank.get(address_id, 0.0) / max_pr * 100) if max_pr else 0.0

    distance = _nearest_illicit_distance(graph, address_id)
    cluster = find_address_cluster(address_id)
    cluster_addresses = [item["address_id"] for item in cluster["addresses"]]
    cluster_risk = calculate_cluster_risk(cluster_addresses)
    tx_count = int(row.get("tx_count", 0) or 0)

    return {
        "in_degree": graph.in_degree(address_id),
        "out_degree": graph.out_degree(address_id),
        "pagerank": round(pagerank.get(address_id, 0.0), 6),
        "pagerank_score": round(normalized_pagerank_score, 2),
        "shortest_distance_to_illicit": distance,
        "illicit_distance_score": _distance_score(distance),
        "illicit_neighbor_ratio": round(illicit_neighbor_ratio, 4),
        "illicit_neighbor_ratio_score": round(illicit_neighbor_ratio * 100, 2),
        "tx_frequency_score": round(min(tx_count / 50 * 100, 100), 2),
        "fund_concentration_score": round(min(fund_concentration_score, 100), 2),
        "cluster_risk_score": round(cluster_risk, 2),
    }


def get_risk_level(score: float) -> str:
    if score < 25:
        return "Low"
    if score < 50:
        return "Medium"
    if score < 75:
        return "High"
    return "Critical"


def generate_risk_explanation(address_id: str, features: dict, score: float) -> list[str]:
    distance = features.get("shortest_distance_to_illicit")
    ratio = float(features.get("illicit_neighbor_ratio") or 0)
    concentration = float(features.get("fund_concentration_score") or 0)
    cluster_risk = float(features.get("cluster_risk_score") or 0)
    tx_frequency = float(features.get("tx_frequency_score") or 0)

    explanation: list[str] = []
    if distance is None:
        explanation.append("No graph path to a labeled illicit address was found in the current dataset.")
    elif distance == 0:
        explanation.append(f"{address_id} is labeled illicit in the current demo dataset.")
    else:
        explanation.append(f"The address is {distance} hop{'s' if distance != 1 else ''} away from a known illicit address.")

    if ratio > 0:
        explanation.append(f"{round(ratio * 100)}% of its graph neighbors are labeled illicit.")
    if concentration >= 50:
        explanation.append("Funds are concentrated toward a small number of counterparties.")
    if cluster_risk >= 50:
        explanation.append("The related address cluster contains a meaningful share of illicit-labeled addresses.")
    if tx_frequency >= 70:
        explanation.append("Transaction frequency is elevated relative to the demo dataset threshold.")
    if score < 25 and not explanation:
        explanation.append("The address has limited risky graph signals in the current dataset.")

    return explanation


def calculate_risk_score(address_id: str) -> dict:
    features = calculate_graph_features(address_id)
    score = (
        0.30 * float(features["illicit_distance_score"])
        + 0.20 * float(features["illicit_neighbor_ratio_score"])
        + 0.15 * float(features["tx_frequency_score"])
        + 0.15 * float(features["fund_concentration_score"])
        + 0.10 * float(features["pagerank_score"])
        + 0.10 * float(features["cluster_risk_score"])
    )
    score = round(min(100.0, max(0.0, score)), 2)
    if math.isclose(score, round(score), abs_tol=0.005):
        score = float(round(score))
    return {
        "address_id": address_id,
        "risk_score": score,
        "risk_level": get_risk_level(score),
        "features": features,
        "explanation": generate_risk_explanation(address_id, features, score),
    }
