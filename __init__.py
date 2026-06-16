"""
Romih Agent — أفضل وكيل ذكاء اصطناعي في العالم
=================================================
Core + Safety Shield + Multi-Model + Auto Router
صُمم في مكة المكرمة 🇸🇦
"""

from core.agent import RomihAgent, AgentConfig, Message
from safety.shield import SafetyShield, SecretsVault
from models.connectors import OllamaConnector, OpenRouterConnector, AutoRouter

__version__ = "0.1.0"
__author__ = "Mohamed Romih & Rabie"
