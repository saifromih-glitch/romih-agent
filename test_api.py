import httpx, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

r = httpx.post('http://localhost:8700/api/chat', json={
    'message': 'Say hi in Arabic, one word', 'task_type': 'chat', 'prefer_local': True
}, timeout=90)
d = r.json()
resp = d.get('response', 'NO RESPONSE')
# Check if response is valid
print(f'Response length: {len(resp)} chars')
print(f'Response: {resp[:200]}')
print(f'Status tools: {d.get("status",{}).get("tools_count",0)}')
