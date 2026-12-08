"""مولّد تلقائياً — مكتبة mrlee لـ APL.

مكتبة simplekit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplekit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MRLEE_FUNCS = {
    "سيمبليكيت_ملف_وتيلس_جلب_يكستينسيون": "simplekit.file_utils.get_extension",
    "سيمبليكيت_ملف_وتيلس_ريدفيل": "simplekit.file_utils.readfile",
    "سيمبليكيت_ملف_وتيلس_وريتيفيل": "simplekit.file_utils.writefile",
    "سيمبليكيت_نص_تولس_تيمبلاتير": "simplekit.text_tools.Templater",
    "سيمبليكيت_نص_تولس_تيمبلاتير_ريبلاك": "simplekit.text_tools.Templater.replace",
    "سيمبليكيت_نص_تولس_تيمبلاتير_فورمات": "simplekit.text_tools.Templater.format",
    "سيمبليكيت_نص_تولس_كومينت": "simplekit.text_tools.comment",
    "سيمبليكيت_نص_وتيلس_جمّع": "simplekit.string_utils.group",
    "سيمبليكيت_نص_وتيلس_جيتيندينت": "simplekit.string_utils.getindent",
    "سيمبليكيت_نص_وتيلس_ماتشستر": "simplekit.string_utils.matchstr",
    "سيمبليكيت_نص_وتيلس_مجيت": "simplekit.string_utils.mget",
}

MRLEE_CONSTS = {
}

IMPORT_MODULES = ['simplekit', 'simplekit.file_utils', 'simplekit.string_utils', 'simplekit.text_tools']
IMPORT_CHECK = r"(?<![\w.])(?:simplekit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MRLEE_HELP = [
    "# mrlee - مكتبة simplekit للغة APL",
]

_MRLEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mrlee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MRLEE_CONSTS:
        return MRLEE_CONSTS[word]
    if word in MRLEE_FUNCS:
        return MRLEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MRLEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MRLEE_TOKEN.sub(_mrlee_replace, text)
