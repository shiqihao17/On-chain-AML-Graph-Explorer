import type {
  AddressSummary,
  ClusterResponse,
  FlowResponse,
  GraphResponse,
  ReportResponse,
  RiskResponse
} from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

async function request<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, { cache: "no-store" });
  const payload = await response.json().catch(() => null);
  if (!response.ok) {
    const message = payload?.detail || payload?.error || "API request failed";
    throw new Error(message);
  }
  return payload as T;
}

export function getAddress(addressId: string) {
  return request<AddressSummary>(`/api/address/${encodeURIComponent(addressId)}`);
}

export function getRisk(addressId: string) {
  return request<RiskResponse>(`/api/address/${encodeURIComponent(addressId)}/risk`);
}

export function getGraph(addressId: string, hop: number) {
  return request<GraphResponse>(`/api/address/${encodeURIComponent(addressId)}/graph?hop=${hop}`);
}

export function getFlow(addressId: string, hop: number) {
  return request<FlowResponse>(`/api/address/${encodeURIComponent(addressId)}/flow?hop=${hop}`);
}

export function getCluster(addressId: string) {
  return request<ClusterResponse>(`/api/address/${encodeURIComponent(addressId)}/cluster`);
}

export function getReport(addressId: string) {
  return request<ReportResponse>(`/api/address/${encodeURIComponent(addressId)}/report`);
}
