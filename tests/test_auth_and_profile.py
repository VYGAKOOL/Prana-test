import pytest

REGISTER_PAYLOAD = {
    "name": "Jane",
    "surname": "Doe",
    "email": "jane.doe@example.com",
    "date_of_birth": "1990-06-15",
    "password": "supersecret123",
}


@pytest.mark.asyncio
async def test_register_success(client):
    response = await client.post("/auth/register", json=REGISTER_PAYLOAD)
    assert response.status_code == 201
    data = response.json()
    assert "access_token" in data
    assert data["user"]["email"] == REGISTER_PAYLOAD["email"]
    assert data["user"]["name"] == REGISTER_PAYLOAD["name"]


@pytest.mark.asyncio
async def test_register_duplicate_email(client):
    await client.post("/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post("/auth/register", json=REGISTER_PAYLOAD)
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_login_success(client):
    await client.post("/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post(
        "/auth/login",
        json={"email": REGISTER_PAYLOAD["email"], "password": REGISTER_PAYLOAD["password"]},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post("/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post(
        "/auth/login",
        json={"email": REGISTER_PAYLOAD["email"], "password": "wrongpassword"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_get_profile(client):
    reg = await client.post("/auth/register", json=REGISTER_PAYLOAD)
    token = reg.json()["access_token"]
    response = await client.get("/profile/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == REGISTER_PAYLOAD["email"]


@pytest.mark.asyncio
async def test_profile_requires_auth(client):
    response = await client.get("/profile/me")
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_download_pdf(client):
    reg = await client.post("/auth/register", json=REGISTER_PAYLOAD)
    token = reg.json()["access_token"]
    response = await client.get("/profile/me/pdf", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert response.content[:4] == b"%PDF"
