import unittest
from tools.check_message import check, utc


NOW = utc("2026-03-01T14:15:00Z")
MESSAGE = """BRAIN CHANNEL MESSAGE
message_id: CH-0001 20260301T141000Z AB-S-0002 0001 ANSWER
channel_id: CH-0001
from_session: AB-S-0002
to_session: AB-S-0001
reply_to: CH-0001 20260301T140500Z AB-S-0001 0001 ASK
type: ANSWER
created_at: 2026-03-01T14:10:00Z
expires_at: 2026-03-08T14:10:00Z
pointers: none
body:
The plant list is ready."""


class ChannelTests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(check(MESSAGE, NOW).endswith("ANSWER"))

    def test_missing_expiry_in_header(self):
        expiry = "expires_at: 2026-03-08T14:10:00Z"
        with self.assertRaisesRegex(ValueError, "Missing expires_at"):
            check(MESSAGE.replace(expiry, "") + "\n" + expiry, NOW)

    def test_expired_at_boundary(self):
        with self.assertRaisesRegex(ValueError, "Expired"):
            check(MESSAGE, utc("2026-03-08T14:10:00Z"))

    def test_inconsistent_header(self):
        for old, new in (("141000Z", "141001Z"), ("channel_id: CH-0001", "channel_id: CH-0002"),
                         ("reply_to: CH-0001", "reply_to: CH-0002"), (" ASK", " ACK"),
                         ("03-08", "02-28"), ("14:10:00Z", "14:10:00"),
                         ("pointers: none", "to_session: other"), ("The plant list is ready.", "")):
            with self.subTest(old=old), self.assertRaises(ValueError):
                check(MESSAGE.replace(old, new), NOW)

    def test_ack(self):
        ack = MESSAGE.replace("ANSWER", "ACK").replace("The plant list is ready.", "")
        self.assertTrue(check(ack, NOW).endswith("ACK"))
        with self.assertRaises(ValueError):
            check(ack.replace(" ASK", " ACK"), NOW)
