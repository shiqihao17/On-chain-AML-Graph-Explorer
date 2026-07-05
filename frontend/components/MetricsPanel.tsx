import type { AddressSummary, RiskResponse } from "@/lib/types";

function Metric({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="rounded-md border border-line bg-mist p-4">
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{label}</p>
      <p className="mt-2 break-words text-xl font-semibold text-ink">{value}</p>
    </div>
  );
}

export default function MetricsPanel({ address, risk }: { address: AddressSummary; risk: RiskResponse }) {
  const features = risk.features;
  return (
    <section className="dashboard-card p-5">
      <div className="mb-4">
        <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Key Metrics</p>
      </div>
      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        <Metric label="Total Inflow" value={address.total_inflow.toFixed(4)} />
        <Metric label="Total Outflow" value={address.total_outflow.toFixed(4)} />
        <Metric label="Tx Count" value={address.tx_count} />
        <Metric label="In Degree" value={features.in_degree ?? 0} />
        <Metric label="Out Degree" value={features.out_degree ?? 0} />
        <Metric label="PageRank" value={Number(features.pagerank ?? 0).toFixed(6)} />
        <Metric label="Distance To Illicit" value={features.shortest_distance_to_illicit ?? "None"} />
        <Metric label="Cluster Risk" value={`${Number(features.cluster_risk_score ?? 0).toFixed(1)}%`} />
      </div>
    </section>
  );
}
