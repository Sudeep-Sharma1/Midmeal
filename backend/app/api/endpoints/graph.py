"""
Knowledge Graph Visualization API Endpoints
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/elements", summary="Get Interactive Graph Elements for Canvas Visualization")
def get_graph_elements():
    """
    Returns knowledge graph nodes and relational edges for dynamic HTML5 Canvas rendering.
    """
    nodes = [
        {"id": "User", "label": "User (Live Profile)", "type": "user", "color": "#00E5FF"},
        {"id": "Cond:Diabetes", "label": "Type 2 Diabetes", "type": "condition", "color": "#FF5252"},
        {"id": "Cond:HTN", "label": "Hypertension", "type": "condition", "color": "#FF7043"},
        {"id": "Nutr:Fiber", "label": "Dietary Fiber (>=35g)", "type": "nutrient", "color": "#69F0AE"},
        {"id": "Nutr:Sodium", "label": "Sodium (<=1500mg)", "type": "nutrient", "color": "#FFD740"},
        {"id": "Nutr:Potassium", "label": "Potassium (Target 3500mg)", "type": "nutrient", "color": "#40C4FF"},
        {"id": "Food:BarnyardMillet", "label": "Barnyard Millet Idli", "type": "food", "color": "#E040FB"},
        {"id": "Food:Moringa", "label": "Murungai Poriyal", "type": "food", "color": "#7C4DFF"},
        {"id": "Food:MoongDal", "label": "Yellow Moong Dal", "type": "food", "color": "#B388FF"},
    ]

    edges = [
        {"source": "User", "target": "Cond:Diabetes", "relation": "HAS_CONDITION"},
        {"source": "User", "target": "Cond:HTN", "relation": "HAS_CONDITION"},
        {"source": "Cond:Diabetes", "target": "Nutr:Fiber", "relation": "REQUIRES"},
        {"source": "Cond:HTN", "target": "Nutr:Sodium", "relation": "RESTRICTS"},
        {"source": "Cond:HTN", "target": "Nutr:Potassium", "relation": "REQUIRES"},
        {"source": "Nutr:Fiber", "target": "Food:BarnyardMillet", "relation": "CONTAINS"},
        {"source": "Nutr:Potassium", "target": "Food:Moringa", "relation": "CONTAINS"},
        {"source": "Nutr:Fiber", "target": "Food:MoongDal", "relation": "CONTAINS"},
    ]

    return {
        "total_nodes": len(nodes),
        "total_edges": len(edges),
        "nodes": nodes,
        "edges": edges,
    }
