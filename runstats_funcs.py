"""مولّد تلقائياً — مكتبة runstats لـ APL.

مكتبة runstats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية runstats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUNSTATS_FUNCS = {
    "رونستاتس_كور_أسّي_إحصاءات": "runstats.core.ExponentialStatistics",
    "رونستاتس_كور_أسّي_إحصاءات_امسح": "runstats.core.ExponentialStatistics.clear",
    "رونستاتس_كور_أسّي_إحصاءات_انسخ": "runstats.core.ExponentialStatistics.copy",
    "رونستاتس_كور_أسّي_إحصاءات_بوش": "runstats.core.ExponentialStatistics.push",
    "رونستاتس_كور_أسّي_إحصاءات_جلب_حالة": "runstats.core.ExponentialStatistics.get_state",
    "رونستاتس_كور_أسّي_إحصاءات_ستديف": "runstats.core.ExponentialStatistics.stddev",
    "رونستاتس_كور_أسّي_إحصاءات_ضبط_حالة": "runstats.core.ExponentialStatistics.set_state",
    "رونستاتس_كور_أسّي_إحصاءات_فاريانك": "runstats.core.ExponentialStatistics.variance",
    "رونستاتس_كور_أسّي_إحصاءات_فرومستات": "runstats.core.ExponentialStatistics.fromstate",
    "رونستاتس_كور_أسّي_إحصاءات_متوسط": "runstats.core.ExponentialStatistics.mean",
    "رونستاتس_كور_إحصاءات": "runstats.core.Statistics",
    "رونستاتس_كور_إحصاءات_امسح": "runstats.core.Statistics.clear",
    "رونستاتس_كور_إحصاءات_انسخ": "runstats.core.Statistics.copy",
    "رونستاتس_كور_إحصاءات_بوش": "runstats.core.Statistics.push",
    "رونستاتس_كور_إحصاءات_جلب_حالة": "runstats.core.Statistics.get_state",
    "رونستاتس_كور_إحصاءات_ستديف": "runstats.core.Statistics.stddev",
    "رونستاتس_كور_إحصاءات_سكيونيس": "runstats.core.Statistics.skewness",
    "رونستاتس_كور_إحصاءات_ضبط_حالة": "runstats.core.Statistics.set_state",
    "رونستاتس_كور_إحصاءات_فاريانك": "runstats.core.Statistics.variance",
    "رونستاتس_كور_إحصاءات_فرومستات": "runstats.core.Statistics.fromstate",
    "رونستاتس_كور_إحصاءات_كورتوسيس": "runstats.core.Statistics.kurtosis",
    "رونستاتس_كور_إحصاءات_ماكسيموم": "runstats.core.Statistics.maximum",
    "رونستاتس_كور_إحصاءات_متوسط": "runstats.core.Statistics.mean",
    "رونستاتس_كور_إحصاءات_مينيموم": "runstats.core.Statistics.minimum",
    "رونستاتس_كور_ريجريسيون": "runstats.core.Regression",
    "رونستاتس_كور_ريجريسيون_امسح": "runstats.core.Regression.clear",
    "رونستاتس_كور_ريجريسيون_انسخ": "runstats.core.Regression.copy",
    "رونستاتس_كور_ريجريسيون_بوش": "runstats.core.Regression.push",
    "رونستاتس_كور_ريجريسيون_جلب_حالة": "runstats.core.Regression.get_state",
    "رونستاتس_كور_ريجريسيون_سلوب": "runstats.core.Regression.slope",
    "رونستاتس_كور_ريجريسيون_ضبط_حالة": "runstats.core.Regression.set_state",
    "رونستاتس_كور_ريجريسيون_فرومستات": "runstats.core.Regression.fromstate",
    "رونستاتس_كور_ريجريسيون_كوريلاتيون": "runstats.core.Regression.correlation",
    "رونستاتس_كور_ريجريسيون_ينتيرسيبت": "runstats.core.Regression.intercept",
    "رونستاتس_كور_ماك_أسّي_إحصاءات": "runstats.core.make_exponential_statistics",
    "رونستاتس_كور_ماك_إحصاءات": "runstats.core.make_statistics",
    "رونستاتس_كور_ماك_ريجريسيون": "runstats.core.make_regression",
}

RUNSTATS_CONSTS = {
    "رونستاتس_كور_NAN": "runstats.core.NAN",
}

IMPORT_MODULES = ['runstats', 'runstats.core']
IMPORT_CHECK = r"(?<![\w.])(?:runstats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUNSTATS_HELP = [
    "# runstats - مكتبة runstats للغة APL",
]

_RUNSTATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _runstats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUNSTATS_CONSTS:
        return RUNSTATS_CONSTS[word]
    if word in RUNSTATS_FUNCS:
        return RUNSTATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUNSTATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUNSTATS_TOKEN.sub(_runstats_replace, text)
