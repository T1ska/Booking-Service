def test_get_booking_by_id_success(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_get_booking = client.get(f"/bookings/{booking_data['id']}", headers = auth_headers(user_data, "12345"))
    data_get = response_get_booking.json()
    assert response_get_booking.status_code == 200
    assert data_get.get('id') == booking_data['id']
    assert data_get.get('user_id') == booking_data['user_id']
    assert data_get.get('resource_id') == booking_data['resource_id']
    assert data_get.get('start_time') == booking_data['start_time']
    assert data_get.get('end_time') == booking_data['end_time']

def test_get_booking_by_id_forbidden_for_another_user(client, user, resource, booking, auth_headers):
    user_data_1 = user("Test User", "test@test.com", "12345")
    user_data_2 = user("Test User2", "test2@test.com", "54321")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data_1, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_get_booking = client.get(f"/bookings/{booking_data['id']}", headers = auth_headers(user_data_2, "54321"))
    data_get = response_get_booking.json()
    assert response_get_booking.status_code == 403
    assert data_get["message"] == "Forbidden"
    assert data_get["error"] == "BookingAccessDeniedError"

def test_get_bookings_success(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data_1 = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking_data_2 = booking(user_data, "12345", resource_data["id"], "2026-09-20T11:00:00+03:00", "2026-09-20T12:00:00+03:00")

    response_get = client.get("/bookings", headers = auth_headers(user_data, "12345"))
    data_get = response_get.json()
    assert response_get.status_code == 200
    assert len(data_get) == 2
    assert any (booking.get("id") == booking_data_1['id'] for booking in data_get)
    assert any (booking.get("id") == booking_data_2['id'] for booking in data_get)

def test_get_bookings_filter_by_resource(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_1 = resource("Meeting Room", "room", "Room for meetings", True)
    resource_2 = resource("class Room", "room", "Room for meetings", True)
    booking(user_data, '12345', resource_1["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking(user_data, '12345', resource_2["id"], "2026-09-20T11:00:00+03:00", "2026-09-20T12:00:00+03:00")
    
    response_get = client.get(f"/bookings?resource_id={resource_1['id']}", headers=auth_headers(user_data, '12345'))
    data_get = response_get.json()
    assert response_get.status_code == 200
    assert len(data_get) == 1
    assert any(booking.get("resource_id") == resource_1["id"] for booking in data_get)

def test_get_bookings_filter_by_start_from(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T12:00:00+03:00", "2026-09-20T13:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T14:00:00+03:00", "2026-09-20T15:00:00+03:00")
    
    response_get = client.get("/bookings?start_from=2026-09-20T12:00:00%2B03:00", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()
    print(data_get)
    assert response_get.status_code == 200  
    assert len(data_get) == 2
    assert all(booking.get("start_time") >= "2026-09-20T12:00:00+03:00" for booking in data_get) 

def test_get_bookings_filter_by_start_to(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True) 
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T11:00:00+03:00", "2026-09-20T12:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T14:00:00+03:00", "2026-09-20T15:00:00+03:00")

    response_get = client.get("/bookings?start_to=2026-09-20T12:00:00%2B03:00", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()
    assert response_get.status_code == 200  
    assert len(data_get) == 2
    assert all(booking.get("start_time") <= "2026-09-20T12:00:00+03:00" for booking in data_get)

def test_get_bookings_filter_by_start_range(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True) 
    booking(user_data, "12345", resource_data["id"], "2026-09-20T09:00:00+03:00", "2026-09-20T10:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T12:00:00+03:00", "2026-09-20T13:00:00+03:00")
    booking(user_data, "12345", resource_data["id"], "2026-09-20T14:00:00+03:00", "2026-09-20T15:00:00+03:00")

    response_get = client.get("/bookings?start_from=2026-09-20T10:00:00%2B03:00&start_to=2026-09-20T13:00:00%2B03:00", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()
    assert response_get.status_code == 200  
    assert len(data_get) == 2
    assert all("2026-09-20T10:00:00+03:00" <= booking.get("start_time") <= "2026-09-20T13:00:00+03:00" for booking in data_get) 

def test_get_bookings_invalid_start_range(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response_get = client.get("/bookings?start_from=2026-09-20T13:00:00%2B03:00&start_to=2026-09-20T10:00:00%2B03:00", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()
    assert response_get.status_code == 400
    assert data_get["message"] == "start_from must be earlier than start_to"
    assert data_get["error"] == "InvalidBookingDateRangeError"

def test_get_bookings_pagination(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking_data_2 = booking(user_data, "12345", resource_data["id"], "2026-09-20T12:00:00+03:00", "2026-09-20T13:00:00+03:00")
    booking_data_3 = booking(user_data, "12345", resource_data["id"], "2026-09-20T14:00:00+03:00", "2026-09-20T15:00:00+03:00")

    response_get = client.get("/bookings?limit=2&offset=1", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()
    assert response_get.status_code == 200     
    assert len(data_get) == 2
    assert data_get[0].get("id") == booking_data_2['id']
    assert data_get[1].get("id") == booking_data_3['id']

def test_get_booking_not_found(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response = client.get("/bookings/99999", headers=auth_headers(user_data, "12345"))
    data_get = response.json()
    assert response.status_code == 404
    assert data_get["message"] == "Booking not found"
    assert data_get["error"] == "BookingNotFoundError"

def test_post_bookings_success(user, resource, booking):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    assert booking_data['id'] is not None
    assert booking_data["user_id"] == user_data['id']
    assert booking_data["resource_id" ]== resource_data['id']
    assert booking_data["start_time"] == "2026-09-20T10:00:00+03:00"
    assert booking_data["end_time"] == "2026-09-20T11:00:00+03:00"

def test_post_booking_resource_not_found(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response_post_booking = client.post("/bookings", json = {
        "resource_id": 99999, 
        "start_time": "2026-09-20T10:00:00+03:00", 
        "end_time": "2026-09-20T11:00:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_booking  = response_post_booking.json()

    assert response_post_booking.status_code == 404
    assert data_booking["message"] == "Resource not found"
    assert data_booking["error"] == "ResourceNotFoundError"

def test_post_booking_resource_not_active(client, user, resource, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", False)
    response_post_booking = client.post("/bookings", json = {
        "resource_id": resource_data['id'], 
        "start_time": "2026-09-20T10:00:00+03:00", 
        "end_time": "2026-09-20T11:00:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_booking  = response_post_booking.json()

    assert response_post_booking.status_code == 400
    assert data_booking["message"] == "Resource unavailable"
    assert data_booking["error"] == "ResourceNotActiveError"

def test_post_booking_invalid_time(client, user, resource, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    response_post_booking = client.post("/bookings", json = { 
        "resource_id": resource_data['id'], 
        "start_time": "2026-09-21T10:00:00+03:00", 
        "end_time": "2026-09-20T11:00:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_booking  = response_post_booking.json()

    assert response_post_booking.status_code == 400
    assert data_booking["message"] == "Start_time must be before end_time"
    assert data_booking["error"] == "InvalidBookingTimeError"

def test_post_booking_intersection(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_post_booking_second = client.post("/bookings", json = {
        "resource_id": resource_data['id'], 
        "start_time": "2026-09-20T10:30:00+03:00", 
        "end_time": "2026-09-20T12:00:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_booking_second  = response_post_booking_second.json()

    assert response_post_booking_second.status_code == 400
    assert data_booking_second["message"] == "There is already a reservation at this time"
    assert data_booking_second["error"] == "BookingConflictError"

def test_post_booking_adjacent_time(user, booking, resource):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data_1 = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking_data_2 = booking(user_data, "12345", resource_data["id"], "2026-09-20T11:00:00+03:00", "2026-09-20T12:00:00+03:00")

    assert booking_data_2["start_time"] == booking_data_1["end_time"]


def test_put_booking_forbidden_for_another_user(client, user, resource, booking, auth_headers):
    user_data_1 = user("Test User", "test@test.com", "12345")
    user_data_2 = user("Test User2", "test2@test.com", "54321")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data_1, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_put = client.put(f"/bookings/{booking_data['id']}", json = {
        "resource_id": resource_data['id'], 
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00"
    }, headers = auth_headers(user_data_2, "54321"))

    data_put = response_put.json()
    assert response_put.status_code == 403
    assert data_put["message"] == "Forbidden"   
    assert data_put["error"] == "BookingAccessDeniedError"

def test_put_booking_success(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_put = client.put(f"/bookings/{booking_data['id']}", json = {
        "resource_id": resource_data['id'], 
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_put = response_put.json()

    assert response_put.status_code == 200
    assert data_put.get('id') == booking_data['id']
    assert data_put.get('start_time') == "2026-09-20T14:00:00+03:00"
    assert data_put.get('end_time') == "2026-09-20T15:00:00+03:00"
    assert data_put.get('user_id') == booking_data['user_id']
    assert data_put.get('resource_id') == booking_data['resource_id']

def test_put_booking_not_found(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response = client.put(f"/bookings/99999", headers=auth_headers(user_data, "12345"), json = {
        "resource_id": 1, 
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00",
        }) 
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "Booking not found"
    assert data["error"] == "BookingNotFoundError"

def test_patch_booking_forbidden_for_another_user(client, user, resource, booking, auth_headers):
    user_data_1 = user("Test User1", "test1@test.com", "12345")
    user_data_2 = user("Test User2", "test2@test.com", "54321")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data_1, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_patch = client.patch(f"/bookings/{booking_data['id']}",  json = {
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00"
        }, headers=auth_headers(user_data_2, "54321")) 
    data_patch = response_patch.json()

    assert response_patch.status_code == 403
    assert data_patch["message"] == "Forbidden"
    assert data_patch["error"] == "BookingAccessDeniedError"

def test_patch_booking_success(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_patch = client.patch(f"/bookings/{booking_data['id']}",  json = {
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00"
        }, headers=auth_headers(user_data, "12345")) 
    data_patch = response_patch.json()

    assert response_patch.status_code == 200
    assert data_patch.get('id') == booking_data['id']
    assert data_patch.get('start_time') == "2026-09-20T14:00:00+03:00"
    assert data_patch.get('end_time') == "2026-09-20T15:00:00+03:00"
    assert data_patch.get('user_id') == booking_data['user_id']
    assert data_patch.get('resource_id') == booking_data['resource_id']

def test_patch_booking_not_found(client, user, auth_headers):
        user_data = user("Test User", "test@test.com", "12345")
        response = client.patch(f"/bookings/99999", headers=auth_headers(user_data, "12345"), json = {
        "start_time": "2026-09-20T14:00:00+03:00", 
        "end_time": "2026-09-20T15:00:00+03:00"
        }) 
        data = response.json()
        assert response.status_code == 404
        assert data["message"] == "Booking not found"
        assert data["error"] == "BookingNotFoundError"

def test_patch_booking_conflict(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking_data_2 = booking(user_data, "12345", resource_data["id"], "2026-09-20T12:00:00+03:00", "2026-09-20T13:00:00+03:00")

    response_patch = client.patch(f"/bookings/{booking_data_2['id']}", json={
        "start_time": "2026-09-20T10:30:00+03:00", 
        "end_time": "2026-09-20T11:30:00+03:00"
    }, headers=auth_headers(user_data, "12345"))
    data_patch = response_patch.json()

    assert response_patch.status_code == 400
    assert data_patch["message"] == "There is already a reservation at this time"
    assert data_patch["error"] == "BookingConflictError"

def test_patch_booking_without_self_conflict(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_patch = client.patch(f"/bookings/{booking_data['id']}",  json = {
        "start_time": "2026-09-20T10:00:00+03:00", 
        "end_time": "2026-09-20T11:00:00+03:00"
        }, headers=auth_headers(user_data, "12345")) 
    data_patch = response_patch.json()

    assert response_patch.status_code == 200
    assert data_patch.get('id') == booking_data['id']

def test_delete_booking_forbidden_for_another_user(client, user, resource, booking, auth_headers):
    user_data_1 = user("Test User1", "test1@test.com", "12345")
    user_data_2 = user("Test User2", "test2@test.com", "54321")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data_1, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_delete = client.delete(f"/bookings/{booking_data['id']}", headers=auth_headers(user_data_2, "54321"))
    data_delete = response_delete.json()

    assert response_delete.status_code == 403
    assert data_delete["message"] == "Forbidden"
    assert data_delete["error"] == "BookingAccessDeniedError"

def test_delete_booking_success(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")

    response_delete = client.delete(f"/bookings/{booking_data['id']}", headers=auth_headers(user_data, "12345"))

    response_get = client.get(f"/bookings/{booking_data['id']}", headers=auth_headers(user_data, "12345"))
    data_get = response_get.json()

    assert response_delete.status_code == 200
    assert response_get.status_code == 404
    assert data_get["message"] == "Booking not found"
    assert data_get["error"] == "BookingNotFoundError"

def test_delete_booking_not_found(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response = client.delete("/bookings/99999", headers=auth_headers(user_data, "12345"))
    data = response.json()
    assert response.status_code == 404
    assert data["message"] == "Booking not found"
    assert data["error"] == "BookingNotFoundError"

def test_resource_id_0(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response = client.post("/bookings", headers=auth_headers(user_data, '12345'), json = {
                "resource_id": 0,
                "start_time": "2026-09-20T10:00:00+03:00", 
                "end_time": "2026-09-20T11:00:00+03:00"
            })
    assert response.status_code == 422

def test_resource_id_negative(client, user, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    response = client.post("/bookings", headers=auth_headers(user_data, '12345'), json = {
                "resource_id": -1,
                "start_time": "2026-09-20T10:00:00+03:00", 
                "end_time": "2026-09-20T11:00:00+03:00"
            })
    assert response.status_code == 422

def test_empty_patch(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    response = client.patch(f"/bookings/{booking_data['id']}", headers=auth_headers(user_data, '12345'), json = {})
    assert response.status_code == 422

def test_patch_timezone_naive(client, user, resource, booking, auth_headers):
    user_data = user("Test User", "test@test.com", "12345")
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data = booking(user_data, "12345", resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    response = client.patch(f"/bookings/{booking_data['id']}", headers=auth_headers(user_data, '12345'), json = {
                "resource_id": resource_data["id"],
                "start_time": "2026-09-20T10:00:00", 
            })
    assert response.status_code == 422

