from contextlib import asynccontextmanager
from starlette.applications import Starlette
from starlette.routing import Route
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse

@asynccontextmanager
async def lifespan(app):
    print("Starting up...")
    yield
    print("Shutting down...")


class Server(Starlette):
    def __init__(self):
        super().__init__(
            debug=True,
            routes=[
                Route('/hello', self.hello),
                Route('/health', lambda request: JSONResponse({'status': 'ok'}))
            ],
            middleware=[
                Middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])
            ],
            lifespan=lifespan
        )


    async def hello(self, request):
        return JSONResponse({'message': 'Hello, World!'})
    
def serve():
    import uvicorn
    app = Server()
    uvicorn.run(app, host='0.0.0.0', port=8000)