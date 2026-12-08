import logging
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy import inspect as sa_inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload
from pydantic_classes import *
from sql_alchemy import *
from sql_alchemy import MovementReason, MovementDirection
from database import get_db, integrity_error_detail
from bal_stdlib import *

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/stockmovement/", response_model=None, tags=["StockMovement"])
def get_all_stockmovement(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(StockMovement)
        query = query.options(joinedload(StockMovement.performedBy))
        query = query.options(joinedload(StockMovement.product))
        stockmovement_list = query.all()

        # Serialize with relationships included
        result = []
        for db_stockmovement in stockmovement_list:
            item_dict = db_stockmovement.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)
            if db_stockmovement.performedBy:
                related_obj = db_stockmovement.performedBy
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['performedBy'] = related_dict
            else:
                item_dict['performedBy'] = None
            if db_stockmovement.product:
                related_obj = db_stockmovement.product
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['product'] = related_dict
            else:
                item_dict['product'] = None


            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(StockMovement).all()


@router.get("/stockmovement/count/", response_model=None, tags=["StockMovement"])
def get_count_stockmovement(database: Session = Depends(get_db)) -> dict:
    """Get the total count of StockMovement entities"""
    count = database.query(StockMovement).count()
    return {"count": count}


@router.get("/stockmovement/paginated/", response_model=None, tags=["StockMovement"])
def get_paginated_stockmovement(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of StockMovement entities"""
    total = database.query(StockMovement).count()
    stockmovement_list = database.query(StockMovement).offset(skip).limit(limit).all()
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": stockmovement_list
    }
@router.get("/stockmovement/search/", response_model=None, tags=["StockMovement"])
def search_stockmovement(
    quantity: int = None,
    reason: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search StockMovement entities by attributes"""
    query = database.query(StockMovement)

    if quantity is not None:
        query = query.filter(StockMovement.quantity == quantity)

    if reason:
        try:
            reason_value = MovementReason(reason).value
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid reason; must be one of: purchase, sale, return, adjustment")
        query = query.filter(StockMovement.reason == MovementReason(reason))

    results = query.all()
    return results


@router.get("/stockmovement/{stockmovement_id}/", response_model=None, tags=["StockMovement"])
async def get_stockmovement(stockmovement_id: int, database: Session = Depends(get_db)) -> StockMovement:
    db_stockmovement = database.query(StockMovement).filter(StockMovement.id == stockmovement_id).first()
    if db_stockmovement is None:
        raise HTTPException(status_code=404, detail="StockMovement not found")

    response_data = {
        "stockmovement": db_stockmovement,
}
    return response_data



@router.post("/stockmovement/", response_model=None, tags=["StockMovement"])
async def create_stockmovement(stockmovement_data: StockMovementCreate, database: Session = Depends(get_db)) -> StockMovement:

    if stockmovement_data.performedBy is not None:
        related_performedBy = database.query(Staff).filter(Staff.id == stockmovement_data.performedBy).first()
        if not related_performedBy:
            raise HTTPException(status_code=400, detail="Staff not found")
    else:
        raise HTTPException(status_code=400, detail="Staff ID is required")
    if stockmovement_data.product is not None:
        related_product = database.query(Product).filter(Product.id == stockmovement_data.product).first()
        if not related_product:
            raise HTTPException(status_code=400, detail="Product not found")
    else:
        raise HTTPException(status_code=400, detail="Product ID is required")

    db_stockmovement = StockMovement(
        date=stockmovement_data.date,
        direction=stockmovement_data.direction.name,
        quantity=stockmovement_data.quantity,
        reason=stockmovement_data.reason.value if stockmovement_data.reason is not None else None,
        performedBy_id=stockmovement_data.performedBy,
        product_id=stockmovement_data.product,
    )

    database.add(db_stockmovement)
    database.flush()
    database.refresh(db_stockmovement)





    database.commit()
    database.refresh(db_stockmovement)
    return db_stockmovement


@router.post("/stockmovement/bulk/", response_model=None, tags=["StockMovement"])
async def bulk_create_stockmovement(items: list[StockMovementCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple StockMovement entities at once"""
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item
            if not item_data.performedBy:
                raise ValueError("Staff ID is required")
            if not item_data.product:
                raise ValueError("Product ID is required")

            db_stockmovement = StockMovement(
                date=item_data.date,
                direction=item_data.direction.name,
                quantity=item_data.quantity,
                reason=item_data.reason.value if item_data.reason is not None else None,
                performedBy_id=item_data.performedBy,
                product_id=item_data.product,
            )
            database.add(db_stockmovement)
            database.flush()  # Get ID without committing
            created_items.append(db_stockmovement.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of StockMovement failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} StockMovement entities"
    }


@router.delete("/stockmovement/bulk/", response_model=None, tags=["StockMovement"])
async def bulk_delete_stockmovement(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple StockMovement entities at once"""
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_stockmovement = database.query(StockMovement).filter(StockMovement.id == item_id).first()
        if db_stockmovement:
            conflict = stockmovement_delete_conflict(db_stockmovement)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete StockMovement " + str(item_id) + ": " + conflict)
            database.delete(db_stockmovement)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} StockMovement entities"
    }

@router.put("/stockmovement/{stockmovement_id}/", response_model=None, tags=["StockMovement"])
async def update_stockmovement(stockmovement_id: int, stockmovement_data: StockMovementCreate, database: Session = Depends(get_db)) -> StockMovement:
    db_stockmovement = database.query(StockMovement).filter(StockMovement.id == stockmovement_id).first()
    if db_stockmovement is None:
        raise HTTPException(status_code=404, detail="StockMovement not found")

    setattr(db_stockmovement, 'date', stockmovement_data.date)
    setattr(db_stockmovement, 'direction', stockmovement_data.direction.name)
    setattr(db_stockmovement, 'quantity', stockmovement_data.quantity)
    setattr(db_stockmovement, 'reason', stockmovement_data.reason.value if stockmovement_data.reason is not None else None)
    if stockmovement_data.performedBy is not None:
        related_performedBy = database.query(Staff).filter(Staff.id == stockmovement_data.performedBy).first()
        if not related_performedBy:
            raise HTTPException(status_code=400, detail="Staff not found")
        setattr(db_stockmovement, 'performedBy_id', stockmovement_data.performedBy)
    if stockmovement_data.product is not None:
        related_product = database.query(Product).filter(Product.id == stockmovement_data.product).first()
        if not related_product:
            raise HTTPException(status_code=400, detail="Product not found")
        setattr(db_stockmovement, 'product_id', stockmovement_data.product)
    database.commit()
    database.refresh(db_stockmovement)

    return db_stockmovement


def stockmovement_delete_conflict(db_stockmovement, deleting=None, wholes=()):
    """Why this StockMovement cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_stockmovement)
        deleting = [db_stockmovement] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    return None


@router.delete("/stockmovement/{stockmovement_id}/", response_model=None, tags=["StockMovement"])
async def delete_stockmovement(stockmovement_id: int, database: Session = Depends(get_db)):
    db_stockmovement = database.query(StockMovement).filter(StockMovement.id == stockmovement_id).first()
    if db_stockmovement is None:
        raise HTTPException(status_code=404, detail="StockMovement not found")
    conflict = stockmovement_delete_conflict(db_stockmovement)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete StockMovement " + str(stockmovement_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_stockmovement = {
        attr.key: getattr(db_stockmovement, attr.key)
        for attr in db_stockmovement.__mapper__.column_attrs
    }
    database.delete(db_stockmovement)
    database.commit()
    return deleted_stockmovement



