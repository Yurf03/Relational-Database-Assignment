from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean, select
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, sessionmaker, relationship

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

######################
# TABLES
######################

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(200), unique=True)
    
    orders: Mapped[list["Order"]] = relationship(back_populates="user")
    
class Product(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Integer, nullable=False)
    
    orders: Mapped["Order"] = relationship(back_populates="product")
    
class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer, nullable=False)
    
    user: Mapped["User"] = relationship(back_populates="orders")
    product: Mapped[list["Product"]] = relationship(back_populates="orders")

Base.metadata.create_all(engine)

##########################    
# DATA INSERTIONS
##########################

lino = User(name="Lino", email="lz@gmail.com")
daisy = User(name="Daisy", email="ds@gmail.com")

shoes = Product(name="Shoes", price=65)
pants = Product(name="Pants", price=28)
shirt = Product(name="Shirt", price=25)

first_order = Order(user=lino, product=shoes, quantity=1)
second_order = Order(user=daisy, product=pants, quantity=2)
third_order = Order(user=lino, product=shirt, quantity=3)
fourth_order = Order(user=daisy, product=shoes, quantity=4)

# session.add(lino)
# session.add(daisy)
# session.add(shoes)
# session.add(pants)
# session.add(shirt)
# session.add(first_order)
# session.add(second_order)
# session.add(third_order)
# session.add(fourth_order)
# session.commit()

#######################
# Queries 
#######################

def show_all_users():
    users = session.execute(select(User)).scalars().all()
    print("\nAll Users")
    for user in users:
        print(f"User ID: {user.id}, Name: {user.name}, Email: {user.email}")


def show_all_products():
    products = session.execute(select(Product)).scalars().all()
    print("\nAll Products")
    for product in products:
        print(f"Product: {product.name}, Price: ${product.price}")


def show_all_orders():
    orders = session.execute(select(Order)).scalars().all()
    print("\nAll Orders")
    for order in orders:
        print(
            f"Order ID: {order.id}, User: {order.user.name}, "
            f"Product: {order.product.name}, Quantity: {order.quantity}"
        )


def change_product_price(product_id, new_price):
    product = session.execute(select(Product).where(Product.id == product_id)).scalar_one_or_none()

    if product is None:
        print(f"Product ID {product_id} not found.")
        return

    product.price = new_price
    session.commit()
    print(f"Updated {product.name} price to ${product.price}.")


def remove_user(user_id):
    user = session.execute(select(User).where(User.id == user_id)).scalar_one_or_none()

    if user is None:
        print(f"User ID {user_id} not found.")
        return

    user_orders = session.execute(select(Order).where(Order.user_id == user_id)).scalars().all()

    for order in user_orders:
        session.delete(order)

    session.delete(user)
    session.commit()
    print(f"User {user.name} with ID {user_id} was deleted.")


#show_all_users()
#show_all_products()
#show_all_orders()
#change_product_price(product_id=1, new_price=70)
#remove_user(user_id=2)