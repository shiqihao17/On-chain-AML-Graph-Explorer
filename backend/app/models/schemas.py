from pydantic import BaseModel, Field
from typing import Optional, Union


class AddressSummary(BaseModel):
    address_id: str
    label: str
    risk_score: float
    risk_level: str
    total_inflow: float
    total_outflow: float
    tx_count: int
    first_seen: str
    last_seen: str


class RiskResponse(BaseModel):
    address_id: str
    risk_score: float
    risk_level: str
    features: dict[str, Union[float, int, None]]
    explanation: list[str]


class GraphNode(BaseModel):
    id: str
    label: str
    risk_score: float
    cluster_id: Optional[str] = None


class GraphEdge(BaseModel):
    source: str
    target: str
    tx_id: str
    amount: float
    timestamp: str


class GraphResponse(BaseModel):
    center: str
    hop: int
    nodes: list[GraphNode]
    edges: list[GraphEdge]


class SankeyNode(BaseModel):
    name: str


class SankeyLink(BaseModel):
    source: str
    target: str
    value: float = Field(ge=0)


class SankeyResponse(BaseModel):
    nodes: list[SankeyNode]
    links: list[SankeyLink]


class ClusterAddress(BaseModel):
    address_id: str
    label: str
    risk_score: float
    tx_count: int


class ClusterSummary(BaseModel):
    size: int
    illicit_count: int
    unknown_count: int
    licit_count: int
    cluster_risk_score: float


class ClusterResponse(BaseModel):
    cluster_id: str
    method: str
    confidence: float
    addresses: list[ClusterAddress]
    summary: ClusterSummary


class ReportResponse(BaseModel):
    address_id: str
    markdown: str
