from enum import StrEnum

from pydantic import BaseModel, Field


class CandidateScreeningRequest(BaseModel):
    """지원자의 이력서/포트폴리오 파일이 업로드된 주소를 입력하면 분석을 시작한다."""

    file_url: str = Field(description="지원자 이력서 파일 주소")


class CandidateScreenStartResponse(BaseModel):
    """지원자 이력서 분석 진행하여 생성된 쓰레드 고유값을 가진다."""

    thread_id: str = Field(description="지원자 평가 진행 중인 쓰레드 고유값")


class CandidateListQuery(BaseModel):
    """지원자 이력서/포트폴리오 분석 내역"""

    offset: int = Field(0, description="요청할 페이지", ge=0)
    limit: int = Field(20, description="요청한 페이지에 최대 아이템 개수", ge=20)


class CandidateStatus(StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    REJECTED = "REJECTED"
    COMPLETED = "COMPLETED"


class CandidateListItem(BaseModel):
    """이력서 분석 정보"""

    thread_id: str = Field(description="이력서 분석 쓰레드 고유값")
    status: CandidateStatus = Field(description="이력서 분석 상태")


class CandidateListResponse(BaseModel):
    """이력서 분석 정보 목록"""

    items: list[CandidateListItem] = Field(description="이력서 분석 목록")
    total: int = Field(description="전체 목록 개수", ge=0)
    offset: int = Field(description="현재 페이지 번호", ge=0)
    limit: int = Field(20, description="요청한 페이지 최대 아이템 개수", ge=1)


class DiscussionRole(StrEnum):
    PRACTICAL = "PRACTICAL"
    HR = "HR"


class DiscussionEntry(BaseModel):
    """실무/HR 등 역할에 따른 토론 내용"""

    role: DiscussionRole = Field(description="발언자 역할 (실무/HR 등)")
    message: str = Field(description="토론 내용")


class CandidateDossierResponse(BaseModel):
    """이력서 분석 상세 정보"""

    thread_id: str = Field(description="이력서 분석 쓰레드 고유값")
    status: CandidateStatus = Field(description="이력서 분석 상태")
    messages: list[DiscussionEntry] = Field(description="실무/HR 간 토론 내역")
    final_report_url: str = Field(description="최종 Notion 평가표 링크")
