import sys
sys.path.insert(0, '.')
from server.main import app
print('Import OK')
routes = []
for r in app.routes:
    if hasattr(r, 'path'):
        methods = getattr(r, 'methods', {'GET'})
        routes.append(f"  {methods} {r.path}")
print(f'Routes: {len(routes)}')
for route in sorted(routes):
    print(route)
