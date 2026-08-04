from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth, orders, products
app=FastAPI(title='AuraDrop AI Marketplace API', version='1.0.0')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.include_router(auth.router); app.include_router(products.router); app.include_router(orders.router)
@app.get('/api/health')
def health(): return {'status':'ok','service':'AuraDrop AI'}
