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


@router.get("/warehouse/", response_model=None, tags=["Warehouse"])
def get_all_warehouse(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Warehouse)
        warehouse_list = query.all()

        # Serialize with relationships included
        result = []
        for db_warehouse in warehouse_list:
            item_dict = db_warehouse.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_staff_list = database.query(Staff).join(warehouses, Staff.id == warehouses.c["managers"]).filter(warehouses.c["warehouses"] == db_warehouse.id).all()
            item_dict['managers'] = []
            for related_staff_obj in related_staff_list:
                related_staff_dict = related_staff_obj.__dict__.copy()
                related_staff_dict.pop('_sa_instance_state', None)
                item_dict['managers'].append(related_staff_dict)
            related_product_list = database.query(Product).filter(Product.warehouse_id == db_warehouse.id).all()
            item_dict['products'] = []
            for related_product_obj in related_product_list:
                related_product_dict = related_product_obj.__dict__.copy()
                related_product_dict.pop('_sa_instance_state', None)
                item_dict['products'].append(related_product_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Warehouse).all()


@router.get("/warehouse/count/", response_model=None, tags=["Warehouse"])
def get_count_warehouse(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Warehouse entities"""
    count = database.query(Warehouse).count()
    return {"count": count}


@router.get("/warehouse/paginated/", response_model=None, tags=["Warehouse"])
def get_paginated_warehouse(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Warehouse entities"""
    total = database.query(Warehouse).count()
    warehouse_list = database.query(Warehouse).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": warehouse_list
        }

    result = []
    for db_warehouse in warehouse_list:
        related_staff_ids = database.query(warehouses.c["managers"]).filter(warehouses.c["warehouses"] == db_warehouse.id).all()
        products_ids = database.query(Product.id).filter(Product.warehouse_id == db_warehouse.id).all()
        item_data = {
            "warehouse": db_warehouse,
            "staff_ids": [x[0] for x in related_staff_ids],
            "products_ids": [x[0] for x in products_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/warehouse/search/", response_model=None, tags=["Warehouse"])
def search_warehouse(
    city: str = None,
    name: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Warehouse entities by attributes"""
    query = database.query(Warehouse)

    if city is not None:
        query = query.filter(Warehouse.city.ilike(f"%{city}%"))
    if name is not None:
        query = query.filter(Warehouse.name.ilike(f"%{name}%"))

    results = query.all()
    return results


@router.get("/warehouse/{warehouse_id}/", response_model=None, tags=["Warehouse"])
async def get_warehouse(warehouse_id: int, database: Session = Depends(get_db)) -> Warehouse:
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    related_staff_ids = database.query(warehouses.c["managers"]).filter(warehouses.c["warehouses"] == db_warehouse.id).all()
    products_ids = database.query(Product.id).filter(Product.warehouse_id == db_warehouse.id).all()
    response_data = {
        "warehouse": db_warehouse,
        "staff_ids": [x[0] for x in related_staff_ids],
        "products_ids": [x[0] for x in products_ids]}
    return response_data



@router.post("/warehouse/", response_model=None, tags=["Warehouse"])
async def create_warehouse(warehouse_data: WarehouseCreate, database: Session = Depends(get_db)) -> Warehouse:

    if warehouse_data.managers:
        for id in warehouse_data.managers:
            # Entity already validated before creation
            related_staff = database.query(Staff).filter(Staff.id == id).first()
            if not related_staff:
                raise HTTPException(status_code=404, detail=f"Staff with ID {id} not found")

    db_warehouse = Warehouse(
        city=warehouse_data.city,        name=warehouse_data.name        )

    database.add(db_warehouse)
    database.flush()
    database.refresh(db_warehouse)

    if warehouse_data.products:
        # Validate that all Product IDs exist
        for related_product_id in warehouse_data.products:
            related_product = database.query(Product).filter(Product.id == related_product_id).first()
            if not related_product:
                raise HTTPException(status_code=400, detail=f"Product with id {related_product_id} not found")

        # Update the related entities with the new foreign key
        database.query(Product).filter(Product.id.in_(warehouse_data.products)).update(
            {Product.warehouse_id: db_warehouse.id}, synchronize_session=False
        )
        database.flush()


    if warehouse_data.managers:
        for id in warehouse_data.managers:
            # Entity already validated before creation
            related_staff = database.query(Staff).filter(Staff.id == id).first()
            # Create the association
            association = warehouses.insert().values(warehouses=db_warehouse.id, managers=related_staff.id)
            database.execute(association)
            database.flush()


    related_staff_ids = database.query(warehouses.c["managers"]).filter(warehouses.c["warehouses"] == db_warehouse.id).all()
    products_ids = database.query(Product.id).filter(Product.warehouse_id == db_warehouse.id).all()
    response_data = {
        "warehouse": db_warehouse,
        "staff_ids": [x[0] for x in related_staff_ids],
        "products_ids": [x[0] for x in products_ids]    }
    database.commit()
    database.refresh(db_warehouse)
    return response_data


@router.post("/warehouse/bulk/", response_model=None, tags=["Warehouse"])
async def bulk_create_warehouse(items: list[WarehouseCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Warehouse entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['managers', 'products']):
        raise HTTPException(status_code=422, detail="Bulk creation of Warehouse with relationships is not supported; use POST /warehouse/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_warehouse = Warehouse(
                city=item_data.city,                name=item_data.name            )
            database.add(db_warehouse)
            database.flush()  # Get ID without committing
            created_items.append(db_warehouse.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Warehouse failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Warehouse entities"
    }


@router.delete("/warehouse/bulk/", response_model=None, tags=["Warehouse"])
async def bulk_delete_warehouse(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Warehouse entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Warehouse can violate required relationships and is not supported; use the individual DELETE /warehouse/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_warehouse = database.query(Warehouse).filter(Warehouse.id == item_id).first()
        if db_warehouse:
            conflict = warehouse_delete_conflict(db_warehouse)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Warehouse " + str(item_id) + ": " + conflict)
            database.delete(db_warehouse)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Warehouse entities"
    }

@router.put("/warehouse/{warehouse_id}/", response_model=None, tags=["Warehouse"])
async def update_warehouse(warehouse_id: int, warehouse_data: WarehouseCreate, database: Session = Depends(get_db)) -> Warehouse:
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    setattr(db_warehouse, 'city', warehouse_data.city)
    setattr(db_warehouse, 'name', warehouse_data.name)
    if warehouse_data.products is not None:
        requested_products = set(warehouse_data.products)
        current_products = {
            getattr(item, 'id')
            for item in database.query(Product).filter(Product.warehouse_id == db_warehouse.id).all()
        }
        products_to_detach = current_products - requested_products
        if products_to_detach:
            raise HTTPException(status_code=409, detail="Product " + ", ".join(str(item) for item in sorted(products_to_detach)) + " requires a warehouse: reassign it instead of removing it")
        products_to_attach = requested_products - current_products
        for related_product_id in products_to_attach:
            related_product = database.query(Product).filter(Product.id == related_product_id).first()
            if not related_product:
                raise HTTPException(status_code=400, detail="Product with id " + str(related_product_id) + " not found")
        if products_to_attach:
            database.query(Product).filter(Product.id.in_(products_to_attach)).update(
                {Product.warehouse_id: db_warehouse.id}, synchronize_session=False
            )
    if warehouse_data.managers is not None:
        existing_related_staff_ids = [assoc._mapping["managers"] for assoc in database.execute(
            warehouses.select().where(warehouses.c["warehouses"] == db_warehouse.id))]

        related_staffs_to_remove = set(existing_related_staff_ids) - set(warehouse_data.managers)
        for related_staff_id in related_staffs_to_remove:
            association = warehouses.delete().where(
                (warehouses.c["warehouses"] == db_warehouse.id) & (warehouses.c["managers"] == related_staff_id))
            database.execute(association)

        new_related_staff_ids = set(warehouse_data.managers) - set(existing_related_staff_ids)
        for related_staff_id in new_related_staff_ids:
            related_staff = database.query(Staff).filter(Staff.id == related_staff_id).first()
            if related_staff is None:
                raise HTTPException(status_code=404, detail="Staff with ID " + str(related_staff_id) + " not found")
            association = warehouses.insert().values(managers=related_staff.id, warehouses=db_warehouse.id)
            database.execute(association)
    database.commit()
    database.refresh(db_warehouse)

    related_staff_ids = database.query(warehouses.c["managers"]).filter(warehouses.c["warehouses"] == db_warehouse.id).all()
    products_ids = database.query(Product.id).filter(Product.warehouse_id == db_warehouse.id).all()
    response_data = {
        "warehouse": db_warehouse,
        "staff_ids": [x[0] for x in related_staff_ids],
        "products_ids": [x[0] for x in products_ids]    }
    return response_data


def warehouse_delete_conflict(db_warehouse, deleting=None, wholes=()):
    """Why this Warehouse cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_warehouse)
        deleting = [db_warehouse] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_products = db_warehouse.products
    for related in (list(related_products) if isinstance(related_products, list) else [item for item in [related_products] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "Product " + str(getattr(related, 'id')) + " requires at least 1 warehouse"
    return None


@router.delete("/warehouse/{warehouse_id}/", response_model=None, tags=["Warehouse"])
async def delete_warehouse(warehouse_id: int, database: Session = Depends(get_db)):
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    conflict = warehouse_delete_conflict(db_warehouse)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Warehouse " + str(warehouse_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_warehouse = {
        attr.key: getattr(db_warehouse, attr.key)
        for attr in db_warehouse.__mapper__.column_attrs
    }
    database.delete(db_warehouse)
    database.commit()
    return deleted_warehouse

@router.post("/warehouse/{warehouse_id}/managers/{staff_id}/", response_model=None, tags=["Warehouse Relationships"])
async def add_managers_to_warehouse(warehouse_id: int, staff_id: int, database: Session = Depends(get_db)):
    """Add a Staff to this Warehouse's managers relationship"""
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    related_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if related_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    # Check if relationship already exists
    existing = database.query(warehouses).filter(
        (warehouses.c["warehouses"] == warehouse_id) &
        (warehouses.c["managers"] == staff_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = warehouses.insert().values(warehouses=warehouse_id, managers=staff_id)
    database.execute(association)
    database.commit()

    return {"message": "Staff added to managers successfully"}


@router.delete("/warehouse/{warehouse_id}/managers/{staff_id}/", response_model=None, tags=["Warehouse Relationships"])
async def remove_managers_from_warehouse(warehouse_id: int, staff_id: int, database: Session = Depends(get_db)):
    """Remove a Staff from this Warehouse's managers relationship"""
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    # Check if relationship exists
    existing = database.query(warehouses).filter(
        (warehouses.c["warehouses"] == warehouse_id) &
        (warehouses.c["managers"] == staff_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = warehouses.delete().where(
        (warehouses.c["warehouses"] == warehouse_id) &
        (warehouses.c["managers"] == staff_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "Staff removed from managers successfully"}


@router.get("/warehouse/{warehouse_id}/managers/", response_model=None, tags=["Warehouse Relationships"])
async def get_managers_of_warehouse(warehouse_id: int, database: Session = Depends(get_db)):
    """Get all Staff entities related to this Warehouse through managers"""
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    related_staff_ids = database.query(warehouses.c["managers"]).filter(warehouses.c["warehouses"] == warehouse_id).all()
    related_staff_list = database.query(Staff).filter(Staff.id.in_([id[0] for id in related_staff_ids])).all()

    return {
        "warehouse_id": warehouse_id,
        "managers_count": len(related_staff_list),
        "managers": related_staff_list
    }


@router.get("/warehouse/{warehouse_id}/products/", response_model=None, tags=["Warehouse Relationships"])
async def get_products_of_warehouse(warehouse_id: int, database: Session = Depends(get_db)):
    """Get all Product entities related to this Warehouse through products"""
    db_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    products_list = database.query(Product).filter(Product.warehouse_id == warehouse_id).all()

    return {
        "warehouse_id": warehouse_id,
        "products_count": len(products_list),
        "products": products_list
    }


