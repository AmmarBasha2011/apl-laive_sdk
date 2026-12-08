"""مولّد تلقائياً — مكتبة laive_sdk لـ APL.

مكتبة laive للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية laive، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAIVE_SDK_FUNCS = {
    "ليف_سدك_باتش_وبلود_ريسبونس": "laive.sdk.BatchUploadResponse",
    "ليف_سدك_كويري_ريسبونس": "laive.sdk.QueryResponse",
    "ليف_سدك_كويري_ريسبونس_بريتيبرينت": "laive.sdk.QueryResponse.prettyprint",
    "ليف_سدك_ليف_كلينت": "laive.sdk.LaiveClient",
    "ليف_سدك_ليف_كلينت_إنشاء_فاولت": "laive.sdk.LaiveClient.create_vault",
    "ليف_سدك_ليف_كلينت_احذف_فاولت": "laive.sdk.LaiveClient.delete_vault",
    "ليف_سدك_ليف_كلينت_جلب_تاسك_ستاتوس": "laive.sdk.LaiveClient.get_task_status",
    "ليف_سدك_ليف_كلينت_جلب_فاولت": "laive.sdk.LaiveClient.get_vault",
    "ليف_سدك_ليف_كلينت_جلب_فاولتس": "laive.sdk.LaiveClient.get_vaults",
    "ليف_سدك_ليف_كلينت_كويري": "laive.sdk.LaiveClient.query",
    "ليف_سدك_ليف_كلينت_وبلود_فيليس": "laive.sdk.LaiveClient.upload_files",
}

LAIVE_SDK_CONSTS = {
}

IMPORT_MODULES = ['laive', 'laive.sdk']
IMPORT_CHECK = r"(?<![\w.])(?:laive)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAIVE_SDK_HELP = [
    "# laive_sdk - مكتبة laive للغة APL",
]

_LAIVE_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _laive_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAIVE_SDK_CONSTS:
        return LAIVE_SDK_CONSTS[word]
    if word in LAIVE_SDK_FUNCS:
        return LAIVE_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAIVE_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAIVE_SDK_TOKEN.sub(_laive_sdk_replace, text)
