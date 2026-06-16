import sys
sys.path.insert(0, '.')
sys.stdout.reconfigure(encoding='utf-8')
from core.agent import RomihAgent, AgentConfig
a = RomihAgent(AgentConfig(name='X'))
print(f'Total tools: {len(a.tools.tools)}')
cats = a.tools.list_by_category()
brain = cats.get('brain', [])
print(f'Brain tools: {len(brain)}')
for b in brain:
    print(f'  - {b["name"]}: {b["description"][:60]}')
