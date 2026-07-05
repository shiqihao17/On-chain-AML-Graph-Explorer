"use client";

import type { ReportResponse } from "@/lib/types";

export default function ReportPanel({ report }: { report: ReportResponse }) {
  async function copyMarkdown() {
    await navigator.clipboard.writeText(report.markdown);
  }

  function downloadMarkdown() {
    const blob = new Blob([report.markdown], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = `${report.address_id}-aml-report.md`;
    document.body.appendChild(anchor);
    anchor.click();
    document.body.removeChild(anchor);
    URL.revokeObjectURL(url);
  }

  return (
    <section className="dashboard-card p-5">
      <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Investigation Report</p>
          <p className="mt-1 text-sm text-slate-600">Markdown report generated from the current demo dataset.</p>
        </div>
        <div className="flex gap-2">
          <button onClick={copyMarkdown} className="rounded-md border border-line bg-white px-3 py-2 text-sm font-semibold text-ink hover:bg-mist">
            Copy Markdown
          </button>
          <button onClick={downloadMarkdown} className="rounded-md bg-ink px-3 py-2 text-sm font-semibold text-white hover:bg-slate-700">
            Download .md
          </button>
        </div>
      </div>
      <pre className="max-h-[520px] overflow-auto rounded-md border border-line bg-slate-950 p-4 text-sm leading-6 text-slate-100">{report.markdown}</pre>
    </section>
  );
}
