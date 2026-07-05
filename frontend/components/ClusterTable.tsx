import type { ClusterResponse } from "@/lib/types";

export default function ClusterTable({ cluster }: { cluster: ClusterResponse }) {
  return (
    <section className="dashboard-card overflow-hidden">
      <div className="border-b border-line p-5">
        <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Cluster View</p>
        <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
          <div>
            <p className="text-xs text-slate-500">Cluster ID</p>
            <p className="font-semibold text-ink">{cluster.cluster_id}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Size</p>
            <p className="font-semibold text-ink">{cluster.summary.size}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Illicit</p>
            <p className="font-semibold text-riskRed">{cluster.summary.illicit_count}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Unknown</p>
            <p className="font-semibold text-slate-700">{cluster.summary.unknown_count}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Cluster Risk</p>
            <p className="font-semibold text-ink">{cluster.summary.cluster_risk_score.toFixed(1)}%</p>
          </div>
        </div>
        <p className="mt-4 rounded-md border border-amber-200 bg-amber-50 p-3 text-sm text-amber-800">
          Address clustering is heuristic-based and should be interpreted as probabilistic evidence, not absolute ownership attribution.
        </p>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full min-w-[620px] text-left text-sm">
          <thead className="bg-mist text-xs uppercase tracking-wide text-slate-500">
            <tr>
              <th className="px-5 py-3">Address</th>
              <th className="px-5 py-3">Label</th>
              <th className="px-5 py-3">Risk</th>
              <th className="px-5 py-3">Tx Count</th>
            </tr>
          </thead>
          <tbody>
            {cluster.addresses.map((address) => (
              <tr key={address.address_id} className="border-t border-line">
                <td className="px-5 py-3 font-medium text-ink">{address.address_id}</td>
                <td className="px-5 py-3 text-slate-700">{address.label}</td>
                <td className="px-5 py-3 text-slate-700">{address.risk_score.toFixed(1)}</td>
                <td className="px-5 py-3 text-slate-700">{address.tx_count}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
