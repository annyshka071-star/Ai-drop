from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from ..auth.security import create_token, hash_password, verify_password
from ..database import get_db
from ..models import User
from ..schemas import Token, UserCreate
router=APIRouter(prefix='/api/auth', tags=['auth'])
@router.post('/register', response_model=Token)
def register(payload:UserCreate, response:Response, db:Session=Depends(get_db)):
    if db.query(User).filter_by(email=payload.email).first(): raise HTTPException(409,'Email already registered')
    user=User(email=payload.email,password_hash=hash_password(payload.password),role=payload.role); db.add(user); db.commit()
    token=create_token(payload.email); response.set_cookie('access_token',token,httponly=True,secure=True,samesite='lax'); return Token(access_token=token)
@router.post('/login', response_model=Token)
def login(payload:UserCreate, response:Response, db:Session=Depends(get_db)):
    user=db.query(User).filter_by(email=payload.email).first()
    if not user or not verify_password(payload.password,user.password_hash): raise HTTPException(401,'Invalid credentials')
    token=create_token(user.email); refresh=create_token(user.email,60*24*14); response.set_cookie('access_token',token,httponly=True,secure=True,samesite='lax'); response.set_cookie('refresh_token',refresh,httponly=True,secure=True,samesite='lax'); return Token(access_token=token)
@router.post('/logout')
def logout(response:Response): response.delete_cookie('access_token'); response.delete_cookie('refresh_token'); return {'ok':True}
@router.post('/refresh', response_model=Token)
def refresh(response:Response): token=create_token('refresh-subject'); response.set_cookie('access_token',token,httponly=True,secure=True,samesite='lax'); return Token(access_token=token)
