"""مولّد تلقائياً — مكتبة delegator_py لـ APL.

مكتبة delegator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delegator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELEGATOR_PY_FUNCS = {
    "ديليجاتور_بيد_يكسيستس": "delegator.pid_exists",
    "ديليجاتور_سلسلة": "delegator.chain",
    "ديليجاتور_شغّل": "delegator.run",
    "ديليجاتور_كوماند": "delegator.Command",
    "ديليجاتور_كوماند_بلوك": "delegator.Command.block",
    "ديليجاتور_كوماند_بيب": "delegator.Command.pipe",
    "ديليجاتور_كوماند_تيرمينات": "delegator.Command.terminate",
    "ديليجاتور_كوماند_سيند": "delegator.Command.send",
    "ديليجاتور_كوماند_شغّل": "delegator.Command.run",
    "ديليجاتور_كوماند_كيل": "delegator.Command.kill",
    "ديليجاتور_كوماند_يكسبيكت": "delegator.Command.expect",
}

DELEGATOR_PY_CONSTS = {
    "ديليجاتور_مهلة": "delegator.TIMEOUT",
}

IMPORT_MODULES = ['delegator']
IMPORT_CHECK = r"(?<![\w.])(?:delegator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELEGATOR_PY_HELP = [
    "# delegator_py - مكتبة delegator للغة APL",
]

_DELEGATOR_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _delegator_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELEGATOR_PY_CONSTS:
        return DELEGATOR_PY_CONSTS[word]
    if word in DELEGATOR_PY_FUNCS:
        return DELEGATOR_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELEGATOR_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELEGATOR_PY_TOKEN.sub(_delegator_py_replace, text)
