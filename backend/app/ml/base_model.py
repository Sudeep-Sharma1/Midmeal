"""
Base Neural Model Interface for Graph Learning
"""

from abc import ABC, abstractmethod
import torch
import torch.nn as nn


class BaseGraphModel(nn.Module, ABC):
    """Abstract Base Class for GNN Models in ArogyaGraph AI."""

    def __init__(self, embedding_dim: int = 64):
        super().__init__()
        self.embedding_dim = embedding_dim

    @abstractmethod
    def forward(self, *args, **kwargs):
        raise NotImplementedError("Subclasses must implement forward().")

    @abstractmethod
    def predict_link(self, src_emb: torch.Tensor, dst_emb: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError("Subclasses must implement predict_link().")
