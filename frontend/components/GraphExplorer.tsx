"use client";

import ReactECharts from "echarts-for-react";
import type { GraphResponse } from "@/lib/types";

function nodeColor(node: GraphResponse["nodes"][number], center: string) {
  if (node.id === center) return "#2563eb";
  if (node.label === "illicit") return "#c2413b";
  if (node.label === "licit") return "#168a55";
  if (node.risk_score >= 50) return "#d97706";
  return "#64748b";
}

export default function GraphExplorer({
  graph,
  hop,
  onHopChange
}: {
  graph: GraphResponse;
  hop: number;
  onHopChange: (hop: number) => void;
}) {
  const option = {
    tooltip: {
      formatter: (params: { dataType: string; data: { name?: string; value?: number; source?: string; target?: string; tx_id?: string } }) => {
        if (params.dataType === "edge") {
          return `${params.data.source} -> ${params.data.target}<br/>Amount: ${params.data.value}<br/>Tx: ${params.data.tx_id}`;
        }
        return params.data.name || "";
      }
    },
    legend: [{ data: ["center", "illicit", "licit", "unknown", "high risk"], bottom: 0 }],
    series: [
      {
        type: "graph",
        layout: "force",
        roam: true,
        draggable: true,
        categories: [
          { name: "center" },
          { name: "illicit" },
          { name: "licit" },
          { name: "unknown" },
          { name: "high risk" }
        ],
        force: { repulsion: 180, edgeLength: [60, 130] },
        label: { show: true, formatter: "{b}", fontSize: 10 },
        data: graph.nodes.map((node) => {
          const category = node.id === graph.center ? "center" : node.risk_score >= 50 && node.label === "unknown" ? "high risk" : node.label;
          return {
            name: node.id,
            value: node.risk_score,
            category,
            symbolSize: node.id === graph.center ? 34 : Math.max(18, Math.min(32, node.risk_score / 3)),
            itemStyle: { color: nodeColor(node, graph.center) }
          };
        }),
        links: graph.edges.map((edge) => ({
          source: edge.source,
          target: edge.target,
          value: edge.amount,
          tx_id: edge.tx_id,
          lineStyle: { width: Math.max(1, Math.min(8, edge.amount / 4)), opacity: 0.6 },
          emphasis: { lineStyle: { width: Math.max(2, Math.min(10, edge.amount / 3)) } }
        }))
      }
    ]
  };

  return (
    <section className="dashboard-card p-5">
      <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Graph Explorer</p>
          <p className="mt-1 text-sm text-slate-600">{graph.nodes.length} addresses, {graph.edges.length} transfers</p>
        </div>
        <div className="inline-flex w-fit rounded-md border border-line bg-white p-1">
          {[1, 2, 3].map((value) => (
            <button
              key={value}
              onClick={() => onHopChange(value)}
              className={`rounded px-3 py-2 text-sm font-semibold transition ${hop === value ? "bg-ink text-white" : "text-slate-600 hover:bg-mist"}`}
            >
              {value}-hop
            </button>
          ))}
        </div>
      </div>
      <div className="h-[460px] min-h-[360px]">
        <ReactECharts option={option} style={{ height: "100%", width: "100%" }} />
      </div>
    </section>
  );
}
