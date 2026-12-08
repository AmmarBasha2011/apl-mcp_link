"""مولّد تلقائياً — مكتبة mcp_link لـ APL.

مكتبة mcp_link للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_link، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_LINK_FUNCS = {
    "مكب_لينك_إعداد_احذف_سيرفير": "mcp_link.config.remove_server",
    "مكب_لينك_إعداد_بويلد_سيرفير_ينتري": "mcp_link.config.build_server_entry",
    "مكب_لينك_إعداد_جلب_ينستاليد": "mcp_link.config.get_installed",
    "مكب_لينك_إعداد_ديتيكت_كلينتس": "mcp_link.config.detect_clients",
    "مكب_لينك_إعداد_قائمة_كل_ينستاليد": "mcp_link.config.list_all_installed",
    "مكب_لينك_إعداد_ينستال_سيرفير": "mcp_link.config.install_server",
    "مكب_لينك_ريجيستري_جلب_سيرفير": "mcp_link.registry.get_server",
    "مكب_لينك_ريجيستري_سيرتش_سيرفيرس": "mcp_link.registry.search_servers",
    "مكب_لينك_ريجيستري_قائمة_حسب_كاتيجوري": "mcp_link.registry.list_by_category",
}

MCP_LINK_CONSTS = {
}

IMPORT_MODULES = ['mcp_link', 'mcp_link.config', 'mcp_link.registry']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_link)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_LINK_HELP = [
    "# mcp_link - مكتبة mcp_link للغة APL",
]

_MCP_LINK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_link_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_LINK_CONSTS:
        return MCP_LINK_CONSTS[word]
    if word in MCP_LINK_FUNCS:
        return MCP_LINK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_LINK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_LINK_TOKEN.sub(_mcp_link_replace, text)
