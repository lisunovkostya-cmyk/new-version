"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.graph.graph_statistics

Purpose
-------
Provides statistical information about the Knowledge Graph.

The statistics object exposes commonly used graph metrics without placing
analytical logic inside the Graph class.
===============================================================================
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from domain.graph.graph import Graph


class GraphStatistics:
    """
    Graph statistics and metrics.
    """

    def __init__(self, graph: "Graph") -> None:
        self._graph = graph

    # -------------------------------------------------------------------------
    # Basic statistics
    # -------------------------------------------------------------------------

    @property
    def node_count(self) -> int:
        """
        Total number of graph nodes.
        """
        return len(self._graph.nodes)

    @property
    def edge_count(self) -> int:
        """
        Total number of graph edges.
        """
        return len(self._graph.edges)

    @property
    def fact_count(self) -> int:
        """
        Total number of semantic facts.
        """
        return len(self._graph.facts)

    # -------------------------------------------------------------------------
    # Helpers
    # -------------------------------------------------------------------------

    @property
    def is_empty(self) -> bool:
        """
        Returns True if the graph contains no nodes.
        """
        return self.node_count == 0

    def clear(self) -> None:
        """
        Reserved for future cached statistics.

        Currently GraphStatistics does not maintain caches,
        but this method keeps the API stable.
        """
        pass