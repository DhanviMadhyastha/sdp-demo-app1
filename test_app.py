cat << 'EOF' > test_app.py
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_table_of_two():
    client = app.test_client()
    response = client.get("/table2")
    assert response.status_code == 200
    assert b"2 x 1 = 2" in response.data
    assert b"2 x 10 = 20" in response.data
EOF