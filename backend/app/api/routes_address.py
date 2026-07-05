from fastapi import APIRouter, HTTPException

from app.models.schemas import AddressSummary, ClusterResponse, RiskResponse
from app.services.clustering import find_address_cluster
from app.services.data_loader import load_addresses
from app.services.graph_builder import get_graph
from app.services.risk_engine import calculate_risk_score


router = APIRouter()


def _api_error(status_code: int, error: str, detail: str) -> HTTPException:
    return HTTPException(status_code=status_code, detail={"error": error, "detail": detail})


def _ensure_address(address_id: str) -> dict:
    graph = get_graph()
    if address_id not in graph:
        raise _api_error(404, "Address not found", f"{address_id} does not exist in the current dataset.")
    addresses = {row["address_id"]: row for row in load_addresses().to_dict("records")}
    return addresses[address_id]


@router.get("/address/{address_id}", response_model=AddressSummary)
def get_address(address_id: str) -> dict:
    row = _ensure_address(address_id)
    risk = calculate_risk_score(address_id)
    return {
        "address_id": address_id,
        "label": row.get("label", "unknown"),
        "risk_score": risk["risk_score"],
        "risk_level": risk["risk_level"],
        "total_inflow": float(row.get("total_inflow", 0) or 0),
        "total_outflow": float(row.get("total_outflow", 0) or 0),
        "tx_count": int(row.get("tx_count", 0) or 0),
        "first_seen": str(row.get("first_seen", "")),
        "last_seen": str(row.get("last_seen", "")),
    }


@router.get("/address/{address_id}/risk", response_model=RiskResponse)
def get_address_risk(address_id: str) -> dict:
    _ensure_address(address_id)
    return calculate_risk_score(address_id)


@router.get("/address/{address_id}/cluster", response_model=ClusterResponse)
def get_address_cluster(address_id: str) -> dict:
    _ensure_address(address_id)
    try:
        return find_address_cluster(address_id)
    except KeyError as exc:
        raise _api_error(404, "No cluster found", f"No cluster could be found for {address_id}.") from exc
