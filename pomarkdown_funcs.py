"""مولّد تلقائياً — مكتبة pomarkdown لـ APL.

مكتبة pomarkdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pomarkdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POMARKDOWN_FUNCS = {
    "بوماركدون_ابي_ماركدون_تشيك_لوكال_دير_يماج_لينك_ماركدون": "pomarkdown.api.markdown.check_local_dir_image_link_markdown",
    "بوماركدون_ابي_ماركدون_ماركدون_لينك_يماج_إلى_أساس_64": "pomarkdown.api.markdown.markdown_link_image_to_base64",
    "بوماركدون_ابي_ماركدون_يكسيل_2_ماركدون": "pomarkdown.api.markdown.excel2markdown",
    "بوماركدون_كور_ماركدون_نوع_مين_ماركدون": "pomarkdown.core.MarkdownType.MainMarkdown",
    "بوماركدون_كور_ماركدون_نوع_مين_ماركدون_تشيك_لوكال_دير_يماج_لينك_ماركدون": "pomarkdown.core.MarkdownType.MainMarkdown.check_local_dir_image_link_markdown",
    "بوماركدون_كور_ماركدون_نوع_مين_ماركدون_ماركدون_لينك_يماج_إلى_أساس_64": "pomarkdown.core.MarkdownType.MainMarkdown.markdown_link_image_to_base64",
    "بوماركدون_كور_ماركدون_نوع_مين_ماركدون_يكسيل_2_ماركدون": "pomarkdown.core.MarkdownType.MainMarkdown.excel2markdown",
}

POMARKDOWN_CONSTS = {
}

IMPORT_MODULES = ['pomarkdown', 'pomarkdown.api.markdown', 'pomarkdown.core.MarkdownType']
IMPORT_CHECK = r"(?<![\w.])(?:pomarkdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POMARKDOWN_HELP = [
    "# pomarkdown - مكتبة pomarkdown للغة APL",
]

_POMARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pomarkdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POMARKDOWN_CONSTS:
        return POMARKDOWN_CONSTS[word]
    if word in POMARKDOWN_FUNCS:
        return POMARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POMARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POMARKDOWN_TOKEN.sub(_pomarkdown_replace, text)
