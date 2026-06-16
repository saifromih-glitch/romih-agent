import sys
sys.path.insert(0, '.')
sys.stdout.reconfigure(encoding='utf-8')
from core.agent import RomihAgent, AgentConfig
a = RomihAgent(AgentConfig(name='X'))
cats = a.tools.list_by_category()
dev = cats.get('dev', [])
brain = cats.get('brain', [])
print(f'=== Dev tools: {len(dev)} ===')
for d in dev:
    print(f'  {d["name"]}: {d["description"][:70]}')
print(f'\n=== Brain tools: {len(brain)} ===')
for b in brain:
    print(f'  {b["name"]}: {b["description"][:70]}')
print(f'\nTotal: {len(a.tools.tools)} tools')
