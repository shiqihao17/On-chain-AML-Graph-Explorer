from fastapi import APIRouter, HTTPException

from app.models.schemas import ReportResponse
from app.services.graph_builder import get_graph
from app.services.report_generator import generate_report


router = APIRouter()


def _api_error(status_code: int, error: str, detail: str) -> HTTPException:
    return HTTPException(status_code=status_code, detail={"error": error, "detail": detail})


@router.get("/address/{address_id}/report", response_model=ReportResponse)
def get_address_report(address_id: str) -> dict[str, str]:
    graph = get_graph()
    if address_id not in graph:
        raise _api_error(404, "Address not found", f"{address_id} does not exist in the current dataset.")
    return {"address_id": address_id, "markdown": generate_report(address_id)}
