"""مولّد تلقائياً — مكتبة langchain_sarvam_integration لـ APL.

مكتبة sarvam للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sarvam، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_SARVAM_INTEGRATION_FUNCS = {
    "سارفام_تشات_لم_سارفام_LLM": "sarvam.chat.llm.SarvamLLM",
    "سارفام_تشات_لم_سارفام_LLM_موديل_بوست_ينيت": "sarvam.chat.llm.SarvamLLM.model_post_init",
    "سارفام_تشات_لم_سارفام_LLM_ينفوك": "sarvam.chat.llm.SarvamLLM.ainvoke",
    "سارفام_تشات_موديل_سارفام_تشات": "sarvam.chat.model.SarvamChat",
    "سارفام_تشات_موديل_سارفام_تشات_بيند_تولس": "sarvam.chat.model.SarvamChat.bind_tools",
    "سارفام_تشات_موديل_سارفام_تشات_موديل_بوست_ينيت": "sarvam.chat.model.SarvamChat.model_post_init",
    "سارفام_تشات_موديل_سارفام_تشات_ينفوك": "sarvam.chat.model.SarvamChat.ainvoke",
    "سارفام_تشات_وتيلس_بارس_جسون_ريسبونس": "sarvam.chat.utils.parse_json_response",
    "سارفام_تشات_وتيلس_بارس_ستروكتوريد_اوتبوت": "sarvam.chat.utils.parse_structured_output",
    "سارفام_تشات_وتيلس_يكستراكت_بعد_ثينك": "sarvam.chat.utils.extract_after_think",
    "سارفام_تشات_وتيلس_يكستراكت_جسون": "sarvam.chat.utils.extract_json",
}

LANGCHAIN_SARVAM_INTEGRATION_CONSTS = {
}

IMPORT_MODULES = ['sarvam', 'sarvam.chat.llm', 'sarvam.chat.model', 'sarvam.chat.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sarvam)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_SARVAM_INTEGRATION_HELP = [
    "# langchain_sarvam_integration - مكتبة sarvam للغة APL",
]

_LANGCHAIN_SARVAM_INTEGRATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_sarvam_integration_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_SARVAM_INTEGRATION_CONSTS:
        return LANGCHAIN_SARVAM_INTEGRATION_CONSTS[word]
    if word in LANGCHAIN_SARVAM_INTEGRATION_FUNCS:
        return LANGCHAIN_SARVAM_INTEGRATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_SARVAM_INTEGRATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_SARVAM_INTEGRATION_TOKEN.sub(_langchain_sarvam_integration_replace, text)
