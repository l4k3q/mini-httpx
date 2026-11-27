from mini_httpx._client import Client

client = Client()

try:
    response = client.get("https://example.com")

    assert response.status_code == 200
    assert response.is_success

    print(response.text)

    response = client.request(
        method="GET",
        url="https://example.com"
    )

    assert response.is_success

    print("All tests passed.")

finally:
    client.close()
