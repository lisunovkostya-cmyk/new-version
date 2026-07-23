"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.graph.graph

Purpose
-------
Knowledge Graph implementation.

The Graph class stores nodes, edges and facts while delegating querying,
indexing and statistics to specialized helper classes.

===============================================================================
"""

from __future__ import annotations

from domain.graph.graph_edge import GraphEdge
from domain.graph.graph_fact import GraphFact
from domain.graph.graph_index import GraphIndex
from domain.graph.graph_node import GraphNode
from domain.graph.graph_query import GraphQuery
from domain.graph.graph_statistics import GraphStatistics
from domain.enums import NodeType

class Graph:
    """
    Knowledge Graph.

    Responsible only for storing graph objects and coordinating graph services.
    """

    def __init__(self) -> None:

        # ------------------------------------------------------------------
        # Storage
        # ------------------------------------------------------------------

        self.nodes: dict[str, GraphNode] = {}

        self.edges: list[GraphEdge] = []

        self.facts: dict[str, GraphFact] = {}

        # ------------------------------------------------------------------
        # Services
        # ------------------------------------------------------------------

        self.index = GraphIndex()

        self.query = GraphQuery(self)

        self.statistics = GraphStatistics(self)


    # -------------------------------------------------------------------------
    # Node operations
    # -------------------------------------------------------------------------

    def add_node(self, node: GraphNode) -> GraphNode:
        """
        Add a node to the graph.

        Existing nodes with the same identifier are replaced.
        """
        self.nodes[node.id] = node
        return node

    def remove_node(self, node_id: str) -> bool:
        """
        Remove a node from the graph.

        Returns
        -------
        bool
            True if the node existed.
        """
        if node_id not in self.nodes:
            return False

        del self.nodes[node_id]

        return True

    def get(self, node_id: str) -> GraphNode:
        """
        Return a node.

        Raises
        ------
        KeyError
            If the node does not exist.
        """
        return self.nodes[node_id]

    def get_or_none(self, node_id: str) -> GraphNode | None:
        """
        Return a node or None.
        """
        return self.nodes.get(node_id)

    def require(self, node_id: str) -> GraphNode:
        """
        Return a node or raise ValueError.
        """
        node = self.get_or_none(node_id)

        if node is None:
            raise ValueError(f"Unknown node: {node_id}")

        return node

    def by_type(self, node_type: NodeType | str) -> list[GraphNode]:
            """
            Return all nodes of the specified type.
            """
            return [
                node
                for node in self.nodes.values()
                if node.type == node_type
            ]
        # -------------------------------------------------------------------------
    # Edge operations
    # -------------------------------------------------------------------------

    def add_edge(self, edge: GraphEdge) -> GraphEdge:
        """
        Add an edge to the graph.
        """

        self.edges.append(edge)

        self.index.outgoing[edge.source].append(edge)
        self.index.incoming[edge.target].append(edge)

        self.index.by_relation[edge.relation].append(edge)

        self.index.by_source_relation[
            (edge.source, edge.relation)
        ].append(edge)

        self.index.by_target_relation[
            (edge.target, edge.relation)
        ].append(edge)

        return edge


    def remove_edge(self, edge: GraphEdge) -> bool:
        """
        Remove an edge from the graph.

        Returns
        -------
        bool
            True if the edge existed.
        """

        try:
            self.edges.remove(edge)
        except ValueError:
            return False

        self.index.outgoing[edge.source].remove(edge)
        self.index.incoming[edge.target].remove(edge)

        self.index.by_relation[edge.relation].remove(edge)

        self.index.by_source_relation[
            (edge.source, edge.relation)
        ].remove(edge)

        self.index.by_target_relation[
            (edge.target, edge.relation)
        ].remove(edge)

        return True


    def has_edge(
        self,
        source: str,
        relation,
        target: str,
    ) -> bool:
        """
        Check whether an edge exists.
        """

        return any(
            edge.target == target
            for edge in self.index.by_source_relation.get(
                (source, relation),
                [],
            )
        )
    
    def edges_from(self, node_id: str) -> list[GraphEdge]:
        """
        Return outgoing edges.
        """
        return list(self.index.outgoing.get(node_id, ()))


    def edges_to(self, node_id: str) -> list[GraphEdge]:
        """
        Return incoming edges.
        """
        return list(self.index.incoming.get(node_id, ()))


    def edges_by_relation(self, relation) -> list[GraphEdge]:
        """
        Return edges with the specified relation.
        """
        return list(self.index.by_relation.get(relation, ()))

    # -------------------------------------------------------------------------
    # Fact operations
    # -------------------------------------------------------------------------

    def add_fact(self, fact: GraphFact) -> GraphFact:
        """
        Add a semantic fact to the graph.
        """

        self.facts[fact.id] = fact

        return fact


    def remove_fact(self, fact_id: str) -> bool:
        """
        Remove a fact from the graph.
        """

        if fact_id not in self.facts:
            return False

        del self.facts[fact_id]

        return True


    def get_fact(self, fact_id: str) -> GraphFact:
        """
        Return a fact.
        """

        return self.facts[fact_id]


    def get_fact_or_none(self, fact_id: str) -> GraphFact | None:
        """
        Return a fact or None.
        """

        return self.facts.get(fact_id)

    def find_facts(
        self,
        subject: str | None = None,
        predicate: str | None = None,
        object: str | None = None,
    ) -> list[GraphFact]:
        """
        Find facts matching the specified triple.
        """

        result = []

        for fact in self.facts.values():

            if subject is not None and fact.subject != subject:
                continue

            if predicate is not None and fact.predicate != predicate:
                continue

            if object is not None and fact.object != object:
                continue

            result.append(fact)

        return result

    def fact_subject(self, subject: str) -> list[GraphFact]:
        """
        Return all facts having the specified subject.
        """
    
        return self.find_facts(subject=subject)
    
    
    def fact_predicate(self, predicate: str) -> list[GraphFact]:
        """
        Return all facts having the specified predicate.
        """
    
        return self.find_facts(predicate=predicate)
    
    
    def fact_object(self, object: str) -> list[GraphFact]:
        """
        Return all facts having the specified object.
        """
    
        return self.find_facts(object=object)
    
    
    
    @property
    def node_count(self) -> int:
        return self.statistics.node_count

    @property
    def edge_count(self) -> int:
        return self.statistics.edge_count

    @property
    def fact_count(self) -> int:
        return self.statistics.fact_count

    def __contains__(self, node_id: str) -> bool:
        return node_id in self.nodes


    def __len__(self) -> int:
        return len(self.nodes)


    def __iter__(self):
        return iter(self.nodes.values())


    def __getitem__(self, node_id: str) -> GraphNode:
        return self.get(node_id)


    def clear(self) -> None:
        """
        Remove all graph data.
        """

        self.nodes.clear()

        self.edges.clear()

        self.facts.clear()

        self.index.clear()

    def neighbors(self, node_id: str):
        return self.query.neighbors(node_id)


    def parents(self, node_id: str):
        return self.query.parents(node_id)


    def children(self, node_id: str):
        return self.query.children(node_id)

    def sequence(self, start, relation):
        return self.query.sequence(start, relation)