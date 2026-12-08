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


@router.get("/supplier/", response_model=None, tags=["Supplier"])
def get_all_supplier(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Supplier)
        supplier_list = query.all()

        # Serialize with relationships included
        result = []
        for db_supplier in supplier_list:
            item_dict = db_supplier.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_product_list = database.query(Product).filter(Product.supplier_id == db_supplier.id).all()
            item_dict['product'] = []
            for related_product_obj in related_product_list:
                related_product_dict = related_product_obj.__dict__.copy()
                related_product_dict.pop('_sa_instance_state', None)
                item_dict['product'].append(related_product_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Supplier).all()


@router.get("/supplier/count/", response_model=None, tags=["Supplier"])
def get_count_supplier(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Supplier entities"""
    count = database.query(Supplier).count()
    return {"count": count}


@router.get("/supplier/paginated/", response_model=None, tags=["Supplier"])
def get_paginated_supplier(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Supplier entities"""
    total = database.query(Supplier).count()
    supplier_list = database.query(Supplier).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": supplier_list
        }

    result = []
    for db_supplier in supplier_list:
        product_ids = database.query(Product.id).filter(Product.supplier_id == db_supplier.id).all()
        item_data = {
            "supplier": db_supplier,
            "product_ids": [x[0] for x in product_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/supplier/search/", response_model=None, tags=["Supplier"])
def search_supplier(
    country: str = None,
    email: str = None,
    name: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Supplier entities by attributes"""
    query = database.query(Supplier)

    if country is not None:
        query = query.filter(Supplier.country.ilike(f"%{country}%"))
    if email is not None:
        query = query.filter(Supplier.email.ilike(f"%{email}%"))
    if name is not None:
        query = query.filter(Supplier.name.ilike(f"%{name}%"))

    results = query.all()
    return results


@router.get("/supplier/{supplier_id}/", response_model=None, tags=["Supplier"])
async def get_supplier(supplier_id: int, database: Session = Depends(get_db)) -> Supplier:
    db_supplier = database.query(Supplier).filter(Supplier.id == supplier_id).first()
    if db_supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    product_ids = database.query(Product.id).filter(Product.supplier_id == db_supplier.id).all()
    response_data = {
        "supplier": db_supplier,
        "product_ids": [x[0] for x in product_ids]}
    return response_data



@router.post("/supplier/", response_model=None, tags=["Supplier"])
async def create_supplier(supplier_data: SupplierCreate, database: Session = Depends(get_db)) -> Supplier:


    db_supplier = Supplier(
        country=supplier_data.country,        email=supplier_data.email,        name=supplier_data.name        )

    database.add(db_supplier)
    database.flush()
    database.refresh(db_supplier)

    if supplier_data.product:
        # Validate that all Product IDs exist
        for related_product_id in supplier_data.product:
            related_product = database.query(Product).filter(Product.id == related_product_id).first()
            if not related_product:
                raise HTTPException(status_code=400, detail=f"Product with id {related_product_id} not found")

        # Update the related entities with the new foreign key
        database.query(Product).filter(Product.id.in_(supplier_data.product)).update(
            {Product.supplier_id: db_supplier.id}, synchronize_session=False
        )
        database.flush()




    product_ids = database.query(Product.id).filter(Product.supplier_id == db_supplier.id).all()
    response_data = {
        "supplier": db_supplier,
        "product_ids": [x[0] for x in product_ids]    }
    database.commit()
    database.refresh(db_supplier)
    return response_data


@router.post("/supplier/bulk/", response_model=None, tags=["Supplier"])
async def bulk_create_supplier(items: list[SupplierCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Supplier entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['product']):
        raise HTTPException(status_code=422, detail="Bulk creation of Supplier with relationships is not supported; use POST /supplier/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_supplier = Supplier(
                country=item_data.country,                email=item_data.email,                name=item_data.name            )
            database.add(db_supplier)
            database.flush()  # Get ID without committing
            created_items.append(db_supplier.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Supplier failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Supplier entities"
    }


@router.delete("/supplier/bulk/", response_model=None, tags=["Supplier"])
async def bulk_delete_supplier(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Supplier entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Supplier can violate required relationships and is not supported; use the individual DELETE /supplier/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_supplier = database.query(Supplier).filter(Supplier.id == item_id).first()
        if db_supplier:
            conflict = supplier_delete_conflict(db_supplier)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Supplier " + str(item_id) + ": " + conflict)
            database.delete(db_supplier)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Supplier entities"
    }

@router.put("/supplier/{supplier_id}/", response_model=None, tags=["Supplier"])
async def update_supplier(supplier_id: int, supplier_data: SupplierCreate, database: Session = Depends(get_db)) -> Supplier:
    db_supplier = database.query(Supplier).filter(Supplier.id == supplier_id).first()
    if db_supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    setattr(db_supplier, 'country', supplier_data.country)
    setattr(db_supplier, 'email', supplier_data.email)
    setattr(db_supplier, 'name', supplier_data.name)
    if supplier_data.product is not None:
        requested_product = set(supplier_data.product)
        current_product = {
            getattr(item, 'id')
            for item in database.query(Product).filter(Product.supplier_id == db_supplier.id).all()
        }
        product_to_detach = current_product - requested_product
        if product_to_detach:
            raise HTTPException(status_code=409, detail="Product " + ", ".join(str(item) for item in sorted(product_to_detach)) + " requires a supplier: reassign it instead of removing it")
        product_to_attach = requested_product - current_product
        for related_product_id in product_to_attach:
            related_product = database.query(Product).filter(Product.id == related_product_id).first()
            if not related_product:
                raise HTTPException(status_code=400, detail="Product with id " + str(related_product_id) + " not found")
        if product_to_attach:
            database.query(Product).filter(Product.id.in_(product_to_attach)).update(
                {Product.supplier_id: db_supplier.id}, synchronize_session=False
            )
    database.commit()
    database.refresh(db_supplier)

    product_ids = database.query(Product.id).filter(Product.supplier_id == db_supplier.id).all()
    response_data = {
        "supplier": db_supplier,
        "product_ids": [x[0] for x in product_ids]    }
    return response_data


def supplier_delete_conflict(db_supplier, deleting=None, wholes=()):
    """Why this Supplier cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_supplier)
        deleting = [db_supplier] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_product = db_supplier.product
    for related in (list(related_product) if isinstance(related_product, list) else [item for item in [related_product] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "Product " + str(getattr(related, 'id')) + " requires at least 1 supplier"
    return None


@router.delete("/supplier/{supplier_id}/", response_model=None, tags=["Supplier"])
async def delete_supplier(supplier_id: int, database: Session = Depends(get_db)):
    db_supplier = database.query(Supplier).filter(Supplier.id == supplier_id).first()
    if db_supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    conflict = supplier_delete_conflict(db_supplier)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Supplier " + str(supplier_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_supplier = {
        attr.key: getattr(db_supplier, attr.key)
        for attr in db_supplier.__mapper__.column_attrs
    }
    database.delete(db_supplier)
    database.commit()
    return deleted_supplier


@router.get("/supplier/{supplier_id}/product/", response_model=None, tags=["Supplier Relationships"])
async def get_product_of_supplier(supplier_id: int, database: Session = Depends(get_db)):
    """Get all Product entities related to this Supplier through product"""
    db_supplier = database.query(Supplier).filter(Supplier.id == supplier_id).first()
    if db_supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    product_list = database.query(Product).filter(Product.supplier_id == supplier_id).all()

    return {
        "supplier_id": supplier_id,
        "product_count": len(product_list),
        "product": product_list
    }


