"""مولّد تلقائياً — مكتبة simple_icd_10_cm لـ APL.

مكتبة simple_icd_10_cm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simple_icd_10_cm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLE_ICD_10_CM_FUNCS = {
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_أضف_دوت": "simple_icd_10_cm.simple_icd_10_cm.add_dot",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_احذف_دوت": "simple_icd_10_cm.simple_icd_10_cm.remove_dot",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_تشانج_فيرسيون": "simple_icd_10_cm.simple_icd_10_cm.change_version",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_انسيستورس": "simple_icd_10_cm.simple_icd_10_cm.get_ancestors",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_بارينت": "simple_icd_10_cm.simple_icd_10_cm.get_parent",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_تشيلدرين": "simple_icd_10_cm.simple_icd_10_cm.get_children",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_ديسكريبتيون": "simple_icd_10_cm.simple_icd_10_cm.get_description",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_ديسيندانتس": "simple_icd_10_cm.simple_icd_10_cm.get_descendants",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_سيفين_تشر_ديف": "simple_icd_10_cm.simple_icd_10_cm.get_seven_chr_def",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_سيفين_تشر_نوت": "simple_icd_10_cm.simple_icd_10_cm.get_seven_chr_note",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_فهرس": "simple_icd_10_cm.simple_icd_10_cm.get_index",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_فول_بيانات": "simple_icd_10_cm.simple_icd_10_cm.get_full_data",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_كل_كوديس": "simple_icd_10_cm.simple_icd_10_cm.get_all_codes",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_كود_أول": "simple_icd_10_cm.simple_icd_10_cm.get_code_first",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_كود_السو": "simple_icd_10_cm.simple_icd_10_cm.get_code_also",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_نوتيس": "simple_icd_10_cm.simple_icd_10_cm.get_notes",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_نيريست_كومون_انسيستور": "simple_icd_10_cm.simple_icd_10_cm.get_nearest_common_ancestor",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_وس_اديتيونال_كود": "simple_icd_10_cm.simple_icd_10_cm.get_use_additional_code",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_يكسكلوديس_1": "simple_icd_10_cm.simple_icd_10_cm.get_excludes1",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_يكسكلوديس_2": "simple_icd_10_cm.simple_icd_10_cm.get_excludes2",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_ينكلوديس": "simple_icd_10_cm.simple_icd_10_cm.get_includes",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_جلب_ينكلوسيون_تيرم": "simple_icd_10_cm.simple_icd_10_cm.get_inclusion_term",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_انسيستور": "simple_icd_10_cm.simple_icd_10_cm.is_ancestor",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_بلوك": "simple_icd_10_cm.simple_icd_10_cm.is_block",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_تشابتير": "simple_icd_10_cm.simple_icd_10_cm.is_chapter",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_تشابتير_ور_بلوك": "simple_icd_10_cm.simple_icd_10_cm.is_chapter_or_block",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_ديسيندانت": "simple_icd_10_cm.simple_icd_10_cm.is_descendant",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_سوبكاتيجوري": "simple_icd_10_cm.simple_icd_10_cm.is_subcategory",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_فاليد_عنصر": "simple_icd_10_cm.simple_icd_10_cm.is_valid_item",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_كاتيجوري": "simple_icd_10_cm.simple_icd_10_cm.is_category",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_كاتيجوري_ور_سوبكاتيجوري": "simple_icd_10_cm.simple_icd_10_cm.is_category_or_subcategory",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_ليف": "simple_icd_10_cm.simple_icd_10_cm.is_leaf",
    "سيمبل_يكد_10_كم_سيمبل_يكد_10_كم_هل_يكستينديد_سوبكاتيجوري": "simple_icd_10_cm.simple_icd_10_cm.is_extended_subcategory",
}

SIMPLE_ICD_10_CM_CONSTS = {
}

IMPORT_MODULES = ['simple_icd_10_cm', 'simple_icd_10_cm.simple_icd_10_cm']
IMPORT_CHECK = r"(?<![\w.])(?:simple_icd_10_cm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLE_ICD_10_CM_HELP = [
    "# simple_icd_10_cm - مكتبة simple_icd_10_cm للغة APL",
]

_SIMPLE_ICD_10_CM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simple_icd_10_cm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLE_ICD_10_CM_CONSTS:
        return SIMPLE_ICD_10_CM_CONSTS[word]
    if word in SIMPLE_ICD_10_CM_FUNCS:
        return SIMPLE_ICD_10_CM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLE_ICD_10_CM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLE_ICD_10_CM_TOKEN.sub(_simple_icd_10_cm_replace, text)
