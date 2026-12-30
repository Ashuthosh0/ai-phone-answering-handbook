"""Take in voice agent events safely: check the sender, keep one copy, reply at once.

    python event_intake.py                             run the self-test
    WEBHOOK_SECRET=... python event_intake.py serve    listen on port 8080

Needs nothing beyond Python itself.

Signatures follow a generic pattern, not any one vendor's. The request carries
"X-Signature: t=<unix seconds>,v1=<hex>", and the hex is an HMAC-SHA256 of
b"<t>." followed by the raw body. Before going live, rewrite `is_genuine` to
match the scheme in your vendor's documents.
"""
import hashlib
import hmac
import json
import os
import sqlite3
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

OLDEST_ALLOWED = 300  # seconds


def make_signature(secret: str, raw: bytes, sent_at: int) -> str:
    signed = f"{sent_at}.".encode() + raw
    return f"t={sent_at},v1={hmac.new(secret.encode(), signed, hashlib.sha256).hexdigest()}"


def is_genuine(secret: str, raw: bytes, header: str, clock: float) -> bool:
    """Accept a request only if it is recent and signed with our secret.

    Pass the body as it arrived. Do not decode it first.
    """
    try:
        fields = dict(piece.split("=", 1) for piece in header.split(","))
        sent_at = int(fields["t"])
    except (ValueError, KeyError):
        return False
    if abs(clock - sent_at) > OLDEST_ALLOWED:
        return False
    return hmac.compare_digest(make_signature(secret, raw, sent_at).encode(), header.encode())


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS inbox ("
        "dedupe_key TEXT PRIMARY KEY, payload TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'waiting')"
    )
    return conn


def keep_first_copy(conn: sqlite3.Connection, event: dict) -> bool:
    """Save the event and return True, or return False if we already have it.

    There is no "is it there?" query beforehand. Twin requests could both pass
    such a query, whereas the primary key lets only one of them in.
    """
    row = (f"{event['event']}:{event['call_id']}", json.dumps(event))
    with conn:
        result = conn.execute("INSERT OR IGNORE INTO inbox (dedupe_key, payload) VALUES (?, ?)", row)
    return result.rowcount == 1


def take_in(conn, secret: str, raw: bytes, header: str, clock: float) -> tuple[int, str]:
    if not is_genuine(secret, raw, header, clock):
        return 401, "signature rejected"
    try:
        is_new = keep_first_copy(conn, json.loads(raw))
    except (ValueError, KeyError, TypeError):
        return 400, "cannot read event"
    # Stop here. A second process should pick up 'waiting' rows and do the slow
    # jobs: calendar, CRM, text messages.
    return 200, "saved" if is_new else "already have it"


def listen() -> None:
    secret = os.environ["WEBHOOK_SECRET"]
    conn = connect("events.db")

    class Intake(BaseHTTPRequestHandler):
        def do_POST(self):
            raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            signature = self.headers.get("X-Signature", "")
            status, message = take_in(conn, secret, raw, signature, time.time())
            self.send_response(status)
            self.end_headers()
            self.wfile.write(message.encode())

    HTTPServer(("127.0.0.1", 8080), Intake).serve_forever()


def self_test() -> None:
    conn, secret, clock = connect(), "only-for-testing", 1_800_000_000
    raw = b'{"event": "call_ended", "call_id": "c_1042"}'
    signature = make_signature(secret, raw, clock)

    assert take_in(conn, secret, raw, signature, clock) == (200, "saved")
    assert take_in(conn, secret, raw, signature, clock) == (200, "already have it")
    assert take_in(conn, secret, raw + b" ", signature, clock)[0] == 401, "body was altered"
    assert take_in(conn, secret, raw, signature, clock + 301)[0] == 401, "request is too old"
    assert take_in(conn, secret, raw, "", clock)[0] == 401, "no signature sent"

    nothing = b"{}"
    assert take_in(conn, secret, nothing, make_signature(secret, nothing, clock), clock)[0] == 400
    assert conn.execute("SELECT COUNT(*) FROM inbox").fetchone()[0] == 1
    print("Self-test finished: every check passed.")


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        listen()
    else:
        self_test()
