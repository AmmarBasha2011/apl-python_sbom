"""مولّد تلقائياً — مكتبة python_sbom لـ APL.

مكتبة python_sbom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_sbom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_SBOM_FUNCS = {
    "بيثون_سبوم_باكيند_بويلد_سديست": "python_sbom.backend.build_sdist",
    "بيثون_سبوم_باكيند_بويلد_وهيل": "python_sbom.backend.build_wheel",
    "بيثون_سبوم_بدم_سبوم_بويلد_هوك": "python_sbom.pdm.SbomBuildHook",
    "بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_حدّث_فيليس": "python_sbom.pdm.SbomBuildHook.pdm_build_update_files",
    "بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_فيناليز": "python_sbom.pdm.SbomBuildHook.pdm_build_finalize",
    "بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_هوك_ينابليد": "python_sbom.pdm.SbomBuildHook.pdm_build_hook_enabled",
    "بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_ينيتياليز": "python_sbom.pdm.SbomBuildHook.pdm_build_initialize",
    "بيثون_سبوم_سيتوبتولس_فيناليز_ديستريبوتيون_خيارات": "python_sbom.setuptools.finalize_distribution_options",
}

PYTHON_SBOM_CONSTS = {
    "بيثون_سبوم_باكيند_ريفيسيون_FILE": "python_sbom.backend.REVISION_FILE",
    "بيثون_سبوم_بدم_TYPE_تشيكينج": "python_sbom.pdm.TYPE_CHECKING",
    "بيثون_سبوم_بدم_ريفيسيون_FILE": "python_sbom.pdm.REVISION_FILE",
    "بيثون_سبوم_سيتوبتولس_TYPE_تشيكينج": "python_sbom.setuptools.TYPE_CHECKING",
    "بيثون_سبوم_سيتوبتولس_ريفيسيون_FILE": "python_sbom.setuptools.REVISION_FILE",
}

IMPORT_MODULES = ['python_sbom', 'python_sbom.backend', 'python_sbom.pdm', 'python_sbom.setuptools']
IMPORT_CHECK = r"(?<![\w.])(?:python_sbom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_SBOM_HELP = [
    "# python_sbom - مكتبة python_sbom للغة APL",
]

_PYTHON_SBOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_sbom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_SBOM_CONSTS:
        return PYTHON_SBOM_CONSTS[word]
    if word in PYTHON_SBOM_FUNCS:
        return PYTHON_SBOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_SBOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_SBOM_TOKEN.sub(_python_sbom_replace, text)
