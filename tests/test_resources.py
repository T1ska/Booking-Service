def test_get_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_get = client.get(f"/resources/{data_post.get("id")}")
    data_get = response_get.json()
    assert response_post.status_code == 200
    assert response_get.status_code == 200
    assert data_post.get("id") == data_get.get('id')
    assert data_get.get("name") == "Meeting Room" 
    assert data_get.get("type") == "room" 
    assert data_get.get("description") == "Room for meetings" 
    assert data_get.get("is_active") == True

def test_get_resource_not_found(client):
    response = client.get("/resources/99999")
    data = response.json()
    assert response.status_code == 404
    assert data.get("message") == "Resource not found"
    assert data.get("error") == "ResourceNotFoundError"

def test_post_resource_success(client):
    response = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data = response.json()
    assert response.status_code == 200
    assert data.get("id") is not None
    assert data.get("name") == "Meeting Room" 
    assert data.get("type") == "room"
    assert data.get("description") == "Room for meetings" 
    assert data.get("is_active") == True

def test_post_resource_returns_422_for_empty_data(client):
    response = client.post("/resources", json = {})
    assert response.status_code ==  422

def test_put_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_put = client.put(f"/resources/{data_post.get("id")}", json = {
        "name": "New Meeting Room",
        "type": "New room",
        "description": "New Room for meetings",
        "is_active": True
    })
    data_put = response_put.json()
    assert response_post.status_code == 200
    assert response_put.status_code == 200
    assert data_post.get("id") == data_put.get('id')
    assert data_put.get("name") == "New Meeting Room"
    assert data_put.get("type") == "New room"
    assert data_put.get("description") == "New Room for meetings"
    assert data_put.get("is_active") == True

def test_put_resource_not_found(client):
    response = client.put(f"/resources/99999", json = {
        "name": "New Meeting Room",
        "type": "New room",
        "description": "New Room for meetings",
        "is_active": True
    })
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "Resource not found"
    assert data.get("error") == "ResourceNotFoundError"

def test_patch_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_patch = client.patch(f"/resources/{data_post.get("id")}", json = {
        "name": "New Meeting Room",
    })
    data_patch = response_patch.json()
    assert response_post.status_code == 200
    assert response_patch.status_code == 200
    assert data_post.get("id") == data_patch.get('id')
    assert data_patch.get("name") == "New Meeting Room"
    assert data_patch.get("type") == "room"
    assert data_patch.get("description") == "Room for meetings"
    assert data_patch.get("is_active") == True

def test_patch_resource_not_found(client):
    response = client.patch("/resources/99999", json = {"name": "New Meeting Room"})
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "Resource not found"
    assert data.get("error") == "ResourceNotFoundError"

def test_delete_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_delete = client.delete(f"/resources/{data_post.get("id")}")
    response_get = client.get(f"/resources/{data_post.get("id")}")
    assert response_post.status_code == 200
    assert response_delete.status_code == 200
    assert response_get.status_code == 404

def test_empty_name(client):
    response = client.post("/resources", json = {
        "name": "",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    assert response.status_code == 422

def test_empty_type(client):
    response = client.post("/resources", json = {
        "name": "Test",
        "type": "  ",
        "description": "Room for meetings",
        "is_active": True
    })
    assert response.status_code == 422

def test_short_name(client):
    response = client.post("/resources", json = {
        "name": "ab",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    assert response.status_code == 422

def test_space_name(client):
    response = client.post("/resources", json = {
        "name": " ",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    assert response.status_code == 422

def test_space_success(client):
    response = client.post("/resources", json = {
        "name": "  Test  ",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data = response.json()
    assert response.status_code == 200
    assert data.get("name") == "Test"

def test_empty_patch(client, resource):
    resource_data = resource("test", "room", "Room for meetings", True)
    response = client.patch(f"/resources/{resource_data['id']}", json = {})
    assert response.status_code == 422

def test_empty_is_active(client, resource):
    resource_data = resource("test", "room", "Room for meetings", True)
    response = client.patch(f"/resources/{resource_data['id']}", json = {
        "is_active": False
    })
    assert response.status_code == 200

def test_max_length(client):
    response = client.post("/resources", json = {
        "name": "12345678998765432123456789",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    assert response.status_code == 422

