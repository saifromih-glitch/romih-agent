"""
Romih Agent — CLI
=================
واجهة الطرفية: romih ask | build | status | tools | memory | agents
"""
import sys
import os
import io
import asyncio
import argparse

# UTF-8 mandatory
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# إضافة المسار
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.agent import RomihAgent, AgentConfig
from tools.registry import ToolRegistry


def print_banner():
    print("""
╔══════════════════════════════════════╗
║         🤖 ROMIH AGENT              ║
║    "وكيل واحد — قوة مطلقة"            ║
╚══════════════════════════════════════╝
""")


async def cmd_ask(agent: RomihAgent, question: str, local: bool = False):
    """سؤال Romih Agent"""
    agent.config.prefer_local = local
    print(f"🧠 أفكر...\n")
    response = await agent.chat(question, task_type="chat")
    print(f"Romih: {response}")


async def cmd_build(agent: RomihAgent, description: str):
    """بناء شيء — كود، موقع، تطبيق"""
    print(f"🔨 Romih بيبني: {description}\n")
    response = await agent.chat(
        f"ابني لي: {description}\n"
        f"أعطني الكود الكامل جاهز للتشغيل. اشرح الخطوات.",
        task_type="code"
    )
    print(f"Romih:\n{response}")


async def cmd_status(agent: RomihAgent):
    """حالة الوكيل"""
    status = agent.get_status()
    print("📊 حالة Romih Agent:")
    for k, v in status.items():
        print(f"  {k}: {v}")


def cmd_tools():
    """عرض الأدوات المتاحة"""
    registry = ToolRegistry()
    tools_by_cat = registry.list_by_category()

    emoji = {"file": "📁", "shell": "🖥️", "web": "🌐", "git": "📦", "code": "💻"}

    for cat, tools in tools_by_cat.items():
        print(f"\n{emoji.get(cat, '🔧')} {cat.upper()}:")
        for t in tools:
            risk = {"low": "🟢", "medium": "🟡", "high": "🟠", "critical": "🔴"}
            print(f"  {risk.get(t['risk'], '⚪')} {t['name']}: {t['description']}")


async def cmd_memory(agent: RomihAgent):
    """عرض الذاكرة"""
    if not agent.memory:
        print("❌ الذاكرة غير مفعلة (وكيل فرعي)")
        return
    stats = agent.memory.long_term.get_stats()
    print(f"📚 الذاكرة: {stats['total']} عنصر")
    print(f"   التصنيفات: {stats['categories']}")
    recent = agent.memory.long_term.get_recent(5)
    if recent:
        print("\n📝 آخر المضاف:")
        for item in recent:
            print(f"  [{item.category}] {item.content[:80]}...")


async def cmd_agents(agent: RomihAgent):
    """عرض الوكلاء الفرعيين"""
    if not agent.swarm:
        print("❌ الوكلاء الفرعيون غير مفعلين (وكيل فرعي)")
        return
    agents = agent.swarm.list_agents()
    print(f"🐝 وكلاء Romih: {len(agents)}")
    for a in agents:
        print(f"  🤖 {a['name']}: {a['role']} ({a['model']}) — {a['status']}")


async def cmd_delegate(agent: RomihAgent, agent_name: str, task: str):
    """تفويض مهمة لوكيل فرعي"""
    if not agent.swarm:
        print("❌ الوكلاء الفرعيون غير مفعلين")
        return
    print(f"📨 تفويض لـ {agent_name}...")
    result = await agent.swarm.delegate(agent_name, task)
    print(f"\n{agent_name}: {result}")


def main():
    parser = argparse.ArgumentParser(
        description="Romih Agent — وكيلك الذكي",
        usage="romih <command> [args]"
    )
    sub = parser.add_subparsers(dest="command", help="الأوامر")

    # ask
    p_ask = sub.add_parser("ask", help="اسأل Romih")
    p_ask.add_argument("question", nargs="+", help="السؤال")
    p_ask.add_argument("--local", action="store_true", help="نموذج محلي فقط")

    # build
    p_build = sub.add_parser("build", help="ابني شيء")
    p_build.add_argument("description", nargs="+", help="وصف ما تريد بناءه")

    # status
    sub.add_parser("status", help="حالة الوكيل")

    # tools
    sub.add_parser("tools", help="الأدوات المتاحة")

    # memory
    sub.add_parser("memory", help="الذاكرة")

    # agents
    sub.add_parser("agents", help="الوكلاء الفرعيون")

    # delegate
    p_del = sub.add_parser("delegate", help="فوض وكيل فرعي")
    p_del.add_argument("agent", help="اسم الوكيل")
    p_del.add_argument("task", nargs="+", help="المهمة")

    # interactive
    sub.add_parser("chat", help="محادثة تفاعلية")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    print_banner()

    async def run():
        agent = RomihAgent(AgentConfig(name="محمد"))

        if args.command == "ask":
            question = " ".join(args.question)
            await cmd_ask(agent, question, local=args.local)
        elif args.command == "build":
            desc = " ".join(args.description)
            await cmd_build(agent, desc)
        elif args.command == "status":
            await cmd_status(agent)
        elif args.command == "tools":
            cmd_tools()
        elif args.command == "memory":
            await cmd_memory(agent)
        elif args.command == "agents":
            await cmd_agents(agent)
        elif args.command == "delegate":
            task = " ".join(args.task)
            await cmd_delegate(agent, args.agent, task)
        elif args.command == "chat":
            await interactive_chat(agent)

    asyncio.run(run())


async def interactive_chat(agent: RomihAgent):
    """محادثة تفاعلية"""
    print("💬 محادثة Romih Agent — اكتب 'خروج' للإنهاء\n")
    while True:
        try:
            msg = input("👤 أنت: ").strip()
            if not msg:
                continue
            if msg.lower() in ("خروج", "exit", "quit", "q"):
                print("👋 مع السلامة!")
                break
            if msg.lower() == "حالة":
                await cmd_status(agent)
                continue
            if msg.lower() == "أدوات":
                cmd_tools()
                continue
            if msg.lower() == "وكلاء":
                await cmd_agents(agent)
                continue

            print("🧠 ", end="", flush=True)
            response = await agent.chat(msg)
            print(f"\n🤖 Romih: {response}\n")
        except KeyboardInterrupt:
            print("\n👋 مع السلامة!")
            break
        except Exception as e:
            print(f"\n❌ خطأ: {e}\n")


if __name__ == "__main__":
    main()
