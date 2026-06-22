from anthropic import Anthropic, APIError, APIConnectionError, RateLimitError
from config import ANTHROPIC_API_KEY, CLAUDE_MODEL, MAX_TOKENS
from prompts import ROAST_MASTER_SYSTEM_PROMPT

# Anthropic client ek baar banate hain, har request pe naya nahi banana
client = Anthropic(api_key=ANTHROPIC_API_KEY)


def get_roast_response(user_message: str) -> str:
    """
    User ke message ko Claude ko roast-master system prompt ke saath bhejta hai
    aur roast wala reply wapas karta hai.

    Agar API call fail ho jaye (rate limit, connection issue, etc.),
    to ek meaningful exception raise karta hai jise main.py mein handle kiya jayega.
    """
    try:
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=MAX_TOKENS,
            system=ROAST_MASTER_SYSTEM_PROMPT,
            messages=[
                {"role": "user", "content": user_message}
            ]
        )

        # response.content ek list hoti hai blocks ki, text wala block nikal rahe hain
        reply_text = "".join(
            block.text for block in response.content if block.type == "text"
        )

        return reply_text.strip()

    except RateLimitError:
        raise RuntimeError("Abhi requests zyada aa rahi hain, thodi der mein try karo.")
    except APIConnectionError:
        raise RuntimeError("Claude API se connect nahi ho paya. Internet/server check karo.")
    except APIError as e:
        raise RuntimeError(f"Claude API mein error aaya: {str(e)}")
