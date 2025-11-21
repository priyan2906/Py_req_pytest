import pytest
import uuid
from utils.apis import APIS

@pytest.fixture(scope='module')
def apis():
    return APIS()

def test_get_user(apis):
    response = apis.get('users')
    print(response.json())
    assert response.status_code == 200
    assert len(response.json())>0

def test_create_user(apis,load_user_data):
    # user_data={
    #    "name":"pk1",
    #    "username":"qa",
    #     "email":"test@gmail.com"
    # }
    user_data = load_user_data["new_user"]
    unique_email = f"{uuid.uuid4().hex[:8]}@gmail.com"
    user_data['email'] = unique_email
    response = apis.post('users',user_data)
    print(response.json())
    assert response.status_code == 201
    id = response.json()["id"]
    responseget = apis.get('users/10')
    print(responseget.json())
    assert responseget.status_code == 200
    assert responseget.json()['name'] == 'Clementina DuBuque'

def test_update_user(apis,load_user_data):
    # user_data={
    #     "name":"pk1",
    #     "username":"qa",
    #     "email":"test@gmail.com"
    # }
    user_data = load_user_data["new_user"]
    user_data['name'] = 'Tony stark'
    response = apis.put('users/1',user_data)
    print(response.json())
    assert response.status_code == 200

def test_delete_user(apis):
    response = apis.delete('users/1')
    print(response.json())
    assert response.status_code == 200