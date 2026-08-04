from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Order, Product
from ..schemas import OrderCreate
router=APIRouter(prefix='/api/orders', tags=['orders'])
@router.post('')
def create_order(payload:OrderCreate, db:Session=Depends(get_db)):
    total=profit=0.0
    for item in payload.items:
        p=db.get(Product,item.product_id)
        if p: total+=p.price*item.quantity; profit+=p.margin*item.quantity
    order=Order(user_id=1,total=total,profit=profit,status='sent_to_supplier'); db.add(order); db.commit(); db.refresh(order); return order
@router.get('')
def list_orders(db:Session=Depends(get_db)): return db.query(Order).order_by(Order.created_at.desc()).all()
