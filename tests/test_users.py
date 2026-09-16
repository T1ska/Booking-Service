def test_post_get_users(client):
    response_post = client.post("/users", json = {"name": "Test User"})
    data_post = response_post.json()
    response_get = client.get(f"/users/{data_post.get('id')}")
    data_get = response_get.json()
    assert response_post.status_code == 200
    assert response_get.status_code == 200
    assert data_post.get("name") == "Test User"
    assert data_post.get("id") == data_get.get("id")
    assert data_get.get("name") == "Test User"

def test_get_user_not_found(client):
    response = client.get("/users/99999")
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "User not found"

def test_post_users_success(client):
    response = client.post("/users", json = {"name": "Test User"})
    data = response.json()
    assert response.status_code == 200
    assert data.get("id") is not None and data.get("name") is not None 
    assert data.get("name") == "Test User"

def test_post_user_empty(client):
    response = client.post("/users", json = {})
    assert response.status_code ==  422

def test_put_user_success(client):
    response_post = client.post("/users", json = {"name": "Test User"})
    data_post = response_post.json()
    response_put = client.put(f"/users/{data_post.get('id')}", json = {"name": "Update User"})     
    data_put = response_put.json()
    assert response_post.status_code == 200
    assert response_put.status_code == 200
    assert data_post.get('id') == data_put.get('id')    
    assert data_put.get('name') == "Update User"

def test_put_user_not_found(client):
    response = client.put("/users/99999", json = {"name": "Update User"})
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "User not found"

def test_patch_user_success(client):
    response_post = client.post("/users", json = {"name": "Test User"})
    data_post = response_post.json()
    response_patch = client.patch(f"/users/{data_post.get('id')}", json = {"name": "Update User"})
    data_patch = response_patch.json()
    assert response_post.status_code == 200
    assert response_patch.status_code == 200
    assert data_post.get('id') == data_patch.get('id')    
    assert data_patch.get('name') == "Update User"

def test_patch_user_not_found(client):
    response = client.patch("/users/99999", json = {"name": "Update User"})
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "User not found"

def test_delete_user_success(client):
    response_post = client.post("/users", json = {"name": "Test User"})
    data_post = response_post.json()
    response_delete = client.delete(f"/users/{data_post.get('id')}")
    response_get = client.get(f"/users/{data_post.get('id')}")
    assert response_post.status_code == 200
    assert response_delete.status_code == 200
    assert response_get.status_code == 404
