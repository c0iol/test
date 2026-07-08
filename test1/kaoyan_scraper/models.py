from __future__ import annotations

from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class DegreeLevel(str, Enum):
    MASTER = "硕士"
    PHD = "博士"


class StudyMode(str, Enum):
    FULL_TIME = "全日制"
    PART_TIME = "非全日制"


class ExamCategory(str, Enum):
    NATIONAL = "全国统考"
    JOINT = "联合考试"
    RECOMMEND = "推荐免试"


class UniversityInfo(BaseModel):
    name: str
    code: Optional[str] = None
    location: Optional[str] = None
    type: Optional[str] = None
    website: Optional[str] = None
    is_985: bool = False
    is_211: bool = False
    is_shuangyiliu: bool = False


class ProgramInfo(BaseModel):
    name: str
    code: str
    degree_level: DegreeLevel = DegreeLevel.MASTER
    study_mode: StudyMode = StudyMode.FULL_TIME
    duration_years: Optional[int] = None
    tuition_fee: Optional[str] = None
    description: Optional[str] = None


class EnrollmentPlan(BaseModel):
    university: UniversityInfo
    program: ProgramInfo
    total_quota: int = 0
    exempt_quota: int = 0
    public_quota: int = 0
    exam_categories: list[ExamCategory] = []
    exam_subjects: list[str] = []
    notes: Optional[str] = None


class AdmissionRecord(BaseModel):
    university: UniversityInfo
    program: ProgramInfo
    year: int
    enrollment_count: int = 0
    min_score: Optional[float] = None
    max_score: Optional[float] = None
    avg_score: Optional[float] = None
    num_applicants: Optional[int] = None
    admission_rate: Optional[float] = None


class Announcement(BaseModel):
    title: str
    url: str
    publish_date: Optional[date] = None
    source: str
    content_summary: Optional[str] = None
    category: str = "通知"


class ScrapeResult(BaseModel):
    source: str
    scraped_at: datetime = Field(default_factory=datetime.now)
    universities: list[UniversityInfo] = []
    programs: list[ProgramInfo] = []
    enrollment_plans: list[EnrollmentPlan] = []
    admission_records: list[AdmissionRecord] = []
    announcements: list[Announcement] = []
    error: Optional[str] = None
