from ._models import Request, Response
from ._transport import BaseTransport, HTTPTransport


class Client:
    def __init__(
        self,
        transport: BaseTransport | None = None,
    ):
        self._transport = HTTPTransport() if transport is None else transport

    def build_request(
        self,
        method: str,
        url: str,
        headers: dict | None = None,
        content: bytes = b"",
    ) -> Request:
        return Request(
            method=method,
            url=url,
            headers=headers,
            content=content,
        )

    def send(self, request: Request) -> Response:
        return self._transport.handle_request(request)

    def request(
        self,
        method: str,
        url: str,
        headers: dict | None = None,
        content: bytes = b"",
    ) -> Response:
        request = self.build_request(method, url, headers, content)
        return self.send(request)

    def get(
        self,
        url: str,
        headers: dict | None = None,
    ) -> Response:
        return self.request("GET", url, headers=headers)

    def close(self):
        self._transport.close()
