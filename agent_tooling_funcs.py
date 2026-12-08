"""مولّد تلقائياً — مكتبة agent_tooling لـ APL.

مكتبة agent_tooling للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agent_tooling، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENT_TOOLING_FUNCS = {
    "اجينت_تولينج_تول_ديسكوفيري_ديسكوفير_تولس": "agent_tooling.tool_discovery.discover_tools",
    "اجينت_تولينج_تول_ديسكوفيري_يمبورت_سوبمودوليس": "agent_tooling.tool_discovery.import_submodules",
    "اجينت_تولينج_وبيني_كلينت_افتح_AI_تولينج": "agent_tooling.openai_client.OpenAITooling",
    "اجينت_تولينج_وبيني_كلينت_افتح_AI_تولينج_استدعاء_تولس": "agent_tooling.openai_client.OpenAITooling.call_tools",
    "اجينت_تولينج_وبيني_كلينت_وبيني_فورمات_تولس": "agent_tooling.openai_client.openai_format_tools",
    "اجينت_تولينج_ولاما_كلينت_ولاما_تولينج": "agent_tooling.ollama_client.OllamaTooling",
    "اجينت_تولينج_ولاما_كلينت_ولاما_تولينج_استدعاء_تولس": "agent_tooling.ollama_client.OllamaTooling.call_tools",
    "اجينت_تولينج_ولاما_كلينت_ولاما_فورمات_تولس": "agent_tooling.ollama_client.ollama_format_tools",
}

AGENT_TOOLING_CONSTS = {
}

IMPORT_MODULES = ['agent_tooling', 'agent_tooling.ollama_client', 'agent_tooling.openai_client', 'agent_tooling.tool', 'agent_tooling.tool_discovery']
IMPORT_CHECK = r"(?<![\w.])(?:agent_tooling)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENT_TOOLING_HELP = [
    "# agent_tooling - مكتبة agent_tooling للغة APL",
]

_AGENT_TOOLING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agent_tooling_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENT_TOOLING_CONSTS:
        return AGENT_TOOLING_CONSTS[word]
    if word in AGENT_TOOLING_FUNCS:
        return AGENT_TOOLING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENT_TOOLING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENT_TOOLING_TOKEN.sub(_agent_tooling_replace, text)
