import type { RiskResponse } from "@/lib/types";

const riskStyles: Record<string, string> = {
  Low: "text-riskGreen bg-green-50 ring-green-100",
  Medium: "text-amber-700 bg-amber-50 ring-amber-100",
  High: "text-riskOrange bg-orange-50 ring-orange-100",
  Critical: "text-riskRed bg-red-50 ring-red-100"
};

export default function RiskScoreCard({ risk }: { risk: RiskResponse }) {
  return (
    <section className="dashboard-card p-5">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Risk Score</p>
          <div className="mt-3 flex items-end gap-2">
            <span className="text-5xl font-semibold text-ink">{risk.risk_score}</span>
            <span className="pb-2 text-sm text-slate-500">/ 100</span>
          </div>
        </div>
        <span className={`rounded-md px-3 py-1 text-sm font-semibold ring-1 ${riskStyles[risk.risk_level]}`}>
          {risk.risk_level}
        </span>
      </div>
      <ul className="mt-5 space-y-2 text-sm text-slate-700">
        {risk.explanation.slice(0, 4).map((item) => (
          <li key={item} className="border-l-2 border-line pl-3">
            {item}
          </li>
        ))}
      </ul>
    </section>
  );
}
