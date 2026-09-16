def test_get_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_get = client.get(f"/resources/{data_post.get('id')}")
    data_get = response_get.json()
    assert response_post.status_code == 200
    assert response_get.status_code == 200
    assert data_post.get('id') == data_get.get('id')
    assert data_get.get("name") == "Meeting Room" and data_get.get("type") == "room" and data_get.get("description") == "Room for meetings" and data_get.get("is_active") == True

def test_get_resource_not_found(client):
    response = client.get("/resources/99999")
    data = response.json()
    assert response.status_code == 404
    assert data.get("detail") == "Resource not found"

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
    assert data.get("name") == "Meeting Room" and data.get("type") == "room" and data.get("description") == "Room for meetings" and data.get("is_active") == True

def test_post_resource_empty(client):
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
    response_put = client.put(f"/resources/{data_post.get('id')}", json = {
        "name": "New Meeting Room",
        "type": "New room",
        "description": "New Room for meetings",
        "is_active": True
    })
    data_put = response_put.json()
    assert response_post.status_code == 200
    assert response_put.status_code == 200
    assert data_post.get("id") == data_put.get('id')
    assert data_put.get("name") == "New Meeting Room" and data_put.get("type") == "New room" and data_put.get("description") == "New Room for meetings" and data_put.get("is_active") == True

def test_put_resource_not_found(client):
    response = client.put(f"/resources/99999", json = {
        "name": "New Meeting Room",
        "type": "New room",
        "description": "New Room for meetings",
        "is_active": True
    })
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "Resource not found"

def test_patch_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_patch = client.patch(f"/resources/{data_post.get('id')}", json = {
        "name": "New Meeting Room",
    })
    data_patch = response_patch.json()
    assert response_post.status_code == 200
    assert response_patch.status_code == 200
    assert data_post.get("id") == data_patch.get('id')
    assert data_patch.get("name") == "New Meeting Room"

def test_patch_resource_not_found(client):
    response = client.patch("/resources/99999", json = {"name": "New Meeting Room"})
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "Resource not found"

def test_delete_resource_success(client):
    response_post = client.post("/resources", json = {
        "name": "Meeting Room",
        "type": "room",
        "description": "Room for meetings",
        "is_active": True
    })
    data_post = response_post.json()
    response_delete = client.delete(f"/resources/{data_post.get('id')}")
    response_get = client.get(f"/resources/{data_post.get('id')}")
    assert response_post.status_code == 200
    assert response_delete.status_code == 200
    assert response_get.status_code == 404