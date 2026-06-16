"""Test Telegram bot webhook locally"""
import httpx, sys, json
sys.stdout.reconfigure(encoding='utf-8')

# Simulate a Telegram update
update = {
    "update_id": 12345,
    "message": {
        "message_id": 1,
        "from": {"id": 5660460079, "first_name": "محمد", "is_bot": False},
        "chat": {"id": 5660460079, "first_name": "محمد", "type": "private"},
        "date": 1718550000,
        "text": "/start"
    }
}

r = httpx.post('http://localhost:8700/webhook/telegram', json=update, timeout=10)
print(f'Webhook response: {r.status_code} {r.json()}')

# Test /status command
update2 = {
    "update_id": 12346,
    "message": {
        "message_id": 2,
        "from": {"id": 5660460079, "first_name": "محمد", "is_bot": False},
        "chat": {"id": 5660460079, "first_name": "محمد", "type": "private"},
        "date": 1718550001,
        "text": "/status"
    }
}

r2 = httpx.post('http://localhost:8700/webhook/telegram', json=update2, timeout=10)
print(f'Status response: {r2.status_code}')

# Test chat message
update3 = {
    "update_id": 12347,
    "message": {
        "message_id": 3,
        "from": {"id": 5660460079, "first_name": "محمد", "is_bot": False},
        "chat": {"id": 5660460079, "first_name": "محمد", "type": "private"},
        "date": 1718550002,
        "text": "مرحباً"
    }
}

r3 = httpx.post('http://localhost:8700/webhook/telegram', json=update3, timeout=90)
print(f'Chat response: {r3.status_code}')
