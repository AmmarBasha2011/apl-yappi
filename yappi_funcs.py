"""مولّد تلقائياً — مكتبة yappi لـ APL.

مكتبة yappi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yappi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAPPI_FUNCS = {
    "يابي_Y_إحصاءات": "yappi.YStats",
    "يابي_Y_إحصاءات_ألحق": "yappi.YStats.append",
    "يابي_Y_إحصاءات_اسحب": "yappi.YStats.pop",
    "يابي_Y_إحصاءات_امسح": "yappi.YStats.clear",
    "يابي_Y_إحصاءات_جلب": "yappi.YStats.get",
    "يابي_Y_إحصاءات_رتّب": "yappi.YStats.sort",
    "يابي_Y_إحصاءات_عدد": "yappi.YStats.count",
    "يابي_Y_إحصاءات_يمبتي": "yappi.YStats.empty",
    "يابي_Y_إحصاءات_ينديكسابل": "yappi.YStatsIndexable",
    "يابي_Y_إحصاءات_ينديكسابل_ألحق": "yappi.YStatsIndexable.append",
    "يابي_Y_إحصاءات_ينديكسابل_اسحب": "yappi.YStatsIndexable.pop",
    "يابي_Y_إحصاءات_ينديكسابل_امسح": "yappi.YStatsIndexable.clear",
    "يابي_Y_تشيلد_فونك_إحصاءات": "yappi.YChildFuncStats",
    "يابي_Y_تشيلد_فونك_إحصاءات_برينت_كل": "yappi.YChildFuncStats.print_all",
    "يابي_Y_تشيلد_فونك_إحصاءات_رتّب": "yappi.YChildFuncStats.sort",
    "يابي_Y_تشيلد_فونك_إحصاءات_ستريب_ديرس": "yappi.YChildFuncStats.strip_dirs",
    "يابي_Y_تشيلد_فونك_حالة": "yappi.YChildFuncStat",
    "يابي_Y_ثريد_إحصاءات": "yappi.YThreadStats",
    "يابي_Y_ثريد_حالة": "yappi.YThreadStat",
    "يابي_Y_جرينليت_إحصاءات": "yappi.YGreenletStats",
    "يابي_Y_جرينليت_حالة": "yappi.YGreenletStat",
    "يابي_Y_حالة": "yappi.YStat",
    "يابي_Y_فونك_إحصاءات": "yappi.YFuncStats",
    "يابي_Y_فونك_إحصاءات_أضف": "yappi.YFuncStats.add",
    "يابي_Y_فونك_إحصاءات_برينت_كل": "yappi.YFuncStats.print_all",
    "يابي_Y_فونك_إحصاءات_جلب": "yappi.YFuncStats.get",
    "يابي_Y_فونك_إحصاءات_ديبوج_برينت": "yappi.YFuncStats.debug_print",
    "يابي_Y_فونك_إحصاءات_رتّب": "yappi.YFuncStats.sort",
    "يابي_Y_فونك_إحصاءات_ساف": "yappi.YFuncStats.save",
    "يابي_Y_فونك_إحصاءات_ستريب_ديرس": "yappi.YFuncStats.strip_dirs",
    "يابي_Y_فونك_حالة": "yappi.YFuncStat",
    "يابي_Y_فونك_حالة_ستريب_ديرس": "yappi.YFuncStat.strip_dirs",
    "يابي_Y_فونك_حالة_هل_ريكورسيف": "yappi.YFuncStat.is_recursive",
    "يابي_إيقاف": "yappi.stop",
    "يابي_امسح_إحصاءات": "yappi.clear_stats",
    "يابي_بدء": "yappi.start",
    "يابي_بروفيل": "yappi.profile",
    "يابي_جلب_ثريد_إحصاءات": "yappi.get_thread_stats",
    "يابي_جلب_جرينليت_إحصاءات": "yappi.get_greenlet_stats",
    "يابي_جلب_فونك_إحصاءات": "yappi.get_func_stats",
    "يابي_جلب_كلوك_معلومات": "yappi.get_clock_info",
    "يابي_جلب_كلوك_نوع": "yappi.get_clock_type",
    "يابي_جلب_كلوك_وقت": "yappi.get_clock_time",
    "يابي_جلب_ميم_وساج": "yappi.get_mem_usage",
    "يابي_حالة_نص": "yappi.StatString",
    "يابي_حالة_نص_رتريم": "yappi.StatString.rtrim",
    "يابي_حالة_نص_لتريم": "yappi.StatString.ltrim",
    "يابي_شغّل": "yappi.run",
    "يابي_ضبط_تاج_رد_نداء": "yappi.set_tag_callback",
    "يابي_ضبط_كلوك_نوع": "yappi.set_clock_type",
    "يابي_ضبط_كونتيكست_اسم_رد_نداء": "yappi.set_context_name_callback",
    "يابي_ضبط_كونتيكست_باكيند": "yappi.set_context_backend",
    "يابي_ضبط_كونتيكست_يد_رد_نداء": "yappi.set_context_id_callback",
    "يابي_فونك_مطابقات": "yappi.func_matches",
    "يابي_كونفيرت_2_بستاتس": "yappi.convert2pstats",
    "يابي_مودول_مطابقات": "yappi.module_matches",
    "يابي_مين": "yappi.main",
    "يابي_هل_رونينج": "yappi.is_running",
    "يابي_يابي_خطأ": "yappi.YappiError",
}

YAPPI_CONSTS = {
    "يابي_افتراضي_SORT_ORDER": "yappi.DEFAULT_SORT_ORDER",
    "يابي_افتراضي_SORT_TYPE": "yappi.DEFAULT_SORT_TYPE",
    "يابي_جرينليت": "yappi.GREENLET",
    "يابي_كولومن_GAP": "yappi.COLUMN_GAP",
    "يابي_لينيسيب": "yappi.LINESEP",
    "يابي_ناتيف_ثريد": "yappi.NATIVE_THREAD",
    "يابي_يبيكل_بروتوكول": "yappi.YPICKLE_PROTOCOL",
}

IMPORT_MODULES = ['yappi']
IMPORT_CHECK = r"(?<![\w.])(?:yappi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAPPI_HELP = [
    "# yappi - مكتبة yappi للغة APL",
]

_YAPPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yappi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAPPI_CONSTS:
        return YAPPI_CONSTS[word]
    if word in YAPPI_FUNCS:
        return YAPPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAPPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAPPI_TOKEN.sub(_yappi_replace, text)
