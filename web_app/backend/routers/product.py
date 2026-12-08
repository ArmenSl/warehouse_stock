import logging
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy import inspect as sa_inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload
from pydantic_classes import *
from sql_alchemy import *
from database import get_db, integrity_error_detail
from bal_stdlib import *

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/product/", response_model=None, tags=["Product"])
def get_all_product(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Product)
        query = query.options(joinedload(Product.supplier))
        query = query.options(joinedload(Product.warehouse))
        product_list = query.all()

        # Serialize with relationships included
        result = []
        for db_product in product_list:
            item_dict = db_product.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)
            if db_product.supplier:
                related_obj = db_product.supplier
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['supplier'] = related_dict
            else:
                item_dict['supplier'] = None
            if db_product.warehouse:
                related_obj = db_product.warehouse
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['warehouse'] = related_dict
            else:
                item_dict['warehouse'] = None

            # Add many-to-many and one-to-many relationship objects (full details)
            related_staff_list = database.query(Staff).join(products, Staff.id == products.c["managers"]).filter(products.c["products"] == db_product.id).all()
            item_dict['managers'] = []
            for related_staff_obj in related_staff_list:
                related_staff_dict = related_staff_obj.__dict__.copy()
                related_staff_dict.pop('_sa_instance_state', None)
                item_dict['managers'].append(related_staff_dict)
            related_stockmovement_list = database.query(StockMovement).filter(StockMovement.product_id == db_product.id).all()
            item_dict['stockMovements'] = []
            for related_stockmovement_obj in related_stockmovement_list:
                related_stockmovement_dict = related_stockmovement_obj.__dict__.copy()
                related_stockmovement_dict.pop('_sa_instance_state', None)
                item_dict['stockMovements'].append(related_stockmovement_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Product).all()


@router.get("/product/count/", response_model=None, tags=["Product"])
def get_count_product(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Product entities"""
    count = database.query(Product).count()
    return {"count": count}


@router.get("/product/paginated/", response_model=None, tags=["Product"])
def get_paginated_product(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Product entities"""
    total = database.query(Product).count()
    product_list = database.query(Product).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": product_list
        }

    result = []
    for db_product in product_list:
        related_staff_ids = database.query(products.c["managers"]).filter(products.c["products"] == db_product.id).all()
        stockMovements_ids = database.query(StockMovement.id).filter(StockMovement.product_id == db_product.id).all()
        item_data = {
            "product": db_product,
            "staff_ids": [x[0] for x in related_staff_ids],
            "stockMovements_ids": [x[0] for x in stockMovements_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/product/search/", response_model=None, tags=["Product"])
def search_product(
    name: str = None,
    quantityInStock: int = None,
    reorderLevel: int = None,
    sku: str = None,
    unitPrice: float = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Product entities by attributes"""
    query = database.query(Product)

    if name is not None:
        query = query.filter(Product.name.ilike(f"%{name}%"))
    if quantityInStock is not None:
        query = query.filter(Product.quantityInStock == quantityInStock)
    if reorderLevel is not None:
        query = query.filter(Product.reorderLevel == reorderLevel)
    if sku is not None:
        query = query.filter(Product.sku.ilike(f"%{sku}%"))
    if unitPrice is not None:
        query = query.filter(Product.unitPrice == unitPrice)

    results = query.all()
    return results


@router.get("/product/low-stock", response_model=None, tags=["Product"])
def get_low_stock_product(database: Session = Depends(get_db)) -> list:
    """List products at or below their reorder level (quantityInStock <= reorderLevel)."""
    return database.query(Product).filter(Product.quantityInStock <= Product.reorderLevel).all()


@router.get("/product/{product_id}/", response_model=None, tags=["Product"])
async def get_product(product_id: int, database: Session = Depends(get_db)) -> Product:
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    related_staff_ids = database.query(products.c["managers"]).filter(products.c["products"] == db_product.id).all()
    stockMovements_ids = database.query(StockMovement.id).filter(StockMovement.product_id == db_product.id).all()
    response_data = {
        "product": db_product,
        "staff_ids": [x[0] for x in related_staff_ids],
        "stockMovements_ids": [x[0] for x in stockMovements_ids]}
    return response_data



@router.post("/product/", response_model=None, tags=["Product"])
async def create_product(product_data: ProductCreate, database: Session = Depends(get_db)) -> Product:

    if product_data.supplier is not None:
        related_supplier = database.query(Supplier).filter(Supplier.id == product_data.supplier).first()
        if not related_supplier:
            raise HTTPException(status_code=400, detail="Supplier not found")
    else:
        raise HTTPException(status_code=400, detail="Supplier ID is required")
    if product_data.warehouse is not None:
        related_warehouse = database.query(Warehouse).filter(Warehouse.id == product_data.warehouse).first()
        if not related_warehouse:
            raise HTTPException(status_code=400, detail="Warehouse not found")
    else:
        raise HTTPException(status_code=400, detail="Warehouse ID is required")
    if product_data.managers:
        for id in product_data.managers:
            # Entity already validated before creation
            related_staff = database.query(Staff).filter(Staff.id == id).first()
            if not related_staff:
                raise HTTPException(status_code=404, detail=f"Staff with ID {id} not found")

    db_product = Product(
        name=product_data.name,        quantityInStock=product_data.quantityInStock,        reorderLevel=product_data.reorderLevel,        sku=product_data.sku,        unitPrice=product_data.unitPrice,        supplier_id=product_data.supplier,        warehouse_id=product_data.warehouse        )

    database.add(db_product)
    database.flush()
    database.refresh(db_product)

    if product_data.stockMovements:
        # Validate that all StockMovement IDs exist
        for related_stockmovement_id in product_data.stockMovements:
            related_stockmovement = database.query(StockMovement).filter(StockMovement.id == related_stockmovement_id).first()
            if not related_stockmovement:
                raise HTTPException(status_code=400, detail=f"StockMovement with id {related_stockmovement_id} not found")

        # Update the related entities with the new foreign key
        database.query(StockMovement).filter(StockMovement.id.in_(product_data.stockMovements)).update(
            {StockMovement.product_id: db_product.id}, synchronize_session=False
        )
        database.flush()


    if product_data.managers:
        for id in product_data.managers:
            # Entity already validated before creation
            related_staff = database.query(Staff).filter(Staff.id == id).first()
            # Create the association
            association = products.insert().values(products=db_product.id, managers=related_staff.id)
            database.execute(association)
            database.flush()


    related_staff_ids = database.query(products.c["managers"]).filter(products.c["products"] == db_product.id).all()
    stockMovements_ids = database.query(StockMovement.id).filter(StockMovement.product_id == db_product.id).all()
    response_data = {
        "product": db_product,
        "staff_ids": [x[0] for x in related_staff_ids],
        "stockMovements_ids": [x[0] for x in stockMovements_ids]    }
    database.commit()
    database.refresh(db_product)
    return response_data


@router.post("/product/bulk/", response_model=None, tags=["Product"])
async def bulk_create_product(items: list[ProductCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Product entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['managers', 'stockMovements']):
        raise HTTPException(status_code=422, detail="Bulk creation of Product with relationships is not supported; use POST /product/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item
            if not item_data.supplier:
                raise ValueError("Supplier ID is required")
            if not item_data.warehouse:
                raise ValueError("Warehouse ID is required")

            db_product = Product(
                name=item_data.name,                quantityInStock=item_data.quantityInStock,                reorderLevel=item_data.reorderLevel,                sku=item_data.sku,                unitPrice=item_data.unitPrice,                supplier_id=item_data.supplier,                warehouse_id=item_data.warehouse            )
            database.add(db_product)
            database.flush()  # Get ID without committing
            created_items.append(db_product.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Product failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Product entities"
    }


@router.delete("/product/bulk/", response_model=None, tags=["Product"])
async def bulk_delete_product(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Product entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Product can violate required relationships and is not supported; use the individual DELETE /product/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_product = database.query(Product).filter(Product.id == item_id).first()
        if db_product:
            conflict = product_delete_conflict(db_product)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Product " + str(item_id) + ": " + conflict)
            database.delete(db_product)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Product entities"
    }

@router.put("/product/{product_id}/", response_model=None, tags=["Product"])
async def update_product(product_id: int, product_data: ProductCreate, database: Session = Depends(get_db)) -> Product:
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    setattr(db_product, 'name', product_data.name)
    setattr(db_product, 'quantityInStock', product_data.quantityInStock)
    setattr(db_product, 'reorderLevel', product_data.reorderLevel)
    setattr(db_product, 'sku', product_data.sku)
    setattr(db_product, 'unitPrice', product_data.unitPrice)
    if product_data.supplier is not None:
        related_supplier = database.query(Supplier).filter(Supplier.id == product_data.supplier).first()
        if not related_supplier:
            raise HTTPException(status_code=400, detail="Supplier not found")
        setattr(db_product, 'supplier_id', product_data.supplier)
    if product_data.warehouse is not None:
        related_warehouse = database.query(Warehouse).filter(Warehouse.id == product_data.warehouse).first()
        if not related_warehouse:
            raise HTTPException(status_code=400, detail="Warehouse not found")
        setattr(db_product, 'warehouse_id', product_data.warehouse)
    if product_data.stockMovements is not None:
        requested_stockMovements = set(product_data.stockMovements)
        current_stockMovements = {
            getattr(item, 'id')
            for item in database.query(StockMovement).filter(StockMovement.product_id == db_product.id).all()
        }
        stockMovements_to_detach = current_stockMovements - requested_stockMovements
        if stockMovements_to_detach:
            raise HTTPException(status_code=409, detail="StockMovement " + ", ".join(str(item) for item in sorted(stockMovements_to_detach)) + " requires a product: reassign it instead of removing it")
        stockMovements_to_attach = requested_stockMovements - current_stockMovements
        for related_stockmovement_id in stockMovements_to_attach:
            related_stockmovement = database.query(StockMovement).filter(StockMovement.id == related_stockmovement_id).first()
            if not related_stockmovement:
                raise HTTPException(status_code=400, detail="StockMovement with id " + str(related_stockmovement_id) + " not found")
        if stockMovements_to_attach:
            database.query(StockMovement).filter(StockMovement.id.in_(stockMovements_to_attach)).update(
                {StockMovement.product_id: db_product.id}, synchronize_session=False
            )
    if product_data.managers is not None:
        existing_related_staff_ids = [assoc._mapping["managers"] for assoc in database.execute(
            products.select().where(products.c["products"] == db_product.id))]

        related_staffs_to_remove = set(existing_related_staff_ids) - set(product_data.managers)
        for related_staff_id in related_staffs_to_remove:
            association = products.delete().where(
                (products.c["products"] == db_product.id) & (products.c["managers"] == related_staff_id))
            database.execute(association)

        new_related_staff_ids = set(product_data.managers) - set(existing_related_staff_ids)
        for related_staff_id in new_related_staff_ids:
            related_staff = database.query(Staff).filter(Staff.id == related_staff_id).first()
            if related_staff is None:
                raise HTTPException(status_code=404, detail="Staff with ID " + str(related_staff_id) + " not found")
            association = products.insert().values(managers=related_staff.id, products=db_product.id)
            database.execute(association)
    database.commit()
    database.refresh(db_product)

    related_staff_ids = database.query(products.c["managers"]).filter(products.c["products"] == db_product.id).all()
    stockMovements_ids = database.query(StockMovement.id).filter(StockMovement.product_id == db_product.id).all()
    response_data = {
        "product": db_product,
        "staff_ids": [x[0] for x in related_staff_ids],
        "stockMovements_ids": [x[0] for x in stockMovements_ids]    }
    return response_data


def product_delete_conflict(db_product, deleting=None, wholes=()):
    """Why this Product cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_product)
        deleting = [db_product] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_stockMovements = db_product.stockMovements
    for related in (list(related_stockMovements) if isinstance(related_stockMovements, list) else [item for item in [related_stockMovements] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "StockMovement " + str(getattr(related, 'id')) + " requires at least 1 product"
    return None


@router.delete("/product/{product_id}/", response_model=None, tags=["Product"])
async def delete_product(product_id: int, database: Session = Depends(get_db)):
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    conflict = product_delete_conflict(db_product)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Product " + str(product_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_product = {
        attr.key: getattr(db_product, attr.key)
        for attr in db_product.__mapper__.column_attrs
    }
    database.delete(db_product)
    database.commit()
    return deleted_product

@router.post("/product/{product_id}/managers/{staff_id}/", response_model=None, tags=["Product Relationships"])
async def add_managers_to_product(product_id: int, staff_id: int, database: Session = Depends(get_db)):
    """Add a Staff to this Product's managers relationship"""
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    related_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if related_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    # Check if relationship already exists
    existing = database.query(products).filter(
        (products.c["products"] == product_id) &
        (products.c["managers"] == staff_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = products.insert().values(products=product_id, managers=staff_id)
    database.execute(association)
    database.commit()

    return {"message": "Staff added to managers successfully"}


@router.delete("/product/{product_id}/managers/{staff_id}/", response_model=None, tags=["Product Relationships"])
async def remove_managers_from_product(product_id: int, staff_id: int, database: Session = Depends(get_db)):
    """Remove a Staff from this Product's managers relationship"""
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    # Check if relationship exists
    existing = database.query(products).filter(
        (products.c["products"] == product_id) &
        (products.c["managers"] == staff_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = products.delete().where(
        (products.c["products"] == product_id) &
        (products.c["managers"] == staff_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "Staff removed from managers successfully"}


@router.get("/product/{product_id}/managers/", response_model=None, tags=["Product Relationships"])
async def get_managers_of_product(product_id: int, database: Session = Depends(get_db)):
    """Get all Staff entities related to this Product through managers"""
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    related_staff_ids = database.query(products.c["managers"]).filter(products.c["products"] == product_id).all()
    related_staff_list = database.query(Staff).filter(Staff.id.in_([id[0] for id in related_staff_ids])).all()

    return {
        "product_id": product_id,
        "managers_count": len(related_staff_list),
        "managers": related_staff_list
    }


@router.get("/product/{product_id}/stockMovements/", response_model=None, tags=["Product Relationships"])
async def get_stockMovements_of_product(product_id: int, database: Session = Depends(get_db)):
    """Get all StockMovement entities related to this Product through stockMovements"""
    db_product = database.query(Product).filter(Product.id == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    stockMovements_list = database.query(StockMovement).filter(StockMovement.product_id == product_id).all()

    return {
        "product_id": product_id,
        "stockMovements_count": len(stockMovements_list),
        "stockMovements": stockMovements_list
    }


