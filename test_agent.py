import sys, io
sys.path.insert(0, '.')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import asyncio
from core.agent import RomihAgent, AgentConfig

async def test():
    print("=" * 50)
    print("Romih Agent Core Test")
    print("=" * 50)
    
    agent = RomihAgent(AgentConfig(name="محمد"))
    agent.config.prefer_local = True
    
    print("\nSending message...")
    response = await agent.chat(
        "Say hello in Arabic in one sentence",
        task_type="arabic"
    )
    print(f"\nRomih says:")
    print(response[:400])
    print(f"\nStatus: {agent.get_status()}")
    print("\nRomih Agent Core is ALIVE")

asyncio.run(test())
