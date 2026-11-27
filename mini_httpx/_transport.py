from ._models import Request, Response
import httpcore

class BaseTransport:
    def handle_request(self, request: Request) -> Response:
        raise NotImplementedError

    def close(self):
        pass

class HTTPTransport(BaseTransport):

    def __init__(self):
        self.pool = httpcore.ConnectionPool()

    def handle_request(self, request: Request) -> Response:
        response = self.pool.request(
            method=request.method,
            url=request.url,
            headers=request.headers,
            content=request.content,
        )
        headers = {}
        for key, value in response.headers:
            headers[key.decode("ascii")] = value.decode("latin-1")

        return Response(
            status_code=response.status,
            headers=headers,
            content=response.content,
        )

    def close(self):
        self.pool.close()
