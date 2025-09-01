from pydantic import BaseModel, Field


class UploadDocResponse(BaseModel):
    status: str = Field(..., examples=["success"])
    filename: str = Field(..., examples=["example.txt"])


class AskQuestionRequest(BaseModel):
    question:str = Field(..., examples=["What is the main topic?"])
    filename:str = Field(..., examples=["example.test"])

class AskQuestionResponse(BaseModel):
    answer:str = Field(..., examples=["The document is about climate change."])
    context: str = Field(..., examples=["Climate change refers to long-term shifts in temperatures and weather patterns."])

