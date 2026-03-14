from fastapi import FastAPI, WebSocket
from backend.websocket_handler import handle_connection

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await handle_connection(websocket)