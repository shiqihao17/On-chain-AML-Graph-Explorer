export type RiskLevel = "Low" | "Medium" | "High" | "Critical";

export interface AddressSummary {
  address_id: string;
  label: "illicit" | "licit" | "unknown";
  risk_score: number;
  risk_level: RiskLevel;
  total_inflow: number;
  total_outflow: number;
  tx_count: number;
  first_seen: string;
  last_seen: string;
}

export interface RiskResponse {
  address_id: string;
  risk_score: number;
  risk_level: RiskLevel;
  features: Record<string, number | null>;
  explanation: string[];
}

export interface GraphNode {
  id: string;
  label: "illicit" | "licit" | "unknown";
  risk_score: number;
  cluster_id?: string | null;
}

export interface GraphEdge {
  source: string;
  target: string;
  tx_id: string;
  amount: number;
  timestamp: string;
}

export interface GraphResponse {
  center: string;
  hop: number;
  nodes: GraphNode[];
  edges: GraphEdge[];
}

export interface FlowResponse {
  nodes: { name: string }[];
  links: { source: string; target: string; value: number }[];
}

export interface ClusterAddress {
  address_id: string;
  label: string;
  risk_score: number;
  tx_count: number;
}

export interface ClusterResponse {
  cluster_id: string;
  method: string;
  confidence: number;
  addresses: ClusterAddress[];
  summary: {
    size: number;
    illicit_count: number;
    unknown_count: number;
    licit_count: number;
    cluster_risk_score: number;
  };
}

export interface ReportResponse {
  address_id: string;
  markdown: string;
}
