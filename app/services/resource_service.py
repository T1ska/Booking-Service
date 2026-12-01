from sqlalchemy.orm import Session
from app.db_models.resource import Resource
from app.db_models.booking import Booking
from app.exceptions.app import ResourceNotFoundError

def get_resources_service(limit, offset, db: Session):
    return db.query(Resource).order_by(Resource.id.asc()).limit(limit).offset(offset).all()

def get_resources_bookings_service(resource_id, limit, offset, db: Session):
    get_resource_by_id(resource_id, db)
    return db.query(Booking).filter(Booking.resource_id == resource_id).order_by(Booking.start_time.asc()).limit(limit).offset(offset).all()    

def get_resource_by_id(resource_id, db: Session):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if resource is None:
        raise ResourceNotFoundError
    return resource

def create_resource_service(resource, db: Session):
    new_resource = Resource(
        name = resource.name, 
        type = resource.type, 
        description = resource.description, 
        is_active = resource.is_active)
    db.add(new_resource)
    db.commit()
    db.refresh(new_resource)
    return new_resource

def update_resource_service(resource_id, resource, db: Session):
    change_resource = get_resource_by_id(resource_id, db)
    change_resource.name = resource.name
    change_resource.type = resource.type
    change_resource.description = resource.description
    change_resource.is_active = resource.is_active
    db.commit()
    db.refresh(change_resource)
    return change_resource

def patch_resource_service(resource_id, resource, db: Session):
    change_resource = get_resource_by_id(resource_id, db)
    resource = resource.model_dump(exclude_unset = True)
    for key, value in resource.items():
        setattr(change_resource, key, value)
    db.commit()
    db.refresh(change_resource)
    return change_resource

def delete_resource_service(resource_id, db: Session):
    resource = get_resource_by_id(resource_id, db)
    db.delete(resource)
    db.commit()
    return {"message": "Resource deleted"}   
