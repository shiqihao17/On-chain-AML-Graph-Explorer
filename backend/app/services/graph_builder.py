from functools import lru_cache

import networkx as nx

from app.services.data_loader import load_addresses, load_clusters, load_edges


@lru_cache(maxsize=1)
def build_graph() -> nx.DiGraph:
    addresses = load_addresses()
    edges = load_edges()
    clusters = load_clusters()
    cluster_map = dict(zip(clusters["address_id"], clusters["cluster_id"]))

    graph = nx.DiGraph()
    for row in addresses.to_dict("records"):
        address_id = row["address_id"]
        graph.add_node(
            address_id,
            label=row.get("label", "unknown"),
            cluster_id=cluster_map.get(address_id),
            tx_count=int(row.get("tx_count", 0)),
            total_inflow=float(row.get("total_inflow", 0) or 0),
            total_outflow=float(row.get("total_outflow", 0) or 0),
        )

    for row in edges.to_dict("records"):
        amount = float(row.get("amount", 0) or 0)
        source = row["source_address"]
        target = row["target_address"]
        if graph.has_edge(source, target):
            graph[source][target]["amount"] += amount
            graph[source][target]["tx_id"] = f"{graph[source][target]['tx_id']},{row.get('tx_id', '')}"
        else:
            graph.add_edge(
                source,
                target,
                tx_id=str(row.get("tx_id", "")),
                amount=amount,
                timestamp=str(row.get("timestamp", "")),
            )

    return graph


def get_graph() -> nx.DiGraph:
    graph = build_graph()
    if graph.number_of_nodes() == 0:
        raise ValueError("Empty graph")
    return graph


def get_k_hop_subgraph(address_id: str, hop: int) -> nx.DiGraph:
    if hop not in {1, 2, 3}:
        raise ValueError("Invalid hop. Use 1, 2, or 3.")

    graph = get_graph()
    if address_id not in graph:
        raise KeyError(address_id)

    visited = {address_id}
    frontier = {address_id}
    for _ in range(hop):
        next_frontier: set[str] = set()
        for node in frontier:
            next_frontier.update(graph.predecessors(node))
            next_frontier.update(graph.successors(node))
        next_frontier -= visited
        visited.update(next_frontier)
        frontier = next_frontier

    return graph.subgraph(visited).copy()
