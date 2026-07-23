from __future__ import annotations

from collections import defaultdict

from domain.graph.graph_edge import GraphEdge


class GraphIndex:

    def __init__(self) -> None:

        self.outgoing = defaultdict(list)
        self.incoming = defaultdict(list)

        self.by_relation = defaultdict(list)

        self.by_source_relation = defaultdict(list)
        self.by_target_relation = defaultdict(list)

    # -------------------------------------------------------------------------
    # Edge indexing
    # -------------------------------------------------------------------------

    def add_edge(self, edge: GraphEdge) -> None:
        """
        Index an edge.
        """

        self.outgoing[edge.source].append(edge)

        self.incoming[edge.target].append(edge)

        self.by_relation[edge.relation].append(edge)

        self.by_source_relation[
            (edge.source, edge.relation)
        ].append(edge)

        self.by_target_relation[
            (edge.target, edge.relation)
        ].append(edge)


    def remove_edge(self, edge: GraphEdge) -> None:
        """
        Remove an indexed edge.
        """

        self.outgoing[edge.source].remove(edge)

        self.incoming[edge.target].remove(edge)

        self.by_relation[edge.relation].remove(edge)

        self.by_source_relation[
            (edge.source, edge.relation)
        ].remove(edge)

        self.by_target_relation[
            (edge.target, edge.relation)
        ].remove(edge)

        # -------------------------------------------------------------------------
    # Lookup
    # -------------------------------------------------------------------------

    def outgoing_edges(
        self,
        node_id: str,
    ) -> list[GraphEdge]:

        return list(
            self.outgoing.get(
                node_id,
                (),
            )
        )


    def incoming_edges(
        self,
        node_id: str,
    ) -> list[GraphEdge]:

        return list(
            self.incoming.get(
                node_id,
                (),
            )
        )


    def edges_by_relation(
        self,
        relation,
    ) -> list[GraphEdge]:

        return list(
            self.by_relation.get(
                relation,
                (),
            )
        )

    def clear(self) -> None:
        """
        Remove all indexes.
        """

        self.outgoing.clear()

        self.incoming.clear()

        self.by_relation.clear()

        self.by_source_relation.clear()

        self.by_target_relation.clear()


    def add_edge(
        self,
        edge: GraphEdge,
    ) -> GraphEdge:

        self.edges.append(edge)

        self.index.add_edge(edge)

        return edge

    def remove_edge(
        self,
        edge: GraphEdge,
    ) -> bool:
    
        try:
            self.edges.remove(edge)
        except ValueError:
            return False
    
        self.index.remove_edge(edge)
    
        return True
    

    def edges_from(
        self,
        node_id: str,
    ):

        return self.index.outgoing_edges(node_id)


    def edges_to(
        self,
        node_id: str,
    ):

        return self.index.incoming_edges(node_id)


    def edges_by_relation(
        self,
        relation,
    ):

        return self.index.edges_by_relation(relation)