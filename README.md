# Mini HTTPX

A lightweight Python HTTP client inspired by HTTPX, built from scratch to learn HTTP client design.

## Features

- Request and response models
- Connection pooling with HTTPCore
- Pluggable transport interface
- JSON response parsing

## Installation

```bash
git clone https://github.com/l4k3q/mini-httpx.git
cd mini-httpx
pip install .
```

## Usage

```python
import mini_httpx

client = mini_httpx.Client()

try:
    response = client.get("https://example.com")
    print(response.status_code)
    print(response.text)
finally:
    client.close()
```

## Architecture

```text
Client
  ├── Request / Response
  └── BaseTransport
          └── HTTPTransport
                  └── HTTPCore
```
