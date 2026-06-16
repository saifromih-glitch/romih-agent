import httpx, sys
r = httpx.get('http://localhost:8700/', timeout=5, follow_redirects=True)
print(f'Status: {r.status_code}')
print(f'Content-Type: {r.headers.get("content-type","?")}')
html = r.text
print(f'Length: {len(html)} chars')
print(f'Has DOCTYPE: {"<!DOCTYPE" in html}')
print(f'Has Romih Agent: {"Romih Agent" in html}')
print(f'Has /html: {"</html>" in html}')
print(f'HTML entities OK: {"&#1575;" in html}')
print(f'First 150: {html[:150]}')
