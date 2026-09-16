from fastapi import APIRouter, Depends, HTTPException, Query
from app.database import get_db
from sqlalchemy.orm import Session
from app.db_models.resource import Resource
from app.db_models.booking import Booking
from app.models.resource import ResourceCreate, ResourceReturn, ResourceUpdate, ResourcePatch
from app.models.booking import BookingReturn

router = APIRouter()

@router.get("/resources", response_model = list[ResourceReturn])
async def get_resources(limit: int = Query(100, ge = 1, le = 100), offset: int = Query(0, ge = 0), db: Session = Depends(get_db)):
    return db.query(Resource).order_by(Resource.id.asc()).limit(limit).offset(offset).all()

@router.get("/resources/{resource_id}", response_model = ResourceReturn)
async def get_resources_id(resource_id: int, db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource

@router.get("/resources/{resource_id}/bookings", response_model =  list[BookingReturn])
async def get_resources_bookings(resource_id: int, limit: int = Query(100, ge = 1, le = 100), offset: int = Query(0, ge = 0), db: Session = Depends(get_db)):
    if db.query(Resource).filter(Resource.id == resource_id).first() is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    return db.query(Booking).filter(Booking.resource_id == resource_id).order_by(Booking.start_time.asc()).limit(limit).offset(offset).all()

@router.post("/resources", response_model = ResourceReturn)
async def post_resources(resource: ResourceCreate, db: Session = Depends(get_db)):
    new_resource = Resource(
        name = resource.name, 
        type = resource.type, 
        description = resource.description, 
        is_active = resource.is_active)
    db.add(new_resource)
    db.commit()
    return new_resource

@router.put("/resources/{resource_id}", response_model = ResourceReturn)
async def put_resources(resource_id: int, resource: ResourceUpdate, db: Session = Depends(get_db)):
    change_resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if change_resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    change_resource.name = resource.name
    change_resource.type = resource.type
    change_resource.description = resource.description
    change_resource.is_active = resource.is_active
    db.commit()
    return change_resource

@router.patch("/resources/{resource_id}", response_model = ResourceReturn)
async def patch_resources(resource_id: int, resource: ResourcePatch, db: Session = Depends(get_db)):
    change_resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if change_resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    resource = resource.model_dump(exclude_unset = True)
    for key, value in resource.items():
        setattr(change_resource, key, value)
    db.commit()    
    return change_resource

@router.delete("/resources/{resource_id}")
async def delete_resource(resource_id: int, db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if resource is None:
            raise HTTPException(status_code=404, detail="Resource not found")
    db.delete(resource)
    db.commit()
    return {"message": "Resource deleted"}

