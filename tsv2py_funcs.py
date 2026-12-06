"""مولّد تلقائياً — مكتبة tsv2py لـ APL.

مكتبة tsv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tsv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TSV2PY_FUNCS = {
    "تسف_كبو_فيتوريس_يملك_افكس_2": "tsv.cpu_features.has_avx2",
    "تسف_هيلبير_أنواع_إلى_فورمات_نص": "tsv.helper.types_to_format_str",
    "تسف_هيلبير_اوتو_ديتيكت_بارسير": "tsv.helper.AutoDetectParser",
    "تسف_هيلبير_بارسير": "tsv.helper.Parser",
    "تسف_هيلبير_بارسير_بارس_ريكورد": "tsv.helper.Parser.parse_record",
    "تسف_هيلبير_بارسير_بارس_سطر": "tsv.helper.Parser.parse_line",
    "تسف_هيلبير_بارسير_بارس_ملف": "tsv.helper.Parser.parse_file",
    "تسف_هيلبير_جينيرات_قيمة": "tsv.helper.generate_value",
    "تسف_هيلبير_جينيراتور": "tsv.helper.Generator",
    "تسف_هيلبير_جينيراتور_جينيرات_ريكورد": "tsv.helper.Generator.generate_record",
    "تسف_هيلبير_جينيراتور_جينيرات_سطر": "tsv.helper.Generator.generate_line",
    "تسف_هيلبير_جينيراتور_جينيرات_ملف": "tsv.helper.Generator.generate_file",
    "تسف_هيلبير_نوع_إلى_فورمات_حرف": "tsv.helper.type_to_format_char",
    "تسف_هيلبير_هل_اتحاد_ليك": "tsv.helper.is_union_like",
    "تسف_هيلبير_ونيسكاب": "tsv.helper.unescape",
    "تسف_هيلبير_يسكاب": "tsv.helper.escape",
}

TSV2PY_CONSTS = {
}

IMPORT_MODULES = ['parser', 'tsv', 'tsv.cpu_features', 'tsv.helper']
IMPORT_CHECK = r"(?<![\w.])(?:tsv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TSV2PY_HELP = [
    "# tsv2py - مكتبة tsv للغة APL",
]

_TSV2PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tsv2py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TSV2PY_CONSTS:
        return TSV2PY_CONSTS[word]
    if word in TSV2PY_FUNCS:
        return TSV2PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TSV2PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TSV2PY_TOKEN.sub(_tsv2py_replace, text)
