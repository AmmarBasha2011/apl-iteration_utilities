"""مولّد تلقائياً — مكتبة iteration_utilities لـ APL.

مكتبة iteration_utilities للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iteration_utilities، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITERATION_UTILITIES_FUNCS = {
    "يتيراتيون_وتيليتيس_ابليفونك": "iteration_utilities.applyfunc",
    "يتيراتيون_وتيليتيس_الترتيب": "iteration_utilities.nth",
    "يتيراتيون_وتيليتيس_بارتيال": "iteration_utilities.partial",
    "يتيراتيون_وتيليتيس_باكيد": "iteration_utilities.packed",
    "يتيراتيون_وتيليتيس_تخلل": "iteration_utilities.intersperse",
    "يتيراتيون_وتيليتيس_تشينيد": "iteration_utilities.chained",
    "يتيراتيون_وتيليتيس_تكرار_يكسيبت": "iteration_utilities.iter_except",
    "يتيراتيون_وتيليتيس_جدولة": "iteration_utilities.tabulate",
    "يتيراتيون_وتيليتيس_جراوبير": "iteration_utilities.grouper",
    "يتيراتيون_وتيليتيس_دوبليكاتيس": "iteration_utilities.duplicates",
    "يتيراتيون_وتيليتيس_ديبفلاتين": "iteration_utilities.deepflatten",
    "يتيراتيون_وتيليتيس_راكم": "iteration_utilities.accumulate",
    "يتيراتيون_وتيليتيس_راوندروبين": "iteration_utilities.roundrobin",
    "يتيراتيون_وتيليتيس_ريبليكات": "iteration_utilities.replicate",
    "يتيراتيون_وتيليتيس_ستارفيلتير": "iteration_utilities.starfilter",
    "يتيراتيون_وتيليتيس_سوكسيسيف": "iteration_utilities.successive",
    "يتيراتيون_وتيليتيس_سيديفيكتس": "iteration_utilities.sideeffects",
    "يتيراتيون_وتيليتيس_سين": "iteration_utilities.Seen",
    "يتيراتيون_وتيليتيس_سين_يحتوي_أضف": "iteration_utilities.Seen.contains_add",
    "يتيراتيون_وتيليتيس_عنصر_يدكس_مفتاح": "iteration_utilities.ItemIdxKey",
    "يتيراتيون_وتيليتيس_فريد_جوستسين": "iteration_utilities.unique_justseen",
    "يتيراتيون_وتيليتيس_فريد_يفيرسين": "iteration_utilities.unique_everseen",
    "يتيراتيون_وتيليتيس_فليب": "iteration_utilities.flip",
    "يتيراتيون_وتيليتيس_قسّم": "iteration_utilities.split",
    "يتيراتيون_وتيليتيس_قيّد": "iteration_utilities.clamp",
    "يتيراتيون_وتيليتيس_كومبليمينت": "iteration_utilities.complement",
    "يتيراتيون_وتيليتيس_كونستانت": "iteration_utilities.constant",
    "يتيراتيون_وتيليتيس_ميرج": "iteration_utilities.merge",
}

ITERATION_UTILITIES_CONSTS = {
}

IMPORT_MODULES = ['iteration_utilities']
IMPORT_CHECK = r"(?<![\w.])(?:iteration_utilities)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITERATION_UTILITIES_HELP = [
    "# iteration_utilities - مكتبة iteration_utilities للغة APL",
]

_ITERATION_UTILITIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iteration_utilities_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITERATION_UTILITIES_CONSTS:
        return ITERATION_UTILITIES_CONSTS[word]
    if word in ITERATION_UTILITIES_FUNCS:
        return ITERATION_UTILITIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITERATION_UTILITIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITERATION_UTILITIES_TOKEN.sub(_iteration_utilities_replace, text)
