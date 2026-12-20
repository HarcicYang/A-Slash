"""Zero-dependency networking & JSON parsing helpers for the A\\ (A-Slash) stdlib.

Uses Python 3.12 standard library only (`http.server`, `json`, `socket`, `urllib`).
"""

from __future__ import annotations

import json
import socket
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any

from . import __version__

DEFAULT_USER_AGENT = f"A-Slash/{__version__} (Zero-Safety; Blazingly-Slow)"
DEFAULT_TIMEOUT = 10.0


def decode_json_value(raw: Any, polite_null: Any) -> Any:
    """Recursively convert JSON `None` values into A\\'s `PoliteNull`."""
    if raw is None:
        return polite_null
    if isinstance(raw, list):
        return [decode_json_value(item, polite_null) for item in raw]
    if isinstance(raw, dict):
        return {str(k): decode_json_value(v, polite_null) for k, v in raw.items()}
    return raw


def net_json_loads(text: str, polite_null: Any) -> tuple[Any, str | None]:
    """Parse a JSON string into native A\\ values; returns `(value, error_or_none)`."""
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        return polite_null, f"[JSON-LOADS] Failed to parse JSON: {exc}"
    return decode_json_value(parsed, polite_null), None


def net_url_encode(data: Any) -> str:
    """URL-encode either a map of query parameters or a plain string."""
    if isinstance(data, dict):
        pairs = [(str(k), str(v)) for k, v in data.items()]
        return urllib.parse.urlencode(pairs)
    return urllib.parse.quote(str(data), safe="")


def net_url_decode(text: str) -> str:
    """Percent-decode a URL string."""
    return urllib.parse.unquote(text)


def net_url_parse(url: str) -> dict[str, Any]:
    """Parse a URL into a structured A\\ map."""
    parts = urllib.parse.urlsplit(url)
    try:
        port = parts.port or 0
    except ValueError:
        port = 0
    return {
        "scheme": parts.scheme,
        "host": parts.hostname or "",
        "port": port,
        "path": parts.path,
        "query": parts.query,
        "fragment": parts.fragment,
    }


def net_http_request(
    method: str,
    url: str,
    *,
    body: Any = None,
    headers: dict[str, Any] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> tuple[dict[str, Any], list[str]]:
    """Perform a real HTTP/HTTPS request using stdlib `urllib.request`."""
    logs: list[str] = []
    clean_method = method.strip().upper() or "GET"
    parts = urllib.parse.urlsplit(url)
    if parts.scheme.lower() not in ("http", "https"):
        return (
            {
                "ok": False,
                "status": 0,
                "body": "",
                "headers": {},
                "url": url,
                "error": f"Unsupported URL scheme `{parts.scheme or 'none'}` (only http/https allowed).",
            },
            logs,
        )

    req_headers: dict[str, str] = {
        "User-Agent": DEFAULT_USER_AGENT,
        "X-Liability-Accepted": "true",
    }
    if isinstance(headers, dict):
        for k, v in headers.items():
            req_headers[k] = str(v)

    data_bytes: bytes | None = None
    if body is not None:
        if isinstance(body, (dict, list)):
            data_bytes = json.dumps(body).encode("utf-8")
            if not any(k.lower() == "content-type" for k in req_headers):
                req_headers["Content-Type"] = "application/json; charset=utf-8"
        elif isinstance(body, bytes):
            data_bytes = body
        else:
            text_body = str(body)
            if text_body != "" or clean_method in ("POST", "PUT", "PATCH"):
                data_bytes = text_body.encode("utf-8")

    req = urllib.request.Request(url, data=data_bytes, headers=req_headers, method=clean_method)
    eff_timeout = max(0.05, float(timeout))

    try:
        with urllib.request.urlopen(req, timeout=eff_timeout) as resp:
            status = int(resp.status)
            resp_body = resp.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            final_url = resp.geturl()
            if status == 403:
                logs.append("[NET-403] HTTP 403 Forbidden received — native A\\ (.403) status code achieved!")
            return (
                {
                    "ok": 200 <= status < 400,
                    "status": status,
                    "body": resp_body,
                    "headers": resp_headers,
                    "url": final_url,
                    "error": "",
                },
                logs,
            )
    except urllib.error.HTTPError as exc:
        status = exc.code
        try:
            err_body = exc.read().decode("utf-8", errors="replace")
        except Exception:
            err_body = ""
        resp_headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        if status == 403:
            logs.append("[NET-403] HTTP 403 Forbidden received — native A\\ (.403) status code achieved! Welcome home.")
        return (
            {
                "ok": False,
                "status": status,
                "body": err_body,
                "headers": resp_headers,
                "url": exc.url or url,
                "error": f"HTTP {status}: {exc.reason}",
            },
            logs,
        )
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return (
            {
                "ok": False,
                "status": 0,
                "body": "",
                "headers": {},
                "url": url,
                "error": str(exc),
            },
            logs,
        )


def net_dns_lookup(hostname: str) -> tuple[str, str | None]:
    """Resolve a hostname to an IPv4 address using stdlib `socket`."""
    try:
        return socket.gethostbyname(hostname), None
    except OSError as exc:
        return "", f"[DNS] Lookup failed for `{hostname}`: {exc}"


def net_tcp_probe(host: str, port: int, timeout: float = 3.0) -> bool:
    """Return True if a TCP connection can be established to `(host, port)`."""
    try:
        with socket.create_connection((host, port), timeout=max(0.05, float(timeout))):
            return True
    except OSError:
        return False


def net_tcp_send(
    host: str,
    port: int,
    payload: str,
    *,
    timeout: float = 5.0,
    max_bytes: int = 65536,
) -> dict[str, Any]:
    """Send a UTF-8 payload over raw TCP and read back the response."""
    limit = max(1, max_bytes)
    eff_timeout = max(0.05, float(timeout))
    try:
        with socket.create_connection((host, port), timeout=eff_timeout) as sock:
            sock.settimeout(eff_timeout)
            if payload:
                sock.sendall(payload.encode("utf-8"))
            chunks: list[bytes] = []
            received = 0
            while received < limit:
                try:
                    chunk = sock.recv(min(4096, limit - received))
                except TimeoutError:
                    break
                if not chunk:
                    break
                chunks.append(chunk)
                received += len(chunk)
            raw = b"".join(chunks)
            return {
                "ok": True,
                "data": raw.decode("utf-8", errors="replace"),
                "bytes": len(raw),
                "error": "",
            }
    except OSError as exc:
        return {
            "ok": False,
            "data": "",
            "bytes": 0,
            "error": str(exc),
        }


def net_http_serve_once(
    host: str,
    port: int,
    status_code: int,
    body: str,
    *,
    content_type: str = "text/plain; charset=utf-8",
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Serve a single real HTTP request on `(host, port)` and return captured request details."""
    captured: dict[str, Any] = {
        "ok": False,
        "method": "",
        "path": "",
        "body": "",
        "client": "",
        "port": port,
        "error": "",
    }
    resp_bytes = body.encode("utf-8")
    code = status_code

    class _SingleHandler(BaseHTTPRequestHandler):
        def _handle(self) -> None:
            length = int(self.headers.get("Content-Length", "0") or "0")
            req_body = self.rfile.read(length).decode("utf-8", errors="replace") if length > 0 else ""
            captured["ok"] = True
            captured["method"] = self.command
            captured["path"] = self.path
            captured["body"] = req_body
            captured["client"] = f"{self.client_address[0]}:{self.client_address[1]}"
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(resp_bytes)))
            self.send_header("X-Powered-By", f"A-Slash/{__version__}")
            self.end_headers()
            self.wfile.write(resp_bytes)

        do_GET = _handle
        do_POST = _handle
        do_PUT = _handle
        do_PATCH = _handle
        do_DELETE = _handle
        do_HEAD = _handle

        def log_message(self, format: str, *args: Any) -> None:
            return

    try:
        server = HTTPServer((host, port), _SingleHandler)
    except OSError as exc:
        captured["error"] = str(exc)
        return captured

    try:
        captured["port"] = server.server_address[1]
        server.timeout = max(0.05, float(timeout))
        server.handle_request()
        if not captured["ok"]:
            captured["error"] = f"Timed out after {server.timeout}s waiting for HTTP request."
    finally:
        server.server_close()
    return captured
