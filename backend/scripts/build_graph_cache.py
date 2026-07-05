import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.graph_builder import build_graph


def main() -> None:
    graph = build_graph()
    print(f"Graph cache built: {graph.number_of_nodes()} nodes, {graph.number_of_edges()} directed edges")


if __name__ == "__main__":
    main()
