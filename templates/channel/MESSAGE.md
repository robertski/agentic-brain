# Brain Channel Message

File name: `<channel> <UTC yyyymmddThhmmssZ> <sender session> <sender counter> <TYPE> - <short subject>`

```text
BRAIN CHANNEL MESSAGE

message_id: <channel> <UTC yyyymmddThhmmssZ> <sender session> <sender counter> <TYPE>
channel_id: CH-<sequence>
from_session: <your Brain Session ID, or PENDING-<provider>>
to_session: <recipient session ID(s)>
reply_to: <message_id, or none>
type: ASK | ANSWER | INFO | ACK | HANDOFF-POINTER
created_at: <YYYY-MM-DDThh:mm:ssZ matching the file name>
expires_at: <YYYY-MM-DDThh:mm:ssZ seven days later by default>
pointers: <document names, handoff or feature IDs, or none>

body:
<about 150 words at most; empty for ACK>
```
