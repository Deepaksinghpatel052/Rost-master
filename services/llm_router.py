from llm_config import is_cloud_enabled
from services.claude_service import get_roast_response as get_claude_response
from services.ollama_service import get_ollama_roast_response


def get_roast_response_routed(user_message: str, history: list[dict] | None = None) -> tuple[str, str]:
    """
    Calls Claude (cloud) or Ollama (local) depending on the current setting.

    Returns: (reply_text, provider_used)
             provider_used will be "cloud" or "local", so the caller
             knows which model generated the response.
    """
    if is_cloud_enabled():
        reply = get_claude_response(user_message, history=history)
        return reply, "cloud"
    else:
        reply = get_ollama_roast_response(user_message, history=history)
        return reply, "local"