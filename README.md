# On-chain AML Graph Explorer

## Overview

On-chain AML Graph Explorer is a production-quality MVP for educational compliance research. It analyzes demo wallet activity through graph metrics, multi-hop fund flow, risk scoring, address clustering, and Markdown investigation reports.

The app is intentionally framed as a compliance research dashboard. It is not a hacker-tracking, identity attribution, or de-anonymization tool.

## Features

- FastAPI backend with stable JSON endpoints.
- Next.js and TypeScript frontend with a clean risk/compliance dashboard.
- Deterministic demo data generator with addresses, transactions, edges, and clusters.
- NetworkX directed graph analysis for 1-hop, 2-hop, and 3-hop exploration.
- Heuristic risk scoring engine with explainable factors.
- ECharts network and Sankey visualizations.
- Address cluster API and table view.
- Markdown investigation report API with copy and download actions.
- Placeholder pipeline for future Elliptic++-style raw data under `backend/data/raw/ellipticplusplus/`.

## Tech Stack

- Backend: Python, FastAPI, Pandas, NetworkX, Pydantic, Uvicorn, python-dotenv
- Frontend: Next.js, TypeScript, Tailwind CSS, ECharts, echarts-for-react
- Data: CSV files generated locally for the MVP

## Architecture

```text
frontend/ Next.js dashboard
  -> calls NEXT_PUBLIC_API_BASE_URL
backend/ FastAPI application
  -> loads processed CSVs first, demo CSVs second
  -> builds a NetworkX DiGraph
  -> computes graph features, risk scores, clusters, flows, and reports
```

## Dataset

The MVP runs without external data. Demo CSVs are generated into `backend/data/demo/`:

- `addresses.csv`
- `transactions.csv`
- `edges.csv`
- `clusters.csv`

If files exist in `backend/data/processed/`, the backend loads those first. This keeps the app ready for future transformed Elliptic++-style data.

## Quick Start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_demo_data.py
uvicorn main:app --reload --port 8000

cd frontend
npm install
npm run dev
```

Then open `http://localhost:3000`.

## Demo Addresses

Try these after generating demo data:

- `addr_001` critical-risk illicit demo address
- `addr_006` unknown address with a short path to illicit activity
- `addr_012` unknown address connected to a high-risk cluster
- `addr_021` licit low-risk demo address
- `addr_034` unknown medium-risk demo address

## API Endpoints

- `GET /api/health`
- `GET /api/address/{address_id}`
- `GET /api/address/{address_id}/risk`
- `GET /api/address/{address_id}/graph?hop=2`
- `GET /api/address/{address_id}/flow?hop=2`
- `GET /api/address/{address_id}/cluster`
- `GET /api/address/{address_id}/report`

## Risk Scoring Methodology

Risk scores range from 0 to 100:

- 0-24: Low
- 25-49: Medium
- 50-74: High
- 75-100: Critical

Formula:

```text
0.30 * illicit_distance_score
+ 0.20 * illicit_neighbor_ratio_score
+ 0.15 * transaction_frequency_score
+ 0.15 * fund_concentration_score
+ 0.10 * pagerank_score
+ 0.10 * cluster_risk_score
```

The score is heuristic and explainable. It uses graph proximity to illicit labels, neighbor composition, transaction volume, outflow concentration, normalized PageRank, and cluster-level label composition.

## Address Clustering Methodology

The MVP uses `clusters.csv` when available. If cluster data is missing, it falls back to lightweight graph heuristics based on mutual transfers, shared counterparties, and dense ego networks. Clusters are probabilistic research signals and should not be interpreted as absolute ownership attribution.

## Compliance Disclaimer

This tool is for educational and compliance research purposes only. Risk scores and clusters are heuristic-based and should not be used as sole evidence for enforcement, attribution, or financial decisions.

## Future Improvements

- Add authentication and role-based access for compliance teams.
- Add persisted graph cache files for larger datasets.
- Implement a full Elliptic++ transformation pipeline.
- Add batch address screening and export workflows.
- Add unit and integration test suites.
- Add richer temporal analysis and typology tagging.
