from anthropic import Anthropic, APIError, APIConnectionError, RateLimitError
from config import ANTHROPIC_API_KEY, CLAUDE_MODEL, MAX_TOKENS
from prompts import ROAST_MASTER_SYSTEM_PROMPT

# Create the Anthropic client once, not on every request
client = Anthropic(api_key=ANTHROPIC_API_KEY)


def get_roast_response(user_message: str, history: list[dict] | None = None) -> str:
    """
    Sends the user's message to Claude along with the roast-master
    system prompt, and returns the roast reply.

    history: list of past query-answer pairs, format:
             [{"user_message": "...", "ai_reply": "..."}, ...]
             Used to give Claude conversation context, so it can
             "remember" earlier turns.

    Raises a RuntimeError with a clear message if the API call fails
    (rate limit, connection issue, missing key, etc.), which main.py handles.
    """
    if not ANTHROPIC_API_KEY:
        raise RuntimeError(
            "Cloud LLM is enabled but ANTHROPIC_API_KEY is not set. "
            "Add the key to your .env file, or disable cloud to use Ollama instead."
        )

    try:
        # Convert history into Claude's message format —
        # each pair becomes a "user" turn and an "assistant" turn
        messages = []
        if history:
            for turn in history:
                messages.append({"role": "user", "content": turn["user_message"]})
                messages.append({"role": "assistant", "content": turn["ai_reply"]})

        # Add the current new message at the end
        messages.append({"role": "user", "content": user_message})

        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=MAX_TOKENS,
            system=ROAST_MASTER_SYSTEM_PROMPT,
            messages=messages
        )

        # response.content is a list of blocks, extract the text block
        reply_text = "".join(
            block.text for block in response.content if block.type == "text"
        )

        return reply_text.strip()

    except RateLimitError:
        raise RuntimeError("Too many requests right now, please try again shortly.")
    except APIConnectionError:
        raise RuntimeError("Could not connect to Claude API. Check your internet/server.")
    except APIError as e:
        raise RuntimeError(f"Claude API returned an error: {str(e)}")