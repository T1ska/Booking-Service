def test_get_user_success(client, user):
    user_data = user("Test User", "test@test.com", "12345")
    response_get = client.get(f"/users/{user_data['id']}")
    data_get = response_get.json()
    assert response_get.status_code == 200
    assert data_get["name"] == "Test User"
    assert user_data["id"] == data_get.get("id")
    assert data_get.get("name") == "Test User"

def test_get_user_not_found(client):
    response = client.get("/users/99999")
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "User not found"
    assert data["error"] == "UserNotFoundError"

def test_post_user_duplicate_email_returns_400(client, user):
    user("Test User", "test@test.com", "12345")

    response_post_user = client.post("/users", json = {
        "name": "TEST2",
        "email": "test@test.com",
        "password": "54321"
    })
    
    data = response_post_user.json()
    assert response_post_user.status_code == 400
    assert data["message"] == "This email already exists"
    assert data["error"] == "DuplicateEmailError"

def test_post_users_success(user):
    user_data = user("Test User", "test@test.com", "12345")
    assert user_data["id"] is not None 
    assert "password_hash" not in user_data
    assert "password" not in user_data
    assert user_data["name"] == "Test User"

def test_post_user_empty(client):
    response = client.post("/users", json = {})
    assert response.status_code ==  422

def test_put_user_success(client, user):
    user_data = user("Test User", "test@test.com", "12345")
    response_put = client.put(f"/users/{user_data['id']}", json = {"name": "Update User"})     
    data_put = response_put.json()
    assert response_put.status_code == 200
    assert user_data['id'] == data_put.get('id')    
    assert data_put.get('name') == "Update User"

def test_put_user_not_found(client):
    response = client.put("/users/99999", json = {"name": "Update User"})
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "User not found"
    assert data["error"] == "UserNotFoundError"

def test_patch_user_success(client, user):
    user_data = user("Test User", "test@test.com", "12345")
    response_patch = client.patch(f"/users/{user_data['id']}", json = {"name": "Update User"})
    data_patch = response_patch.json()
    assert response_patch.status_code == 200
    assert user_data['id'] == data_patch.get('id')    
    assert data_patch.get('name') == "Update User"

def test_patch_user_not_found(client):
    response = client.patch("/users/99999", json = {"name": "Update User"})
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "User not found"
    assert data["error"] == "UserNotFoundError"

def test_delete_user_success(client, user):
    user_data = user("Test User", "test@test.com", "12345")
    response_delete = client.delete(f"/users/{user_data['id']}")
    response_get = client.get(f"/users/{user_data['id']}")
    assert response_delete.status_code == 200
    assert response_get.status_code == 404
