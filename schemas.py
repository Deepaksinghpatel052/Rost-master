from pydantic import BaseModel, Field


class RoastRequest(BaseModel):
    """User se aane wala request body"""
    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="User ka sawaal ya query jiska roast wala jawab chahiye"
    )


class RoastResponse(BaseModel):
    """Backend se jaane wala response body"""
    reply: str = Field(..., description="AI ka roast wala jawab")
