"""مولّد تلقائياً — مكتبة growthbook_openfeature_provider لـ APL.

مكتبة growthbook_openfeature_provider للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية growthbook_openfeature_provider، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GROWTHBOOK_OPENFEATURE_PROVIDER_FUNCS = {
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير": "growthbook_openfeature_provider.provider.GrowthBookProvider",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_أغلق": "growthbook_openfeature_provider.provider.GrowthBookProvider.close",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_جلب_بروفيدير_هوكس": "growthbook_openfeature_provider.provider.GrowthBookProvider.get_provider_hooks",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_جلب_ميتاداتا": "growthbook_openfeature_provider.provider.GrowthBookProvider.get_metadata",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_خيارات": "growthbook_openfeature_provider.provider.GrowthBookProviderOptions",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_بولين_ديتيلس": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_boolean_details",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_بولين_ديتيلس_اسينك": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_boolean_details_async",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_عشري_ديتيلس": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_float_details",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_عشري_ديتيلس_اسينك": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_float_details_async",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_نص_ديتيلس": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_string_details",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_نص_ديتيلس_اسينك": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_string_details_async",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_وبجيكت_ديتيلس": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_object_details",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_وبجيكت_ديتيلس_اسينك": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_object_details_async",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_ينتيجير_ديتيلس": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_integer_details",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ريسولف_ينتيجير_ديتيلس_اسينك": "growthbook_openfeature_provider.provider.GrowthBookProvider.resolve_integer_details_async",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ينيتياليز": "growthbook_openfeature_provider.provider.GrowthBookProvider.initialize",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_جروث_بوك_بروفيدير_ينيتياليز_تزامن": "growthbook_openfeature_provider.provider.GrowthBookProvider.initialize_sync",
    "جروثبوك_وبينفيتور_بروفيدير_بروفيدير_شغّل_اسينك_ليجاسي": "growthbook_openfeature_provider.provider.run_async_legacy",
}

GROWTHBOOK_OPENFEATURE_PROVIDER_CONSTS = {
}

IMPORT_MODULES = ['growthbook_openfeature_provider', 'growthbook_openfeature_provider.provider']
IMPORT_CHECK = r"(?<![\w.])(?:growthbook_openfeature_provider)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GROWTHBOOK_OPENFEATURE_PROVIDER_HELP = [
    "# growthbook_openfeature_provider - مكتبة growthbook_openfeature_provider للغة APL",
]

_GROWTHBOOK_OPENFEATURE_PROVIDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _growthbook_openfeature_provider_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GROWTHBOOK_OPENFEATURE_PROVIDER_CONSTS:
        return GROWTHBOOK_OPENFEATURE_PROVIDER_CONSTS[word]
    if word in GROWTHBOOK_OPENFEATURE_PROVIDER_FUNCS:
        return GROWTHBOOK_OPENFEATURE_PROVIDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GROWTHBOOK_OPENFEATURE_PROVIDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GROWTHBOOK_OPENFEATURE_PROVIDER_TOKEN.sub(_growthbook_openfeature_provider_replace, text)
