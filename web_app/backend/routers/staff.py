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


@router.get("/staff/", response_model=None, tags=["Staff"])
def get_all_staff(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Staff)
        staff_list = query.all()

        # Serialize with relationships included
        result = []
        for db_staff in staff_list:
            item_dict = db_staff.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_product_list = database.query(Product).join(products, Product.id == products.c["products"]).filter(products.c["managers"] == db_staff.id).all()
            item_dict['products'] = []
            for related_product_obj in related_product_list:
                related_product_dict = related_product_obj.__dict__.copy()
                related_product_dict.pop('_sa_instance_state', None)
                item_dict['products'].append(related_product_dict)
            related_warehouse_list = database.query(Warehouse).join(warehouses, Warehouse.id == warehouses.c["warehouses"]).filter(warehouses.c["managers"] == db_staff.id).all()
            item_dict['warehouses'] = []
            for related_warehouse_obj in related_warehouse_list:
                related_warehouse_dict = related_warehouse_obj.__dict__.copy()
                related_warehouse_dict.pop('_sa_instance_state', None)
                item_dict['warehouses'].append(related_warehouse_dict)
            related_stockmovement_list = database.query(StockMovement).filter(StockMovement.performedBy_id == db_staff.id).all()
            item_dict['performedMovements'] = []
            for related_stockmovement_obj in related_stockmovement_list:
                related_stockmovement_dict = related_stockmovement_obj.__dict__.copy()
                related_stockmovement_dict.pop('_sa_instance_state', None)
                item_dict['performedMovements'].append(related_stockmovement_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Staff).all()


@router.get("/staff/count/", response_model=None, tags=["Staff"])
def get_count_staff(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Staff entities"""
    count = database.query(Staff).count()
    return {"count": count}


@router.get("/staff/paginated/", response_model=None, tags=["Staff"])
def get_paginated_staff(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Staff entities"""
    total = database.query(Staff).count()
    staff_list = database.query(Staff).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": staff_list
        }

    result = []
    for db_staff in staff_list:
        related_product_ids = database.query(products.c["products"]).filter(products.c["managers"] == db_staff.id).all()
        related_warehouse_ids = database.query(warehouses.c["warehouses"]).filter(warehouses.c["managers"] == db_staff.id).all()
        performedMovements_ids = database.query(StockMovement.id).filter(StockMovement.performedBy_id == db_staff.id).all()
        item_data = {
            "staff": db_staff,
            "product_ids": [x[0] for x in related_product_ids],
            "warehouse_ids": [x[0] for x in related_warehouse_ids],
            "performedMovements_ids": [x[0] for x in performedMovements_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/staff/search/", response_model=None, tags=["Staff"])
def search_staff(
    email: str = None,
    fullName: str = None,
    role: str = None,
    username: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Staff entities by attributes"""
    query = database.query(Staff)

    if email is not None:
        query = query.filter(Staff.email.ilike(f"%{email}%"))
    if fullName is not None:
        query = query.filter(Staff.fullName.ilike(f"%{fullName}%"))
    if role is not None:
        query = query.filter(Staff.role.ilike(f"%{role}%"))
    if username is not None:
        query = query.filter(Staff.username.ilike(f"%{username}%"))

    results = query.all()
    return results


@router.get("/staff/{staff_id}/", response_model=None, tags=["Staff"])
async def get_staff(staff_id: int, database: Session = Depends(get_db)) -> Staff:
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    related_product_ids = database.query(products.c["products"]).filter(products.c["managers"] == db_staff.id).all()
    related_warehouse_ids = database.query(warehouses.c["warehouses"]).filter(warehouses.c["managers"] == db_staff.id).all()
    performedMovements_ids = database.query(StockMovement.id).filter(StockMovement.performedBy_id == db_staff.id).all()
    response_data = {
        "staff": db_staff,
        "product_ids": [x[0] for x in related_product_ids],
        "warehouse_ids": [x[0] for x in related_warehouse_ids],
        "performedMovements_ids": [x[0] for x in performedMovements_ids]}
    return response_data



@router.post("/staff/", response_model=None, tags=["Staff"])
async def create_staff(staff_data: StaffCreate, database: Session = Depends(get_db)) -> Staff:

    if staff_data.products:
        for id in staff_data.products:
            # Entity already validated before creation
            related_product = database.query(Product).filter(Product.id == id).first()
            if not related_product:
                raise HTTPException(status_code=404, detail=f"Product with ID {id} not found")
    if staff_data.warehouses:
        for id in staff_data.warehouses:
            # Entity already validated before creation
            related_warehouse = database.query(Warehouse).filter(Warehouse.id == id).first()
            if not related_warehouse:
                raise HTTPException(status_code=404, detail=f"Warehouse with ID {id} not found")

    db_staff = Staff(
        email=staff_data.email,        fullName=staff_data.fullName,        role=staff_data.role,        username=staff_data.username        )

    database.add(db_staff)
    database.flush()
    database.refresh(db_staff)

    if staff_data.performedMovements:
        # Validate that all StockMovement IDs exist
        for related_stockmovement_id in staff_data.performedMovements:
            related_stockmovement = database.query(StockMovement).filter(StockMovement.id == related_stockmovement_id).first()
            if not related_stockmovement:
                raise HTTPException(status_code=400, detail=f"StockMovement with id {related_stockmovement_id} not found")

        # Update the related entities with the new foreign key
        database.query(StockMovement).filter(StockMovement.id.in_(staff_data.performedMovements)).update(
            {StockMovement.performedBy_id: db_staff.id}, synchronize_session=False
        )
        database.flush()


    if staff_data.products:
        for id in staff_data.products:
            # Entity already validated before creation
            related_product = database.query(Product).filter(Product.id == id).first()
            # Create the association
            association = products.insert().values(managers=db_staff.id, products=related_product.id)
            database.execute(association)
            database.flush()
    if staff_data.warehouses:
        for id in staff_data.warehouses:
            # Entity already validated before creation
            related_warehouse = database.query(Warehouse).filter(Warehouse.id == id).first()
            # Create the association
            association = warehouses.insert().values(managers=db_staff.id, warehouses=related_warehouse.id)
            database.execute(association)
            database.flush()


    related_product_ids = database.query(products.c["products"]).filter(products.c["managers"] == db_staff.id).all()
    related_warehouse_ids = database.query(warehouses.c["warehouses"]).filter(warehouses.c["managers"] == db_staff.id).all()
    performedMovements_ids = database.query(StockMovement.id).filter(StockMovement.performedBy_id == db_staff.id).all()
    response_data = {
        "staff": db_staff,
        "product_ids": [x[0] for x in related_product_ids],
        "warehouse_ids": [x[0] for x in related_warehouse_ids],
        "performedMovements_ids": [x[0] for x in performedMovements_ids]    }
    database.commit()
    database.refresh(db_staff)
    return response_data


@router.post("/staff/bulk/", response_model=None, tags=["Staff"])
async def bulk_create_staff(items: list[StaffCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Staff entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['products', 'warehouses', 'performedMovements']):
        raise HTTPException(status_code=422, detail="Bulk creation of Staff with relationships is not supported; use POST /staff/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_staff = Staff(
                email=item_data.email,                fullName=item_data.fullName,                role=item_data.role,                username=item_data.username            )
            database.add(db_staff)
            database.flush()  # Get ID without committing
            created_items.append(db_staff.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Staff failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Staff entities"
    }


@router.delete("/staff/bulk/", response_model=None, tags=["Staff"])
async def bulk_delete_staff(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Staff entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Staff can violate required relationships and is not supported; use the individual DELETE /staff/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_staff = database.query(Staff).filter(Staff.id == item_id).first()
        if db_staff:
            conflict = staff_delete_conflict(db_staff)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Staff " + str(item_id) + ": " + conflict)
            database.delete(db_staff)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Staff entities"
    }

@router.put("/staff/{staff_id}/", response_model=None, tags=["Staff"])
async def update_staff(staff_id: int, staff_data: StaffCreate, database: Session = Depends(get_db)) -> Staff:
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    setattr(db_staff, 'email', staff_data.email)
    setattr(db_staff, 'fullName', staff_data.fullName)
    setattr(db_staff, 'role', staff_data.role)
    setattr(db_staff, 'username', staff_data.username)
    if staff_data.performedMovements is not None:
        requested_performedMovements = set(staff_data.performedMovements)
        current_performedMovements = {
            getattr(item, 'id')
            for item in database.query(StockMovement).filter(StockMovement.performedBy_id == db_staff.id).all()
        }
        performedMovements_to_detach = current_performedMovements - requested_performedMovements
        if performedMovements_to_detach:
            raise HTTPException(status_code=409, detail="StockMovement " + ", ".join(str(item) for item in sorted(performedMovements_to_detach)) + " requires a performedBy: reassign it instead of removing it")
        performedMovements_to_attach = requested_performedMovements - current_performedMovements
        for related_stockmovement_id in performedMovements_to_attach:
            related_stockmovement = database.query(StockMovement).filter(StockMovement.id == related_stockmovement_id).first()
            if not related_stockmovement:
                raise HTTPException(status_code=400, detail="StockMovement with id " + str(related_stockmovement_id) + " not found")
        if performedMovements_to_attach:
            database.query(StockMovement).filter(StockMovement.id.in_(performedMovements_to_attach)).update(
                {StockMovement.performedBy_id: db_staff.id}, synchronize_session=False
            )
    if staff_data.products is not None:
        existing_related_product_ids = [assoc._mapping["products"] for assoc in database.execute(
            products.select().where(products.c["managers"] == db_staff.id))]

        related_products_to_remove = set(existing_related_product_ids) - set(staff_data.products)
        for related_product_id in related_products_to_remove:
            association = products.delete().where(
                (products.c["managers"] == db_staff.id) & (products.c["products"] == related_product_id))
            database.execute(association)

        new_related_product_ids = set(staff_data.products) - set(existing_related_product_ids)
        for related_product_id in new_related_product_ids:
            related_product = database.query(Product).filter(Product.id == related_product_id).first()
            if related_product is None:
                raise HTTPException(status_code=404, detail="Product with ID " + str(related_product_id) + " not found")
            association = products.insert().values(products=related_product.id, managers=db_staff.id)
            database.execute(association)
    if staff_data.warehouses is not None:
        existing_related_warehouse_ids = [assoc._mapping["warehouses"] for assoc in database.execute(
            warehouses.select().where(warehouses.c["managers"] == db_staff.id))]

        related_warehouses_to_remove = set(existing_related_warehouse_ids) - set(staff_data.warehouses)
        for related_warehouse_id in related_warehouses_to_remove:
            association = warehouses.delete().where(
                (warehouses.c["managers"] == db_staff.id) & (warehouses.c["warehouses"] == related_warehouse_id))
            database.execute(association)

        new_related_warehouse_ids = set(staff_data.warehouses) - set(existing_related_warehouse_ids)
        for related_warehouse_id in new_related_warehouse_ids:
            related_warehouse = database.query(Warehouse).filter(Warehouse.id == related_warehouse_id).first()
            if related_warehouse is None:
                raise HTTPException(status_code=404, detail="Warehouse with ID " + str(related_warehouse_id) + " not found")
            association = warehouses.insert().values(warehouses=related_warehouse.id, managers=db_staff.id)
            database.execute(association)
    database.commit()
    database.refresh(db_staff)

    related_product_ids = database.query(products.c["products"]).filter(products.c["managers"] == db_staff.id).all()
    related_warehouse_ids = database.query(warehouses.c["warehouses"]).filter(warehouses.c["managers"] == db_staff.id).all()
    performedMovements_ids = database.query(StockMovement.id).filter(StockMovement.performedBy_id == db_staff.id).all()
    response_data = {
        "staff": db_staff,
        "product_ids": [x[0] for x in related_product_ids],
        "warehouse_ids": [x[0] for x in related_warehouse_ids],
        "performedMovements_ids": [x[0] for x in performedMovements_ids]    }
    return response_data


def staff_delete_conflict(db_staff, deleting=None, wholes=()):
    """Why this Staff cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_staff)
        deleting = [db_staff] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_performedMovements = db_staff.performedMovements
    for related in (list(related_performedMovements) if isinstance(related_performedMovements, list) else [item for item in [related_performedMovements] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "StockMovement " + str(getattr(related, 'id')) + " requires at least 1 performedBy"
    return None


@router.delete("/staff/{staff_id}/", response_model=None, tags=["Staff"])
async def delete_staff(staff_id: int, database: Session = Depends(get_db)):
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")
    conflict = staff_delete_conflict(db_staff)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Staff " + str(staff_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_staff = {
        attr.key: getattr(db_staff, attr.key)
        for attr in db_staff.__mapper__.column_attrs
    }
    database.delete(db_staff)
    database.commit()
    return deleted_staff

@router.post("/staff/{staff_id}/products/{product_id}/", response_model=None, tags=["Staff Relationships"])
async def add_products_to_staff(staff_id: int, product_id: int, database: Session = Depends(get_db)):
    """Add a Product to this Staff's products relationship"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    related_product = database.query(Product).filter(Product.id == product_id).first()
    if related_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    # Check if relationship already exists
    existing = database.query(products).filter(
        (products.c["managers"] == staff_id) &
        (products.c["products"] == product_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = products.insert().values(managers=staff_id, products=product_id)
    database.execute(association)
    database.commit()

    return {"message": "Product added to products successfully"}


@router.delete("/staff/{staff_id}/products/{product_id}/", response_model=None, tags=["Staff Relationships"])
async def remove_products_from_staff(staff_id: int, product_id: int, database: Session = Depends(get_db)):
    """Remove a Product from this Staff's products relationship"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    # Check if relationship exists
    existing = database.query(products).filter(
        (products.c["managers"] == staff_id) &
        (products.c["products"] == product_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = products.delete().where(
        (products.c["managers"] == staff_id) &
        (products.c["products"] == product_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "Product removed from products successfully"}


@router.get("/staff/{staff_id}/products/", response_model=None, tags=["Staff Relationships"])
async def get_products_of_staff(staff_id: int, database: Session = Depends(get_db)):
    """Get all Product entities related to this Staff through products"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    related_product_ids = database.query(products.c["products"]).filter(products.c["managers"] == staff_id).all()
    related_product_list = database.query(Product).filter(Product.id.in_([id[0] for id in related_product_ids])).all()

    return {
        "staff_id": staff_id,
        "products_count": len(related_product_list),
        "products": related_product_list
    }

@router.post("/staff/{staff_id}/warehouses/{warehouse_id}/", response_model=None, tags=["Staff Relationships"])
async def add_warehouses_to_staff(staff_id: int, warehouse_id: int, database: Session = Depends(get_db)):
    """Add a Warehouse to this Staff's warehouses relationship"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    related_warehouse = database.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if related_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    # Check if relationship already exists
    existing = database.query(warehouses).filter(
        (warehouses.c["managers"] == staff_id) &
        (warehouses.c["warehouses"] == warehouse_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = warehouses.insert().values(managers=staff_id, warehouses=warehouse_id)
    database.execute(association)
    database.commit()

    return {"message": "Warehouse added to warehouses successfully"}


@router.delete("/staff/{staff_id}/warehouses/{warehouse_id}/", response_model=None, tags=["Staff Relationships"])
async def remove_warehouses_from_staff(staff_id: int, warehouse_id: int, database: Session = Depends(get_db)):
    """Remove a Warehouse from this Staff's warehouses relationship"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    # Check if relationship exists
    existing = database.query(warehouses).filter(
        (warehouses.c["managers"] == staff_id) &
        (warehouses.c["warehouses"] == warehouse_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = warehouses.delete().where(
        (warehouses.c["managers"] == staff_id) &
        (warehouses.c["warehouses"] == warehouse_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "Warehouse removed from warehouses successfully"}


@router.get("/staff/{staff_id}/warehouses/", response_model=None, tags=["Staff Relationships"])
async def get_warehouses_of_staff(staff_id: int, database: Session = Depends(get_db)):
    """Get all Warehouse entities related to this Staff through warehouses"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    related_warehouse_ids = database.query(warehouses.c["warehouses"]).filter(warehouses.c["managers"] == staff_id).all()
    related_warehouse_list = database.query(Warehouse).filter(Warehouse.id.in_([id[0] for id in related_warehouse_ids])).all()

    return {
        "staff_id": staff_id,
        "warehouses_count": len(related_warehouse_list),
        "warehouses": related_warehouse_list
    }


@router.get("/staff/{staff_id}/performedMovements/", response_model=None, tags=["Staff Relationships"])
async def get_performedMovements_of_staff(staff_id: int, database: Session = Depends(get_db)):
    """Get all StockMovement entities related to this Staff through performedMovements"""
    db_staff = database.query(Staff).filter(Staff.id == staff_id).first()
    if db_staff is None:
        raise HTTPException(status_code=404, detail="Staff not found")

    performedMovements_list = database.query(StockMovement).filter(StockMovement.performedBy_id == staff_id).all()

    return {
        "staff_id": staff_id,
        "performedMovements_count": len(performedMovements_list),
        "performedMovements": performedMovements_list
    }


