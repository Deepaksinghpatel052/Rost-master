from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import RoastRequest, RoastResponse
from services.claude_service import get_roast_response

app = FastAPI(
    title="Roast Master API",
    description="Ek funny AI jo har query ka jawab roast karte hue deta hai",
    version="1.0.0"
)

# CORS enable kar rahe hain taaki koi bhi frontend (web/mobile app) isko call kar sake
# Production mein "*" ki jagah apne actual frontend domain daalo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Simple welcome route, batata hai API zinda hai"""
    return {"message": "Roast Master API chal rahi hai! /docs pe jaake test karo."}


@app.get("/health")
def health_check():
    """Server ki health check karne ke liye, hosting platforms isko use karte hain"""
    return {"status": "ok"}


@app.post("/roast", response_model=RoastResponse)
def roast(request: RoastRequest):
    """
    Main endpoint — user ka message leta hai aur Claude se roast wala
    jawab generate karke wapas bhejta hai.
    """
    try:
        reply = get_roast_response(request.message)
        return RoastResponse(reply=reply)
    except RuntimeError as e:
        # Hamare apne service se aaya hua controlled error
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        # Koi bhi anjaan error, generic 500 de dena
        raise HTTPException(status_code=500, detail=f"Kuch galat ho gaya: {str(e)}")
