from .utils import *
from routers.user import get_current_user, get_db
from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get('/user')
    assert response.status_code == 200
    assert response.json()['username'] == 'codingwithroby'
    assert response.json()['email'] == 'codingwithrobytest@email.com'
    assert response.json()['first_name'] == 'Eric'
    assert response.json()['last_name'] == 'Roby'
    assert response.json()['role'] == 'admin'
    assert response.json()['phone_number'] == '1234567890'


def test_change_password_success(test_user):
    response = client.put('/user/password', json={'password': 'test123', 'new_password': 'newpassword'})
    assert response.status_code == 204


def test_change_password_invalid_current_password(test_user):
    response = client.put('/user/password', json={'password': 'test1234', 'new_password': 'newpassword'})
    assert response.status_code == 401
    assert response.json() == {'detail': 'Error on password change'}


def test_user_change_password(test_user):
    response = client.put('/user/phone_number/23224343')
    assert response.status_code == 204