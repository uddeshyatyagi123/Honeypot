import json
import base64
from fastapi import APIRouter, WebSocket

router = APIRouter()

# -------------------------
# Twilio Audio Settings
# -------------------------
SAMPLE_RATE = 8000          # Hz
BYTES_PER_SAMPLE = 1        # μ-law
CHUNK_SECONDS = 2.5

CHUNK_SIZE = int(SAMPLE_RATE * CHUNK_SECONDS * BYTES_PER_SAMPLE)


@router.websocket("/media")
async def twilio_media_stream(ws: WebSocket):
    await ws.accept()
    print("✅ Twilio connected")

    buffer = bytearray()

    while True:
        message = await ws.receive_text()
        data = json.loads(message)

        event = data.get("event")

        if event == "media":
            # 🔊 Real-time 20ms frame
            frame = base64.b64decode(data["media"]["payload"])
            buffer.extend(frame)

            # 🔥 Emit chunk immediately when ready
            if len(buffer) >= CHUNK_SIZE:
                chunk = bytes(buffer[:CHUNK_SIZE])
                buffer = buffer[CHUNK_SIZE:]

                # PUSH chunk to main.py
                await ws.app.state.audio_chunk_queue.put(chunk)

        elif event == "stop":
            print("📴 Call ended")
            break
