from pydantic import BaseModel, Field


class RoastRequest(BaseModel):
    """Request body sent by the user"""
    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="The user's question/message that needs a roast-style reply"
    )


class RoastResponse(BaseModel):
    """Response body sent back to the user"""
    reply: str = Field(..., description="The AI's roast-style reply")
    provider: str = Field(..., description="Which LLM was used: 'cloud' or 'local'")


class ToggleCloudRequest(BaseModel):
    """Request body to turn the cloud LLM ON/OFF"""
    enabled: bool = Field(..., description="True = Cloud (Claude) ON, False = OFF (Ollama will be used)")


class LLMStatusResponse(BaseModel):
    """Response showing the current LLM provider status"""
    cloud_enabled: bool = Field(..., description="Whether the cloud LLM is currently ON or OFF")
    active_provider: str = Field(..., description="Currently active provider: 'cloud' or 'local'")