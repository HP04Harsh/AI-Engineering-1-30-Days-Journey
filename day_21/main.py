import json
import asyncio
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse
from agent import research_agent

app = FastAPI(title="Research AI Agent Product")

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "index.html")

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/research")
async def stream_research(topic: str):
    queue = asyncio.Queue()

    def progress_callback(event):
        queue.put_nowait(event)

    async def event_stream():
        # Agent ko background thread mein start karo
        task = asyncio.create_task(
            asyncio.to_thread(research_agent, topic, 5, progress_callback)
        )

        # Jab tak agent chal raha hai, queue se live events bhejte raho
        while not task.done() or not queue.empty():
            try:
                event = await asyncio.wait_for(queue.get(), timeout=0.5)
                yield f"data: {json.dumps(event)}\n\n"
            except asyncio.TimeoutError:
                continue

        # Final report bhejo
        try:
            report = await task
            yield f"data: {json.dumps({'type': 'complete', 'report': report})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)