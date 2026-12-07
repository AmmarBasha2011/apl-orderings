"""مولّد تلقائياً — مكتبة orderings لـ APL.

مكتبة orderings للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية orderings، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ORDERINGS_FUNCS = {
    "ورديرينجس_تيبينج_بارتيال_جريتير": "orderings.typing.PartialGreater",
    "ورديرينجس_تيبينج_بارتيال_جريتير_ور_يكوال": "orderings.typing.PartialGreaterOrEqual",
    "ورديرينجس_تيبينج_بارتيال_صارم_ورديريد": "orderings.typing.PartialStrictOrdered",
    "ورديرينجس_تيبينج_بارتيال_ليس": "orderings.typing.PartialLess",
    "ورديرينجس_تيبينج_بارتيال_ليس_ور_يكوال": "orderings.typing.PartialLessOrEqual",
    "ورديرينجس_تيبينج_بارتيال_لينينت_ورديريد": "orderings.typing.PartialLenientOrdered",
    "ورديرينجس_تيبينج_بارتيال_ورديريد": "orderings.typing.PartialOrdered",
    "ورديرينجس_تيبينج_جريتير": "orderings.typing.Greater",
    "ورديرينجس_تيبينج_جريتير_ور_يكوال": "orderings.typing.GreaterOrEqual",
    "ورديرينجس_تيبينج_صارم_ورديريد": "orderings.typing.StrictOrdered",
    "ورديرينجس_تيبينج_ليس": "orderings.typing.Less",
    "ورديرينجس_تيبينج_ليس_ور_يكوال": "orderings.typing.LessOrEqual",
    "ورديرينجس_تيبينج_لينينت_ورديريد": "orderings.typing.LenientOrdered",
    "ورديرينجس_تيبينج_ورديريد": "orderings.typing.Ordered",
    "ورديرينجس_كور_بارتيال_كومبار": "orderings.core.PartialCompare",
    "ورديرينجس_كور_بارتيال_كومبار_بارتيال_كومبار": "orderings.core.PartialCompare.partial_compare",
    "ورديرينجس_كور_كومبار": "orderings.core.Compare",
    "ورديرينجس_كور_كومبار_2": "orderings.core.compare",
    "ورديرينجس_كور_كومبار_كومبار": "orderings.core.Compare.compare",
    "ورديرينجس_كور_هل_كومبار": "orderings.core.is_compare",
    "ورديرينجس_كور_ورديرينج": "orderings.core.Ordering",
    "ورديرينجس_كور_ورديرينج_هل_جريتير": "orderings.core.Ordering.is_greater",
    "ورديرينجس_كور_ورديرينج_هل_جريتير_ور_يكوال": "orderings.core.Ordering.is_greater_or_equal",
    "ورديرينجس_كور_ورديرينج_هل_ليس": "orderings.core.Ordering.is_less",
    "ورديرينجس_كور_ورديرينج_هل_ليس_ور_يكوال": "orderings.core.Ordering.is_less_or_equal",
    "ورديرينجس_كور_ورديرينج_هل_نوت_يكوال": "orderings.core.Ordering.is_not_equal",
    "ورديرينجس_كور_ورديرينج_هل_يكوال": "orderings.core.Ordering.is_equal",
}

ORDERINGS_CONSTS = {
}

IMPORT_MODULES = ['orderings', 'orderings.core', 'orderings.typing']
IMPORT_CHECK = r"(?<![\w.])(?:orderings)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ORDERINGS_HELP = [
    "# orderings - مكتبة orderings للغة APL",
]

_ORDERINGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _orderings_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ORDERINGS_CONSTS:
        return ORDERINGS_CONSTS[word]
    if word in ORDERINGS_FUNCS:
        return ORDERINGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ORDERINGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ORDERINGS_TOKEN.sub(_orderings_replace, text)
