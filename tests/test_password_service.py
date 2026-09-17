from app.services.password_service import hash_password, verify_password

password = "1234"
wrong_password = "wrong"
password_hash = hash_password(password)

def test_hash_and_verify_password():
    assert password != password_hash
    assert verify_password(password, password_hash) 
    assert not verify_password(wrong_password, password_hash) 