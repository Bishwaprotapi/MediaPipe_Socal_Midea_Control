import asyncio
import websockets

clients = set()

async def handler(websocket):
    clients.add(websocket)
    try:
        async for _ in websocket:
            pass
    finally:
        clients.remove(websocket)

async def broadcast(message):
    for client in clients:
        await client.send(message)

async def start_server():
    server = await websockets.serve(handler, "localhost", 8765)
    print("WebSocket running on ws://localhost:8765")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(start_server())