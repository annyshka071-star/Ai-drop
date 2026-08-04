from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Category, Product, Supplier
from ..schemas import ProductCreate, ProductRead, ReviewCreate
router=APIRouter(prefix='/api', tags=['commerce'])
@router.get('/products', response_model=list[ProductRead])
def list_products(db:Session=Depends(get_db)): return db.query(Product).order_by(Product.ai_score.desc()).all()
@router.get('/products/{product_id}', response_model=ProductRead)
def get_product(product_id:int, db:Session=Depends(get_db)):
    product=db.get(Product, product_id)
    if not product: raise HTTPException(404,'Product not found')
    return product
@router.post('/products', response_model=ProductRead)
def create_product(payload:ProductCreate, db:Session=Depends(get_db)):
    product=Product(**payload.model_dump()); db.add(product); db.commit(); db.refresh(product); return product
@router.put('/products/{product_id}', response_model=ProductRead)
def update_product(product_id:int, payload:ProductCreate, db:Session=Depends(get_db)):
    product=db.get(Product, product_id)
    if not product: raise HTTPException(404,'Product not found')
    for key,value in payload.model_dump().items(): setattr(product,key,value)
    db.commit(); db.refresh(product); return product
@router.delete('/products/{product_id}')
def delete_product(product_id:int, db:Session=Depends(get_db)):
    product=db.get(Product, product_id)
    if not product: raise HTTPException(404,'Product not found')
    db.delete(product); db.commit(); return {'ok':True}
@router.get('/categories')
def categories(db:Session=Depends(get_db)): return db.query(Category).all()
@router.get('/suppliers')
def suppliers(db:Session=Depends(get_db)): return db.query(Supplier).all()
@router.post('/products/{product_id}/reviews')
def create_review(product_id:int, payload:ReviewCreate): return {'product_id':product_id,'rating':payload.rating,'comment':payload.comment}
