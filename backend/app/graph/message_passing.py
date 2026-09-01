"""
2-Hop and 3-Hop Message Passing Utilities
"""

from typing import List, Dict, Tuple
from backend.app.graph.knowledge_graph import ClinicalKnowledgeGraph


class RelationalMessagePasser:
    """Computes multi-hop pathway activations across clinical nutrition entities."""

    def __init__(self, graph: ClinicalKnowledgeGraph):
        self.graph = graph

    def trace_user_to_food_pathways(self, user_conditions: List[str]) -> Dict[str, List[str]]:
        """
        Traces Hop 0 (User -> Condition) -> Hop 1 (Condition -> Nutrient) -> Hop 2 (Nutrient -> Food).
        """
        pathways = {}
        for cond in user_conditions:
            cond_node_id = f"Cond:{cond}"
            nutrients = self.graph.get_neighbors(cond_node_id)
            pathways[cond] = [n.label for n in nutrients]
        return pathways
