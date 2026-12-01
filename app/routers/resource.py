from fastapi import APIRouter, Depends, Query
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.resource import ResourceCreate, ResourceReturn, ResourceUpdate, ResourcePatch
from app.models.booking import BookingReturn
from app.models.errors import ErrorReturn
from app.services.resource_service import create_resource_service, get_resource_by_id, update_resource_service, patch_resource_service, delete_resource_service, get_resources_service, get_resources_bookings_service

router = APIRouter()

@router.get("/resources",
            response_model = list[ResourceReturn],
            summary="Get a list of resources",
            description="Returns a paginated list of available resources. Use limit to control the number of results and offset to skip resources.")
async def get_resources(limit: int = Query(100, ge = 1, le = 100),
                        offset: int = Query(0, ge = 0),
                        db: Session = Depends(get_db)):
    return get_resources_service(limit, offset, db)

@router.get("/resources/{resource_id}",
            response_model = ResourceReturn,
            summary="Get a resource by ID",
            description="Returns a specific resource by its ID.",
            responses={
                404: {
                "description": "Resource not found",
                "model": ErrorReturn}
            })
async def get_resources_id(resource_id: int,
                           db: Session = Depends(get_db)):
    return get_resource_by_id(resource_id, db)

@router.get("/resources/{resource_id}/bookings",
            response_model =  list[BookingReturn],
            summary="Get resource bookings",
            description="Returns a paginated list of bookings for the specified resource.",
            responses={
                404: {
                "description": "Resource not found",
                "model": ErrorReturn}
            })
async def get_resources_bookings(resource_id: int,
                                limit: int = Query(100, ge = 1, le = 100),
                                offset: int = Query(0, ge = 0),
                                db: Session = Depends(get_db)):
    return get_resources_bookings_service(resource_id, limit, offset, db)

@router.post("/resources",
            response_model = ResourceReturn,
            summary="Create a new resource",
            description="Creates a new resource that can be reserved by users.")
async def post_resources(resource: ResourceCreate,
                        db: Session = Depends(get_db)):
    return create_resource_service(resource, db)

@router.put("/resources/{resource_id}",
            response_model = ResourceReturn,
            summary="Update a resource",
            description="Replaces the editable information of an existing resource.",
            responses={
                404: {
                "description": "Resource not found",
                "model": ErrorReturn}
            })
async def put_resources(resource_id: int,
                        resource: ResourceUpdate,
                        db: Session = Depends(get_db)):
    return update_resource_service(resource_id, resource, db)

@router.patch("/resources/{resource_id}",
            response_model = ResourceReturn,
            summary="Partially update a resource",
            description="Updates only the fields provided in the request.",
            responses={
                404: {
                "description": "Resource not found",
                "model": ErrorReturn}
            })
async def patch_resources(resource_id: int,
                        resource: ResourcePatch,
                        db: Session = Depends(get_db)):
    return patch_resource_service(resource_id, resource, db)

@router.delete("/resources/{resource_id}",
            summary="Delete a resource",
            description="Deletes a resource by its ID.",
            responses={
                404: {
                "description": "Resource not found",
                "model": ErrorReturn}
            })
async def delete_resource(resource_id: int,
                        db: Session = Depends(get_db)):
    return delete_resource_service(resource_id, db)