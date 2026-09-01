"""
Heterogeneous Graph Neural Network Architecture Definition (Multi-Hop PyTorch Layer)
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from backend.app.ml.base_model import BaseGraphModel


class HeteroGNNLayer(nn.Module):
    """
    Relational Message Passing Layer supporting User -> Condition -> Nutrient -> Food message aggregation.
    """

    def __init__(self, in_dim: int, out_dim: int):
        super().__init__()
        self.w_cond = nn.Linear(in_dim, out_dim)
        self.w_nutr = nn.Linear(in_dim, out_dim)
        self.w_food = nn.Linear(in_dim, out_dim)
        self.layer_norm = nn.LayerNorm(out_dim)

    def forward(self, x: torch.Tensor, edge_index: torch.Tensor) -> torch.Tensor:
        # Linear projection and normalization placeholder
        out = self.w_food(x)
        return self.layer_norm(F.relu(out))


class ArogyaHeteroGNN(BaseGraphModel):
    """
    3-Hop Heterogeneous Graph Neural Network for Clinical Nutrition.
    """

    def __init__(self, num_nodes_dict: dict = None, embedding_dim: int = 64):
        super().__init__(embedding_dim=embedding_dim)
        self.embedding_dim = embedding_dim
        self.layer1 = HeteroGNNLayer(embedding_dim, embedding_dim)
        self.layer2 = HeteroGNNLayer(embedding_dim, embedding_dim)
        self.bilinear = nn.Bilinear(embedding_dim, embedding_dim, 1)

    def forward(self, x: torch.Tensor, edge_index: torch.Tensor) -> torch.Tensor:
        h1 = self.layer1(x, edge_index)
        h2 = self.layer2(h1, edge_index)
        return h2

    def predict_link(self, src_emb: torch.Tensor, dst_emb: torch.Tensor) -> torch.Tensor:
        score = self.bilinear(src_emb, dst_emb)
        return torch.sigmoid(score)
