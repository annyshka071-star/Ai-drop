from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base
class User(Base):
    __tablename__='users'; id:Mapped[int]=mapped_column(primary_key=True); email:Mapped[str]=mapped_column(String(255),unique=True,index=True); password_hash:Mapped[str]=mapped_column(String(255)); role:Mapped[str]=mapped_column(String(32),default='customer'); created_at:Mapped[str]=mapped_column(DateTime,server_default=func.now())
class Category(Base):
    __tablename__='categories'; id:Mapped[int]=mapped_column(primary_key=True); name:Mapped[str]=mapped_column(String(120),unique=True)
class Supplier(Base):
    __tablename__='suppliers'; id:Mapped[int]=mapped_column(primary_key=True); name:Mapped[str]=mapped_column(String(120)); integration:Mapped[str]=mapped_column(String(120)); products=relationship('Product',back_populates='supplier')
class Product(Base):
    __tablename__='products'; id:Mapped[int]=mapped_column(primary_key=True); title:Mapped[str]=mapped_column(String(255),index=True); description:Mapped[str]=mapped_column(Text); price:Mapped[float]=mapped_column(Float); supplier_price:Mapped[float]=mapped_column(Float); margin:Mapped[float]=mapped_column(Float); category:Mapped[str]=mapped_column(String(120)); image:Mapped[str]=mapped_column(String(500)); ai_score:Mapped[int]=mapped_column(Integer,index=True); stock:Mapped[int]=mapped_column(Integer); supplier_id:Mapped[int]=mapped_column(ForeignKey('suppliers.id')); created_at:Mapped[str]=mapped_column(DateTime,server_default=func.now()); supplier=relationship('Supplier',back_populates='products')
class Order(Base):
    __tablename__='orders'; id:Mapped[int]=mapped_column(primary_key=True); user_id:Mapped[int]=mapped_column(ForeignKey('users.id')); total:Mapped[float]=mapped_column(Float); profit:Mapped[float]=mapped_column(Float); status:Mapped[str]=mapped_column(String(40),default='pending'); created_at:Mapped[str]=mapped_column(DateTime,server_default=func.now())
class OrderItem(Base):
    __tablename__='order_items'; id:Mapped[int]=mapped_column(primary_key=True); order_id:Mapped[int]=mapped_column(ForeignKey('orders.id')); product_id:Mapped[int]=mapped_column(ForeignKey('products.id')); quantity:Mapped[int]=mapped_column(Integer); unit_price:Mapped[float]=mapped_column(Float)
class Review(Base):
    __tablename__='reviews'; id:Mapped[int]=mapped_column(primary_key=True); product_id:Mapped[int]=mapped_column(ForeignKey('products.id')); user_id:Mapped[int]=mapped_column(ForeignKey('users.id')); rating:Mapped[int]=mapped_column(Integer); comment:Mapped[str]=mapped_column(Text)
class Wishlist(Base):
    __tablename__='wishlist'; id:Mapped[int]=mapped_column(primary_key=True); user_id:Mapped[int]=mapped_column(ForeignKey('users.id')); product_id:Mapped[int]=mapped_column(ForeignKey('products.id'))
class Payment(Base):
    __tablename__='payments'; id:Mapped[int]=mapped_column(primary_key=True); order_id:Mapped[int]=mapped_column(ForeignKey('orders.id')); amount:Mapped[float]=mapped_column(Float); status:Mapped[str]=mapped_column(String(40)); provider_ref:Mapped[str]=mapped_column(String(255))
class Analytics(Base):
    __tablename__='analytics'; id:Mapped[int]=mapped_column(primary_key=True); event:Mapped[str]=mapped_column(String(120)); value:Mapped[float]=mapped_column(Float,default=0); created_at:Mapped[str]=mapped_column(DateTime,server_default=func.now())
