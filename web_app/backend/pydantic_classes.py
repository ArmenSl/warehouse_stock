from datetime import datetime, date, time
from typing import Any, List, Optional, Union, Set
from enum import Enum
from pydantic import BaseModel, field_validator


############################################
# Enumerations are defined here
############################################

class MovementDirection(Enum):
    IN = "IN"
    OUT = "OUT"

############################################
# Classes are defined here
############################################
class WarehouseCreate(BaseModel):
    city: str
    name: str
    products: Optional[List[int]] = None  # 1:N Relationship
    managers: Optional[List[int]] = None  # N:M Relationship (optional)

    @field_validator('city', 'name')
    @classmethod
    def validate_Warehouse_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class SupplierCreate(BaseModel):
    country: str
    email: str
    name: str
    product: Optional[List[int]] = None  # 1:N Relationship

    @field_validator('country', 'email', 'name')
    @classmethod
    def validate_Supplier_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class StockMovementCreate(BaseModel):
    date: datetime
    direction: MovementDirection
    quantity: int
    performedBy: int  # N:1 Relationship (mandatory)
    product: int  # N:1 Relationship (mandatory)


class StaffCreate(BaseModel):
    email: str
    fullName: str
    role: str
    username: str
    performedMovements: Optional[List[int]] = None  # 1:N Relationship
    products: Optional[List[int]] = None  # N:M Relationship (optional)
    warehouses: Optional[List[int]] = None  # N:M Relationship (optional)

    @field_validator('email', 'fullName', 'role', 'username')
    @classmethod
    def validate_Staff_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class ProductCreate(BaseModel):
    name: str
    quantityInStock: int
    reorderLevel: int
    sku: str
    unitPrice: float
    stockMovements: Optional[List[int]] = None  # 1:N Relationship
    supplier: int  # N:1 Relationship (mandatory)
    managers: Optional[List[int]] = None  # N:M Relationship (optional)
    warehouse: int  # N:1 Relationship (mandatory)

    @field_validator('name', 'sku')
    @classmethod
    def validate_Product_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


