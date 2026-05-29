# MyChart Calls

A Django video-call demo that lets multiple users join the same room through the Agora Web SDK.

## Setup

```bash
python -m pip install -r requirements.txt
export AGORA_APP_ID="your-agora-app-id"
export AGORA_TEMP_TOKEN="optional-room-token"
python manage.py runserver
```

Open `http://127.0.0.1:8000`, enter a room name and display name, then share the same room name with other participants.

`AGORA_TEMP_TOKEN` can be empty for tokenless Agora projects. If your Agora project requires tokens, generate a temporary token for the channel and set it before starting Django.
