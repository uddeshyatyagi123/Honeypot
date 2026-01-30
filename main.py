import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager

# from stt.speech_to_text import transcribe
# from features.text_features import extract_text_features
# from features.audio_features import extract_audio_features
# from models.scam_risk_model import predict_risk
# from honeypot.persona import init_persona
# from honeypot.responder import honeypot_loop

from Telephony.TwilioStream import router as twilio_router
from fastapi import  Response







# -------------------------
# Lifespan (startup/shutdown)
# -------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 🔥 Startup
    app.state.audio_chunk_queue = asyncio.Queue()
    app.state.pipeline_task = asyncio.create_task(call_pipeline(app))

    print("📞 Call started...\n")

    yield

    # 🛑 Shutdown
    app.state.pipeline_task.cancel()
    print("🛑 App shutting down")

    

# -------------------------
# FastAPI App
# -------------------------
app = FastAPI(
    title="AI Scam Honeypot",
    lifespan=lifespan
)



@app.post("/twiml")
def twiml():
    xml = """
    <Response>
      <Start>
        <Stream url="wss://ashlie-unenthralled-governmentally.ngrok-free.dev/media" />
      </Start>
      <Say>This call is monitored</Say>
      <Pause length="600"/>
    </Response>
    """
    return Response(content=xml, media_type="application/xml")



# Include Twilio router
app.include_router(twilio_router)

risk_history = []


# -------------------------
# MAIN PIPELINE (your logic)
# -------------------------
async def call_pipeline(app: FastAPI):
    while True:
        # ⏳ Wait for real-time audio chunk
        audio = await app.state.audio_chunk_queue.get()
        print("recieved audio chunks")

        # 1️⃣ Speech → Text
        # text, lang = transcribe(audio)
        # print(f"Scammer ({lang}): {text}")

        # 2️⃣ Feature extraction
        # text_feat = extract_text_features(text)
        # audio_feat = extract_audio_features(audio)

        # 3️⃣ Risk prediction
        # risk = predict_risk(text_feat, audio_feat)
        # risk_history.append(risk)

        # print(f"⚠ Scam risk: {risk:.2f}\n")

        # 4️⃣ Honeypot trigger
        # if risk > 0.8:
        #     persona = init_persona()
        #     honeypot_loop(persona)
        #     break
