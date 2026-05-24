from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime

class ReviewConfigCreate(BaseModel):
    task_name: str
    prompt_template: str
    dimensions: List[str]
    ai_model: str = "gpt-4o-mini"

class ReviewConfigResponse(ReviewConfigCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class SubmissionCreate(BaseModel):
    submission_id: str
    task_name: str
    annotator_id: str
    data_type: str = "text" # "text" 或者 "image_url"
    data: str

class SubmissionResponse(SubmissionCreate):
    id: int
    status: str
    created_at: datetime
    class Config:
        from_attributes = True

class ReviewResultResponse(BaseModel):
    id: int
    submission_id: str
    scores: Dict[str, int]
    ai_comment: str
    conclusion: str
    original_prompt: str
    created_at: datetime
    class Config:
        from_attributes = True

class WorkbenchResponse(BaseModel):
    submission: SubmissionResponse
    review: Optional[ReviewResultResponse] = None
