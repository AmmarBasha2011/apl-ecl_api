"""مولّد تلقائياً — مكتبة ecl_api لـ APL.

مكتبة ecl_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecl_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECL_API_FUNCS = {
    "يكل_ابي_يكل_ECL": "ecl_api.ecl.ECL",
    "يكل_ابي_يكل_ECL_بوست": "ecl_api.ecl.ECL.post",
    "يكل_ابي_يكل_ECL_تشيك_سيرفير": "ecl_api.ecl.ECL.check_server",
    "يكل_ابي_يكل_ECL_جلب_اكتيف_سيرفير": "ecl_api.ecl.ECL.get_active_server",
    "يكل_ابي_يكل_ECL_جلب_ينتري": "ecl_api.ecl.ECL.get_entry",
    "يكل_ابي_يكل_ECL_جينيرات_سالت": "ecl_api.ecl.ECL.generate_salt",
    "يكل_ابي_يكل_ECL_سيجناتور": "ecl_api.ecl.ECL.signature",
    "يكل_ابي_يكل_ECL_سيرتش": "ecl_api.ecl.ECL.search",
    "يكل_ابي_يكل_ينتري_ECL_ينتري": "ecl_api.ecl_entry.ECLEntry",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_أضف_اتاتشمينت": "ecl_api.ecl_entry.ECLEntry.add_attachment",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_أضف_يماج": "ecl_api.ecl_entry.ECLEntry.add_image",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_شو": "ecl_api.ecl_entry.ECLEntry.show",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_ضبط_اوثور": "ecl_api.ecl_entry.ECLEntry.set_author",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_ضبط_فورم_يليمينتس": "ecl_api.ecl_entry.ECLEntry.set_form_elements",
    "يكل_ابي_يكل_ينتري_ECL_ينتري_ضبط_قيمة": "ecl_api.ecl_entry.ECLEntry.set_value",
}

ECL_API_CONSTS = {
}

IMPORT_MODULES = ['ecl_api', 'ecl_api.ecl', 'ecl_api.ecl_entry']
IMPORT_CHECK = r"(?<![\w.])(?:ecl_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECL_API_HELP = [
    "# ecl_api - مكتبة ecl_api للغة APL",
]

_ECL_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecl_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECL_API_CONSTS:
        return ECL_API_CONSTS[word]
    if word in ECL_API_FUNCS:
        return ECL_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECL_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECL_API_TOKEN.sub(_ecl_api_replace, text)
