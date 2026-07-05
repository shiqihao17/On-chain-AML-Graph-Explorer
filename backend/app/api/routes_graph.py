from collections import defaultdict

from fastapi import APIRouter, HTTPException, Query

from app.models.schemas import GraphResponse, SankeyResponse
from app.services.graph_builder import get_graph, get_k_hop_subgraph
from app.services.risk_engine import calculate_risk_score


router = APIRouter()


def _api_error(status_code: int, error: str, detail: str) -> HTTPException:
    return HTTPException(status_code=status_code, detail={"error": error, "detail": detail})


def _subgraph_or_error(address_id: str, hop: int):
    try:
        return get_k_hop_subgraph(address_id, hop)
    except KeyError as exc:
        raise _api_error(404, "Address not found", f"{address_id} does not exist in the current dataset.") from exc
    except ValueError as exc:
        detail = str(exc)
        error = "Empty graph" if detail == "Empty graph" else "Invalid hop"
        raise _api_error(400, error, detail) from exc


@router.get("/address/{address_id}/graph", response_model=GraphResponse)
def get_address_graph(address_id: str, hop: int = Query(default=2)) -> dict:
    subgraph = _subgraph_or_error(address_id, hop)
    nodes = []
    for node, data in subgraph.nodes(data=True):
        risk = calculate_risk_score(node)
        nodes.append(
            {
                "id": node,
                "label": data.get("label", "unknown"),
                "risk_score": risk["risk_score"],
                "cluster_id": data.get("cluster_id"),
            }
        )

    edges = [
        {
            "source": source,
            "target": target,
            "tx_id": str(data.get("tx_id", "")),
            "amount": float(data.get("amount", 0) or 0),
            "timestamp": str(data.get("timestamp", "")),
        }
        for source, target, data in subgraph.edges(data=True)
    ]

    return {"center": address_id, "hop": hop, "nodes": nodes, "edges": edges}


@router.get("/address/{address_id}/flow", response_model=SankeyResponse)
def get_address_flow(address_id: str, hop: int = Query(default=2)) -> dict:
    subgraph = _subgraph_or_error(address_id, hop)
    graph = get_graph()
    if address_id not in graph:
        raise _api_error(404, "Address not found", f"{address_id} does not exist in the current dataset.")

    links_by_pair: dict[tuple[str, str], float] = defaultdict(float)
    for source, target, data in subgraph.edges(data=True):
        amount = float(data.get("amount", 0) or 0)
        if amount <= 0:
            continue
        links_by_pair[(source, target)] += amount

    nodes = [{"name": node} for node in sorted(subgraph.nodes())]
    links = [
        {"source": source, "target": target, "value": round(value, 6)}
        for (source, target), value in sorted(links_by_pair.items())
    ]
    return {"nodes": nodes, "links": links}
