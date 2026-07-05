"use client";

import ReactECharts from "echarts-for-react";
import type { FlowResponse } from "@/lib/types";

export default function SankeyFlow({ flow }: { flow: FlowResponse }) {
  const option = {
    tooltip: {
      trigger: "item",
      triggerOn: "mousemove"
    },
    series: [
      {
        type: "sankey",
        data: flow.nodes,
        links: flow.links,
        emphasis: { focus: "adjacency" },
        nodeWidth: 14,
        nodeGap: 10,
        lineStyle: { color: "gradient", curveness: 0.5 },
        label: { color: "#17202a", fontSize: 11 }
      }
    ]
  };

  return (
    <section className="dashboard-card p-5">
      <div className="mb-4">
        <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Fund Flow Sankey</p>
        <p className="mt-1 text-sm text-slate-600">{flow.links.length} aggregated transfer links</p>
      </div>
      <div className="h-[420px] min-h-[320px]">
        <ReactECharts option={option} style={{ height: "100%", width: "100%" }} />
      </div>
    </section>
  );
}
