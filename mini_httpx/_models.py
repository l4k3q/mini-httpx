import json

class Request:
    def __init__(
        self,
        method: str,
        url: str,
        headers: dict | None = None,
        content: bytes = b"",
    ):
        self.method = method.upper()
        self.url = url
        self.headers = {} if headers is None else headers.copy()
        self.content = content

class Response:
    def __init__(
        self,
        status_code: int,
        headers: dict | None = None,
        content: bytes = b"",
    ):
        self.status_code = status_code
        self.headers = {} if headers is None else headers.copy()
        self.content = content

    @property
    def text(self) -> str:
        return self.content.decode()

    @property
    def is_success(self) -> bool:
        return 200 <= self.status_code <= 299

    def json(self):
        return json.loads(self.content)
