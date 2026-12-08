import enum
import os
# Both spellings are bound on purpose. Generated code uses the trailing-
# underscore aliases so a modelled class named List, Optional or DateTime
# cannot shadow them. The PLAIN names are imported too because this file is
# routinely edited afterwards by an LLM, which writes ordinary Python and has
# no reason to know about the aliasing convention; without the plain names
# such edits fail to import:
#
#     Mapped_[Optional[int]]        undefined name 'Optional'
#     mapped_column(DateTime())     undefined name 'DateTime'
#
# so every aliased name below is bound both ways.
from typing import List, Optional, List as List_, Optional as Optional_
from sqlalchemy import (
    create_engine, Enum, UniqueConstraint as _UniqueConstraint, event as _sa_event,
    Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, Interval,
    PickleType, String, Table, Text, Time,
    Column as Column_, ForeignKey as ForeignKey_, Table as Table_,
    Text as Text_, Boolean as Boolean_, String as String_, Date as Date_,
    Time as Time_, DateTime as DateTime_, Float as Float_, Integer as Integer_,
    Interval as Interval_, PickleType as PickleType_,
)
from sqlalchemy.orm import (
    column_property, DeclarativeBase, Mapped, Mapped as Mapped_, mapped_column,
    relationship
)
from datetime import datetime as dt_datetime, time as dt_time, date as dt_date, timedelta as dt_timedelta
from uuid import uuid4 as _uuid4


def _new_str_id() -> str:
    """Server-side surrogate for string primary keys named ``id``.

    A string PK has no autoincrement; without a default every INSERT dies
    on NOT NULL (the id is in nobody's hands: create schemas rightly
    exclude the server-owned ``id``, so the server must mint it).
    """
    return _uuid4().hex


def _configure_sqlite_engine(engine):
    """Enforce declared foreign keys on every SQLite connection."""
    if engine.dialect.name == "sqlite":
        @_sa_event.listens_for(engine, "connect")
        def _enable_foreign_keys(connection, _record):
            previous_autocommit = getattr(connection, "autocommit", None)
            if previous_autocommit is not None:
                connection.autocommit = True
            cursor = connection.cursor()
            try:
                cursor.execute("PRAGMA foreign_keys=ON")
            finally:
                cursor.close()
                if previous_autocommit is not None:
                    connection.autocommit = previous_autocommit


class Base(DeclarativeBase):
    pass

# Definitions of Enumerations
class MovementDirection(enum.Enum):
    IN = "IN"
    OUT = "OUT"

class MovementReason(enum.Enum):
    purchase = "purchase"
    sale = "sale"
    ret = "return"  # 'return' is a Python keyword; the stored VALUE is still "return"
    adjustment = "adjustment"

    @classmethod
    def _missing_(cls, value):
        # Accept the literal "return" even though the member is spelled `ret`.
        if isinstance(value, str) and value == "return":
            return cls.ret
        return None


# Tables definition for many-to-many relationships
products = Table_(
    "products",
    Base.metadata,
    Column_("managers", ForeignKey_("staff.id"), primary_key=True),
    Column_("products", ForeignKey_("product.id"), primary_key=True),
)
warehouses = Table_(
    "warehouses",
    Base.metadata,
    Column_("managers", ForeignKey_("staff.id"), primary_key=True),
    Column_("warehouses", ForeignKey_("warehouse.id"), primary_key=True),
)

# Tables definition
class Warehouse(Base):
    __tablename__ = "warehouse"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    city: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))

class Supplier(Base):
    __tablename__ = "supplier"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    email: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    country: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))

class StockMovement(Base):
    __tablename__ = "stockmovement"
    id: Mapped_[int] = mapped_column(primary_key=True)
    date: Mapped_[dt_datetime] = mapped_column(DateTime_)
    quantity: Mapped_[int] = mapped_column(Integer_)
    direction: Mapped_[MovementDirection] = mapped_column(Enum(MovementDirection))
    reason: Mapped_[MovementReason] = mapped_column(Enum(MovementReason, values_callable=lambda e: [m.value for m in e], native_enum=False))
    performedBy_id: Mapped_[int] = mapped_column(ForeignKey_("staff.id"))
    product_id: Mapped_[int] = mapped_column(ForeignKey_("product.id"))

class Staff(Base):
    __tablename__ = "staff"
    id: Mapped_[int] = mapped_column(primary_key=True)
    username: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    fullName: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    email: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    role: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))

class Product(Base):
    __tablename__ = "product"
    id: Mapped_[int] = mapped_column(primary_key=True)
    sku: Mapped_[str] = mapped_column(String_(255), unique=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    unitPrice: Mapped_[float] = mapped_column(Float_)
    quantityInStock: Mapped_[int] = mapped_column(Integer_)
    reorderLevel: Mapped_[int] = mapped_column(Integer_)
    supplier_id: Mapped_[int] = mapped_column(ForeignKey_("supplier.id"))
    warehouse_id: Mapped_[int] = mapped_column(ForeignKey_("warehouse.id"))


#--- Relationships of the warehouse table
Warehouse.managers: Mapped_[List_["Staff"]] = relationship("Staff", secondary=warehouses, back_populates="warehouses")
Warehouse.products: Mapped_[List_["Product"]] = relationship("Product", back_populates="warehouse", foreign_keys=[Product.warehouse_id])

#--- Relationships of the supplier table
Supplier.product: Mapped_[List_["Product"]] = relationship("Product", back_populates="supplier", foreign_keys=[Product.supplier_id])

#--- Relationships of the stockmovement table

StockMovement.performedBy: Mapped_["Staff"] = relationship("Staff", back_populates="performedMovements", uselist=False, foreign_keys=[StockMovement.performedBy_id])

StockMovement.product: Mapped_["Product"] = relationship("Product", back_populates="stockMovements", uselist=False, foreign_keys=[StockMovement.product_id])

#--- Relationships of the staff table
Staff.performedMovements: Mapped_[List_["StockMovement"]] = relationship("StockMovement", back_populates="performedBy", foreign_keys=[StockMovement.performedBy_id])
Staff.products: Mapped_[List_["Product"]] = relationship("Product", secondary=products, back_populates="managers")
Staff.warehouses: Mapped_[List_["Warehouse"]] = relationship("Warehouse", secondary=warehouses, back_populates="managers")

#--- Relationships of the product table
Product.managers: Mapped_[List_["Staff"]] = relationship("Staff", secondary=products, back_populates="products")
Product.stockMovements: Mapped_[List_["StockMovement"]] = relationship("StockMovement", back_populates="product", foreign_keys=[StockMovement.product_id])

Product.supplier: Mapped_["Supplier"] = relationship("Supplier", back_populates="product", uselist=False, foreign_keys=[Product.supplier_id])

Product.warehouse: Mapped_["Warehouse"] = relationship("Warehouse", back_populates="products", uselist=False, foreign_keys=[Product.warehouse_id])

# Database connection (override the default with the DATABASE_URL environment variable)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/Class_Diagram.db")  # SQLite connection
engine = create_engine(DATABASE_URL)
_configure_sqlite_engine(engine)

if __name__ == "__main__":
    # Create tables in the database only when this module is executed directly,
    # so importing it never touches the database as a side effect.
    if DATABASE_URL.startswith("sqlite"):
        os.makedirs("data", exist_ok=True)  # folder for the default SQLite database
    Base.metadata.create_all(engine, checkfirst=True)