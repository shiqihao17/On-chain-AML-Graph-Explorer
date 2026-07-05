"use client";

import { useParams, useRouter } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import AddressSummaryCard from "@/components/AddressSummaryCard";
import ClusterTable from "@/components/ClusterTable";
import GraphExplorer from "@/components/GraphExplorer";
import MetricsPanel from "@/components/MetricsPanel";
import ReportPanel from "@/components/ReportPanel";
import RiskScoreCard from "@/components/RiskScoreCard";
import SankeyFlow from "@/components/SankeyFlow";
import SearchBar from "@/components/SearchBar";
import { getAddress, getCluster, getFlow, getGraph, getReport, getRisk } from "@/lib/api";
import type { AddressSummary, ClusterResponse, FlowResponse, GraphResponse, ReportResponse, RiskResponse } from "@/lib/types";

export default function AddressPage() {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const addressId = useMemo(() => decodeURIComponent(params.id), [params.id]);
  const [hop, setHop] = useState(2);
  const [address, setAddress] = useState<AddressSummary | null>(null);
  const [risk, setRisk] = useState<RiskResponse | null>(null);
  const [graph, setGraph] = useState<GraphResponse | null>(null);
  const [flow, setFlow] = useState<FlowResponse | null>(null);
  const [cluster, setCluster] = useState<ClusterResponse | null>(null);
  const [report, setReport] = useState<ReportResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let isActive = true;
    setLoading(true);
    setError(null);
    Promise.all([
      getAddress(addressId),
      getRisk(addressId),
      getGraph(addressId, hop),
      getFlow(addressId, hop),
      getCluster(addressId),
      getReport(addressId)
    ])
      .then(([addressData, riskData, graphData, flowData, clusterData, reportData]) => {
        if (!isActive) return;
        setAddress(addressData);
        setRisk(riskData);
        setGraph(graphData);
        setFlow(flowData);
        setCluster(clusterData);
        setReport(reportData);
      })
      .catch((caught: Error) => {
        if (isActive) setError(caught.message);
      })
      .finally(() => {
        if (isActive) setLoading(false);
      });
    return () => {
      isActive = false;
    };
  }, [addressId, hop]);

  return (
    <main className="min-h-screen bg-mist">
      <div className="mx-auto max-w-7xl px-5 py-6">
        <header className="mb-6 flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
          <button onClick={() => router.push("/")} className="w-fit text-sm font-semibold text-riskBlue hover:text-blue-700">
            Back to search
          </button>
          <div className="w-full max-w-2xl">
            <SearchBar />
          </div>
        </header>

        {loading && (
          <div className="dashboard-card p-8 text-center text-sm font-semibold text-slate-600">Loading address analysis...</div>
        )}

        {error && !loading && (
          <div className="dashboard-card border-red-200 bg-red-50 p-6 text-riskRed">
            <p className="font-semibold">Unable to load address</p>
            <p className="mt-2 text-sm">{error}</p>
          </div>
        )}

        {!loading && !error && address && risk && graph && flow && cluster && report && (
          <div className="space-y-5">
            <AddressSummaryCard address={address} />
            <div className="grid gap-5 lg:grid-cols-[360px_1fr]">
              <RiskScoreCard risk={risk} />
              <MetricsPanel address={address} risk={risk} />
            </div>
            <GraphExplorer graph={graph} hop={hop} onHopChange={setHop} />
            <SankeyFlow flow={flow} />
            <ClusterTable cluster={cluster} />
            <section className="dashboard-card p-5">
              <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Risk Explanation</p>
              <ul className="mt-3 space-y-2 text-sm leading-6 text-slate-700">
                {risk.explanation.map((item) => (
                  <li key={item} className="border-l-2 border-line pl-3">
                    {item}
                  </li>
                ))}
              </ul>
            </section>
            <ReportPanel report={report} />
          </div>
        )}
      </div>
    </main>
  );
}
