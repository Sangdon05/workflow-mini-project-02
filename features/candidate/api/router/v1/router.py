from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Query

from features.candidate.api.router.schemas import (
    CandidateDossierResponse,
    CandidateListQuery,
    CandidateListResponse,
    CandidateScreeningRequest,
    CandidateScreenStartResponse,
)
from shared.api.schemas import APIResponse

router = APIRouter(prefix="/vi/candidate", tags=["Candidate"])

# TODO: 상세 구현 필요


@router.post(
    "/screen",
    description="지원자 이력서 파일 경로를 전달 받아 평가 시작",
    tags=["Candidate"],
    response_model=APIResponse[CandidateScreenStartResponse],
)
async def screen(request: CandidateScreeningRequest): ...


@router.get(
    "/list",
    description="평가한 지원자 목록",
    tags=["Candidate"],
    response_model=APIResponse[CandidateListResponse],
)
async def list(params: Annotated[CandidateListQuery, Query()]): ...


@router.get(
    "/{thread_id}/dossier",
    description="지원자별 심사 진행 상태, 토론 내역, 최종 평가표 링크 조회",
    tags=["Candidate"],
    response_model=APIResponse[CandidateDossierResponse],
)
async def get_dossier(thread_id: str): ...
