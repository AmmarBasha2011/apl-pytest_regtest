"""مولّد تلقائياً — مكتبة pytest_regtest لـ APL.

مكتبة pytest_regtest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_regtest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REGTEST_FUNCS = {
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير": "pytest_regtest.pandas_handler.DataFrameHandler",
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير_حمّل": "pytest_regtest.pandas_handler.DataFrameHandler.load",
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير_ساف": "pytest_regtest.pandas_handler.DataFrameHandler.save",
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير_شو": "pytest_regtest.pandas_handler.DataFrameHandler.show",
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير_شو_ديفيرينسيس": "pytest_regtest.pandas_handler.DataFrameHandler.show_differences",
    "بيتيست_ريجتيست_بانداس_هاندلير_بيانات_فرام_هاندلير_كومبار": "pytest_regtest.pandas_handler.DataFrameHandler.compare",
    "بيتيست_ريجتيست_بيتيست_ادوبتيون": "pytest_regtest.pytest_addoption",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_امسح_سنابشوت_ترانسفورمس": "pytest_regtest.pytest_regtest.clear_snapshot_transforms",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_امسح_كونفيرتيرس": "pytest_regtest.pytest_regtest.clear_converters",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_باتش_تيرمينال_حجم": "pytest_regtest.pytest_regtest.patch_terminal_size",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_بلوجين": "pytest_regtest.pytest_regtest.PytestRegtestPlugin",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_regtest.pytest_regtest.PytestRegtestPlugin.pytest_runtest_call",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_regtest.pytest_regtest.PytestRegtestPlugin.pytest_runtest_makereport",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_بلوجين_تشيك_ريكورديد_اوتبوت": "pytest_regtest.pytest_regtest.PytestRegtestPlugin.check_recorded_output",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_كومون_هوكس": "pytest_regtest.pytest_regtest.PytestRegtestCommonHooks",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_كومون_هوكس_بيتيست_بيفونك_استدعاء": "pytest_regtest.pytest_regtest.PytestRegtestCommonHooks.pytest_pyfunc_call",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_كومون_هوكس_بيتيست_تيرمينال_سوماري": "pytest_regtest.pytest_regtest.PytestRegtestCommonHooks.pytest_terminal_summary",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_بيتيست_ريجتيست_كومون_هوكس_بيتيست_ريبورت_تيستستاتوس": "pytest_regtest.pytest_regtest.PytestRegtestCommonHooks.pytest_report_teststatus",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_استثناء": "pytest_regtest.pytest_regtest.RegtestException",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_تدفق": "pytest_regtest.pytest_regtest.RegtestStream",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_تدفق_اكتب": "pytest_regtest.pytest_regtest.RegtestStream.write",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_تدفق_جلب_أسطر": "pytest_regtest.pytest_regtest.RegtestStream.get_lines",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_تدفق_جلب_اوتبوت": "pytest_regtest.pytest_regtest.RegtestStream.get_output",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجتيست_تدفق_فلوش": "pytest_regtest.pytest_regtest.RegtestStream.flush",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجيستير_سنابشوت_ترانسفورم": "pytest_regtest.pytest_regtest.register_snapshot_transform",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجيستير_كونفيرتير_بر": "pytest_regtest.pytest_regtest.register_converter_pre",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريجيستير_كونفيرتير_بوست": "pytest_regtest.pytest_regtest.register_converter_post",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_ريكورديد_اوتبوت_استثناء": "pytest_regtest.pytest_regtest.RecordedOutputException",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت": "pytest_regtest.pytest_regtest.Snapshot",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_استثناء": "pytest_regtest.pytest_regtest.SnapshotException",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_بلوجين": "pytest_regtest.pytest_regtest.SnapshotPlugin",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_regtest.pytest_regtest.SnapshotPlugin.pytest_runtest_call",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_regtest.pytest_regtest.SnapshotPlugin.pytest_runtest_makereport",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_بلوجين_تشيك_سنابشوت": "pytest_regtest.pytest_regtest.SnapshotPlugin.check_snapshot",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_بلوجين_تشيك_سنابشوتس": "pytest_regtest.pytest_regtest.SnapshotPlugin.check_snapshots",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_تشيك": "pytest_regtest.pytest_regtest.Snapshot.check",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_ريكورد": "pytest_regtest.pytest_regtest.SnapshotRecord",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_سنابشوت_نتيجة": "pytest_regtest.pytest_regtest.SnapshotResult",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_كلينوب": "pytest_regtest.pytest_regtest.cleanup",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_كوليكت_خطأ_ريبر": "pytest_regtest.pytest_regtest.CollectErrorRepr",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_كوليكت_خطأ_ريبر_توتيرمينال": "pytest_regtest.pytest_regtest.CollectErrorRepr.toterminal",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_نتيجة_ملف_باثس": "pytest_regtest.pytest_regtest.result_file_paths",
    "بيتيست_ريجتيست_بيتيست_ريجتيست_يحتوي_بيناري": "pytest_regtest.pytest_regtest.contains_binary",
    "بيتيست_ريجتيست_بيتيست_كونفيجور": "pytest_regtest.pytest_configure",
    "بيتيست_ريجتيست_ريجيستير_ثيرد_بارتي_هاندليرس_ريجيستير_بانداس_هاندلير": "pytest_regtest.register_third_party_handlers.register_pandas_handler",
    "بيتيست_ريجتيست_ريجيستير_ثيرد_بارتي_هاندليرس_ريجيستير_بولارس_هاندلير": "pytest_regtest.register_third_party_handlers.register_polars_handler",
    "بيتيست_ريجتيست_ريجيستير_ثيرد_بارتي_هاندليرس_ريجيستير_نومبي_هاندلير": "pytest_regtest.register_third_party_handlers.register_numpy_handler",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير": "pytest_regtest.snapshot_handler.BaseSnapshotHandler",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير_حمّل": "pytest_regtest.snapshot_handler.BaseSnapshotHandler.load",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير_ساف": "pytest_regtest.snapshot_handler.BaseSnapshotHandler.save",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير_شو": "pytest_regtest.snapshot_handler.BaseSnapshotHandler.show",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير_شو_ديفيرينسيس": "pytest_regtest.snapshot_handler.BaseSnapshotHandler.show_differences",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_أساس_سنابشوت_هاندلير_كومبار": "pytest_regtest.snapshot_handler.BaseSnapshotHandler.compare",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير": "pytest_regtest.snapshot_handler.PythonObjectHandler",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير_حمّل": "pytest_regtest.snapshot_handler.PythonObjectHandler.load",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير_ساف": "pytest_regtest.snapshot_handler.PythonObjectHandler.save",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير_شو": "pytest_regtest.snapshot_handler.PythonObjectHandler.show",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير_شو_ديفيرينسيس": "pytest_regtest.snapshot_handler.PythonObjectHandler.show_differences",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_بيثون_وبجيكت_هاندلير_كومبار": "pytest_regtest.snapshot_handler.PythonObjectHandler.compare",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_ريجيستير_بيثون_وبجيكت_هاندلير": "pytest_regtest.snapshot_handler.register_python_object_handler",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_سنابشوت_هاندلير_ريجيستري": "pytest_regtest.snapshot_handler.SnapshotHandlerRegistry",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_سنابشوت_هاندلير_ريجيستري_أضف_هاندلير": "pytest_regtest.snapshot_handler.SnapshotHandlerRegistry.add_handler",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_سنابشوت_هاندلير_ريجيستري_جلب_هاندلير": "pytest_regtest.snapshot_handler.SnapshotHandlerRegistry.get_handler",
    "بيتيست_ريجتيست_كلينينج_أسقط_مفاتيح": "pytest_regtest.cleaning.drop_keys",
    "بيتيست_ريجتيست_كلينينج_راوند_فلوتس": "pytest_regtest.cleaning.round_floats",
    "بيتيست_ريجتيست_كلينينج_ريداكت_ريجيكس": "pytest_regtest.cleaning.redact_regex",
    "بيتيست_ريجتيست_كلينينج_والك": "pytest_regtest.cleaning.walk",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير": "pytest_regtest.numpy_handler.NumpyHandler",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_حمّل": "pytest_regtest.numpy_handler.NumpyHandler.load",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_خطأ_دياجنوستيكس": "pytest_regtest.numpy_handler.NumpyHandler.error_diagnostics",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_خطأ_دياجنوستيكس_2_د_لينيويس": "pytest_regtest.numpy_handler.NumpyHandler.error_diagnostics_2d_linewise",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_ساف": "pytest_regtest.numpy_handler.NumpyHandler.save",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_شو": "pytest_regtest.numpy_handler.NumpyHandler.show",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_شو_ديفيرينسيس": "pytest_regtest.numpy_handler.NumpyHandler.show_differences",
    "بيتيست_ريجتيست_نومبي_هاندلير_نومبي_هاندلير_كومبار": "pytest_regtest.numpy_handler.NumpyHandler.compare",
    "بيتيست_ريجتيست_وتيلس_هيغليغت_ميسماتشيس": "pytest_regtest.utils.highlight_mismatches",
}

PYTEST_REGTEST_CONSTS = {
    "بيتيست_ريجتيست_بيتيست_ريجتيست_IS_WIN": "pytest_regtest.pytest_regtest.IS_WIN",
    "بيتيست_ريجتيست_سنابشوت_هاندلير_كولوريد_كومباكت_VIEW": "pytest_regtest.snapshot_handler.COLORED_COMPACT_VIEW",
}

IMPORT_MODULES = ['pytest_regtest', 'pytest_regtest.cleaning', 'pytest_regtest.numpy_handler', 'pytest_regtest.pandas_handler', 'pytest_regtest.pytest_regtest', 'pytest_regtest.register_third_party_handlers', 'pytest_regtest.snapshot_handler', 'pytest_regtest.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_regtest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REGTEST_HELP = [
    "# pytest_regtest - مكتبة pytest_regtest للغة APL",
]

_PYTEST_REGTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_regtest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REGTEST_CONSTS:
        return PYTEST_REGTEST_CONSTS[word]
    if word in PYTEST_REGTEST_FUNCS:
        return PYTEST_REGTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REGTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REGTEST_TOKEN.sub(_pytest_regtest_replace, text)
