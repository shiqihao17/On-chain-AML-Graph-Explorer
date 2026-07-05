import SearchBar from "@/components/SearchBar";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-mist">
      <section className="mx-auto flex min-h-screen max-w-6xl flex-col justify-center px-5 py-10">
        <div className="max-w-3xl">
          <p className="text-sm font-semibold uppercase tracking-wide text-riskBlue">Compliance Research Dashboard</p>
          <h1 className="mt-4 text-4xl font-semibold tracking-normal text-ink sm:text-6xl">
            On-chain AML Graph Explorer
          </h1>
          <p className="mt-5 max-w-2xl text-lg leading-8 text-slate-600">
            Graph-based wallet risk analysis, multi-hop fund flow tracing, and address clustering for compliance research.
          </p>
        </div>
        <div className="mt-10 dashboard-card max-w-3xl p-5">
          <SearchBar />
        </div>
        <p className="mt-6 max-w-3xl rounded-md border border-line bg-white p-4 text-sm leading-6 text-slate-600">
          This tool is for educational and compliance research purposes only. Risk scores and clusters are heuristic-based and should not be used as sole evidence for enforcement, attribution, or financial decisions.
        </p>
      </section>
    </main>
  );
}
