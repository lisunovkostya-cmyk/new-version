"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.graph.graph_query

Purpose
-------
High-level query interface for the Knowledge Graph.

GraphQuery provides expressive search operations while delegating all
storage and traversal responsibilities to Graph.

The class contains no graph data.
===============================================================================
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from domain.graph.edge import Edge
from domain.graph.node import Node
from knowledge_builder.domain.models import relation

if TYPE_CHECKING:
    from domain.graph.graph import Graph


class GraphQuery:
    """
    High-level query interface for the knowledge graph.
    """

    def __init__(self, graph: Graph) -> None:
        self.graph = graph

    # =========================================================================
    # Node Queries
    # =========================================================================

    def find(
        self,
        *,
        type: str | None = None,
        **attributes,
    ) -> list[Node]:
        """
        Return all nodes matching the specified criteria.
        """

        result: list[Node] = []

        for node in self.graph:

            if type is not None and node.type != type:
                continue

            if all(node.get(key) == value for key, value in attributes.items()):
                result.append(node)

        return result

    def first(
        self,
        *,
        type: str | None = None,
        **attributes,
    ) -> Node | None:
        """
        Return the first matching node.
        """

        nodes = self.find(
            type=type,
            **attributes,
        )

        return nodes[0] if nodes else None

    def by_type(
        self,
        node_type: str,
    ) -> list[Node]:
        """
        Return all nodes of the specified type.
        """

        return self.find(type=node_type)

    def require(
        self,
        node_id: str,
    ) -> Node:
        """
        Return node or raise KeyError.
        """

        return self.graph.require(node_id)

    def get(
        self,
        node_id: str,
    ) -> Node | None:
        """
        Return node or None.
        """

        return self.graph.get_or_none(node_id)

    # =========================================================================
    # Traversal
    # =========================================================================

    def neighbors(
        self,
        node_id: str,
    ) -> list[Node]:
        return self.graph.neighbors(node_id)

    def children(
        self,
        node_id: str,
    ) -> list[Node]:
        return self.graph.children(node_id)

    def parents(
        self,
        node_id: str,
    ) -> list[Node]:
        return self.graph.parents(node_id)

    def neighbors_by_relation(
        self,
        node_id: str,
        relation: str,
    ) -> list[Node]:
        return self.graph.neighbors_by_relation(
            node_id,
            relation,
        )

    def parents_by_relation(
        self,
        node_id: str,
        relation: str,
    ) -> list[Node]:
        return self.graph.parents_by_relation(
            node_id,
            relation,
        )

    # =========================================================================
    # Edge Queries
    # =========================================================================

    def outgoing(
        self,
        node_id: str,
    ) -> list[Edge]:
        return self.graph.outgoing_edges(node_id)

    def incoming(
        self,
        node_id: str,
    ) -> list[Edge]:
        return self.graph.incoming_edges(node_id)

    # -------------------------------------------------------------------------
    # Neighbors
    # -------------------------------------------------------------------------

    def neighbors(self, node_id: str) -> list[GraphNode]:
        """
        Return all neighboring nodes.
        """

        return [
            self.graph.get(edge.target)
            for edge in self.graph.edges_from(node_id)
        ]


    def parents(self, node_id: str) -> list[GraphNode]:
        """
        Return all parent nodes.
        """

        return [
            self.graph.get(edge.source)
            for edge in self.graph.edges_to(node_id)
        ]


    def children(self, node_id: str) -> list[GraphNode]:
        """
        Alias for neighbors().
        """

        return self.neighbors(node_id)
    

    def neighbors_by_relation(
        self,
        node_id: str,
        relation,
    ) -> list[GraphNode]:
        """
        Return neighboring nodes connected by the specified relation.
        """

        return [
            self.graph.get(edge.target)
            for edge in self.graph.index.by_source_relation.get(
                (node_id, relation),
                (),
            )
        ]


    def parents_by_relation(
        self,
        node_id: str,
        relation,
    ) -> list[GraphNode]:
        """
        Return parent nodes connected by the specified relation.
        """

        return [
            self.graph.get(edge.source)
            for edge in self.graph.index.by_target_relation.get(
                (node_id, relation),
                (),
            )
        ]

    def neighbors_of_type(
        self,
        node_id: str,
        node_type,
    ) -> list[GraphNode]:
        """
        Return neighboring nodes of the specified type.
        """

        return [
            node
            for node in self.neighbors(node_id)
            if node.type == node_type
        ]

    def next(
        self,
        node_id: str,
        relation,
    ):
        """
        Return the first following node.
        """

        nodes = self.neighbors_by_relation(
            node_id,
            relation,
        )

        if nodes:
            return nodes[0]

        return None


    def previous(
        self,
        node_id: str,
        relation,
    ):
        """
        Return the first previous node.
        """

        nodes = self.parents_by_relation(
            node_id,
            relation,
        )

        if nodes:
            return nodes[0]

        return None


    def sequence(
        self,
        start: str,
        relation,
    ) -> list[GraphNode]:
        """
        Follow a linear relation chain.
        """

        result = []

        current = start

        visited = set()

        while current not in visited:

            visited.add(current)

            node = self.graph.get_or_none(current)

            if node is None:
                break

            result.append(node)

            next_node = self.next(
                current,
                relation,
            )

            if next_node is None:
                break

            current = next_node.id

        return result

 