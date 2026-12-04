"""مولّد تلقائياً — مكتبة yarg لـ APL.

مكتبة yarg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yarg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YARG_FUNCS = {
    "يارج_بارس_باكاج": "yarg.parse.Package",
    "يارج_بارس_لاتيست_وبداتيد_باكاجيس": "yarg.parse.latest_updated_packages",
    "يارج_بارس_نيويست_باكاجيس": "yarg.parse.newest_packages",
    "يارج_باكاج_باكاج": "yarg.package.Package",
    "يارج_باكاج_باكاج_ريليس": "yarg.package.Package.release",
    "يارج_باكاج_جسون_2_باكاج": "yarg.package.json2package",
    "يارج_ريليس_ريليس": "yarg.release.Release",
    "يارج_كلينت_جلب": "yarg.client.get",
    "يارج_يكسيبتيونس_HTTP_خطأ": "yarg.exceptions.HTTPError",
    "يارج_يكسيبتيونس_يارج_استثناء": "yarg.exceptions.YargException",
}

YARG_CONSTS = {
}

IMPORT_MODULES = ['yarg', 'yarg.client', 'yarg.exceptions', 'yarg.package', 'yarg.parse', 'yarg.release']
IMPORT_CHECK = r"(?<![\w.])(?:yarg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YARG_HELP = [
    "# yarg - مكتبة yarg للغة APL",
]

_YARG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yarg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YARG_CONSTS:
        return YARG_CONSTS[word]
    if word in YARG_FUNCS:
        return YARG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YARG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YARG_TOKEN.sub(_yarg_replace, text)
