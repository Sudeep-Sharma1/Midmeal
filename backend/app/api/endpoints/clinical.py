"""
Clinical Conditions & Guidelines API Endpoints
"""

from typing import List
from fastapi import APIRouter
from backend.app.schemas.clinical import ConditionDetail
from backend.app.services.clinical_service import ClinicalService

router = APIRouter()


@router.get("/conditions", response_model=List[ConditionDetail], summary="Get Supported Clinical Conditions")
def get_conditions():
    """
    Returns clinical conditions and their associated guideline summaries (RSSDI, CSI, KDIGO, LAI).
    """
    return ClinicalService.get_supported_conditions()
