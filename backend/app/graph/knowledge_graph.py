"""
Knowledge Graph Structure and Schema Definitions
"""

from typing import Dict, List, Set, Any
from dataclasses import dataclass, field


@dataclass
class GraphNode:
    node_id: str
    node_type: str  # User, Condition, Nutrient, Food, Allergen, Region
    label: str
    properties: Dict[str, Any] = field(default_factory=dict)


@dataclass
class GraphEdge:
    edge_id: str
    source_id: str
    relation: str  # HAS_CONDITION, RESTRICTS, REQUIRES, CONTAINS, etc.
    target_id: str
    weight: float = 1.0
    properties: Dict[str, Any] = field(default_factory=dict)


class ClinicalKnowledgeGraph:
    """In-memory and persistent graph manager for multi-relational clinical nutrition."""

    def __init__(self):
        self.nodes: Dict[str, GraphNode] = {}
        self.edges: List[GraphEdge] = []
        self.adj_list: Dict[str, List[GraphEdge]] = {}

    def add_node(self, node: GraphNode):
        self.nodes[node.node_id] = node
        if node.node_id not in self.adj_list:
            self.adj_list[node.node_id] = []

    def add_edge(self, edge: GraphEdge):
        self.edges.append(edge)
        if edge.source_id not in self.adj_list:
            self.adj_list[edge.source_id] = []
        self.adj_list[edge.source_id].append(edge)

    def get_neighbors(self, node_id: str, relation: str = None) -> List[GraphNode]:
        neighbors = []
        for edge in self.adj_list.get(node_id, []):
            if relation is None or edge.relation == relation:
                if edge.target_id in self.nodes:
                    neighbors.append(self.nodes[edge.target_id])
        return neighbors

    def get_stats(self) -> Dict[str, int]:
        return {
            "total_nodes": len(self.nodes),
            "total_edges": len(self.edges),
        }
