import os, httpx, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

key = os.environ.get('OPENROUTER_API_KEY', '')
if not key:
    print("OPENROUTER_API_KEY not set in environment")
    sys.exit(1)

r = httpx.get('https://openrouter.ai/api/v1/auth/key', headers={
    'Authorization': f'Bearer {key}'
}, timeout=10)
d = r.json()
data = d.get('data', {})
credits = data.get('credits', 0)
usage = data.get('usage', 0)
print(f"Credits remaining: ${credits}")
print(f"Total used: ${usage}")
print(f"Key label: {data.get('label', 'N/A')}")
print(f"Key: {key[:25]}...")
