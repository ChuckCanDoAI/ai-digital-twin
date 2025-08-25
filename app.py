from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import random
import uvicorn

app = FastAPI(title="Minimal AI Digital Twin Demo")

html = """
<!DOCTYPE html>
<html>
    <head>
        <title>AI Digital Twin Demo</title>
    </head>
    <body>
        <h1>AI Digital Twin Demo</h1>
        <button onclick="connectWS()">Connect WebSocket</button>
        <pre id="log"></pre>
        <script>
            function connectWS(){
                const ws = new WebSocket(`ws://${location.host}/ws`);
                ws.onmessage = (event) => {
                    const log = document.getElementById('log');
                    log.textContent += event.data + "\\n";
                }
            }
        </script>
    </body>
</html>
"""

@app.get("/")
def index():
    return HTMLResponse(html)

@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket):
    await ws.accept()
    while True:
        data = {"delta_cost_pct": round(random.uniform(-0.05, 0.15)*100,2),
                "delta_time_days": random.randint(-10,25)}
        await ws.send_json(data)

@app.get("/simulate")
def simulate():
    return {"message":"This is a minimal AI Digital Twin simulation endpoint."}

# Optional: Run locally
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
