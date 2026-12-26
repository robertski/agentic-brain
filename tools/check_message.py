"""Check one plain-text Brain Channel envelope locally. No delivery or writes."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import sys


IDENTIFIER = re.compile(
    r"(CH-\d+) (\d{8}T\d{6}Z) (\S+) (\d{4,}) (ASK|ANSWER|INFO|ACK|HANDOFF-POINTER)")
REQUIRED = "message_id channel_id from_session to_session reply_to type created_at expires_at"


def utc(value):
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", value):
        raise ValueError("Expected UTC time in YYYY-MM-DDThh:mm:ssZ format")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def check(text, now=None):
    lines = iter(text.strip().splitlines())
    if next(lines, "").strip() != "BRAIN CHANNEL MESSAGE":
        raise ValueError("Missing message heading")
    fields = {}
    for line in lines:
        if not line.strip():
            continue
        if line.strip() == "body:":
            break
        name, sep, value = line.partition(":")
        if not sep or not name or name in fields:
            raise ValueError("Malformed or repeated header field")
        fields[name] = value.strip()
    else:
        raise ValueError("Missing body marker")
    for name in REQUIRED.split():
        if not fields.get(name) or fields[name].startswith("<"):
            raise ValueError("Missing " + name)
    created, expiry = utc(fields["created_at"]), utc(fields["expires_at"])
    match = IDENTIFIER.fullmatch(fields["message_id"])
    if not match or match.group(1, 2, 3, 5) != (
            fields["channel_id"], created.strftime("%Y%m%dT%H%M%SZ"),
            fields["from_session"], fields["type"]):
        raise ValueError("Inconsistent message_id")
    if expiry <= created:
        raise ValueError("Invalid expiry")
    if expiry <= (now or datetime.now(timezone.utc)):
        raise ValueError("Expired")
    reply = fields["reply_to"]
    if reply != "none" or fields["type"] in ("ANSWER", "ACK"):
        parent = IDENTIFIER.fullmatch(reply)
        if (not parent or parent[1] != fields["channel_id"] or reply == fields["message_id"]
                or (fields["type"] == "ANSWER" and parent[5] != "ASK")
                or (fields["type"] == "ACK" and parent[5] in ("ACK", "ANSWER"))):
            raise ValueError("Invalid reply_to")
    body = "\n".join(lines).strip()
    if bool(body) == (fields["type"] == "ACK"):
        raise ValueError("Only ACK must have an empty body")
    return fields["message_id"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", help="Text file or - for standard input")
    filename = parser.parse_args().message
    try:
        check(sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("Header and expiry checked. Verify identity and delivery separately.")
