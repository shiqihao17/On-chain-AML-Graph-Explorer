import type { AddressSummary } from "@/lib/types";

function labelClass(label: string) {
  if (label === "illicit") return "bg-red-50 text-riskRed ring-red-100";
  if (label === "licit") return "bg-green-50 text-riskGreen ring-green-100";
  return "bg-slate-100 text-slate-700 ring-slate-200";
}

export default function AddressSummaryCard({ address }: { address: AddressSummary }) {
  return (
    <section className="dashboard-card p-5">
      <div className="flex flex-col gap-4 md:flex-row md:items-start md:justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Address Summary</p>
          <h1 className="mt-2 break-all text-2xl font-semibold text-ink">{address.address_id}</h1>
          <p className="mt-2 text-sm text-slate-600">
            Active from {address.first_seen} to {address.last_seen}
          </p>
        </div>
        <span className={`w-fit rounded-md px-3 py-1 text-sm font-semibold ring-1 ${labelClass(address.label)}`}>
          {address.label}
        </span>
      </div>
    </section>
  );
}
