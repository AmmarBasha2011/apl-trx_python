"""مولّد تلقائياً — مكتبة trx_python لـ APL.

مكتبة trx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRX_PYTHON_FUNCS = {
    "تركس_تركس_ملف_ميماب_اضمم_فروم_فولدير": "trx.trx_file_memmap.zip_from_folder",
    "تركس_تركس_ملف_ميماب_تركس_ملف": "trx.trx_file_memmap.TrxFile",
    "تركس_تركس_ملف_ميماب_تركس_ملف_أغلق": "trx.trx_file_memmap.TrxFile.close",
    "تركس_تركس_ملف_ميماب_تركس_ملف_ألحق": "trx.trx_file_memmap.TrxFile.append",
    "تركس_تركس_ملف_ميماب_تركس_ملف_إلى_تراكتوجرام": "trx.trx_file_memmap.TrxFile.to_tractogram",
    "تركس_تركس_ملف_ميماب_تركس_ملف_إلى_سفت": "trx.trx_file_memmap.TrxFile.to_sft",
    "تركس_تركس_ملف_ميماب_تركس_ملف_إلى_ميموري": "trx.trx_file_memmap.TrxFile.to_memory",
    "تركس_تركس_ملف_ميماب_تركس_ملف_جلب_جمّع": "trx.trx_file_memmap.TrxFile.get_group",
    "تركس_تركس_ملف_ميماب_تركس_ملف_جلب_دتيب_قاموس": "trx.trx_file_memmap.TrxFile.get_dtype_dict",
    "تركس_تركس_ملف_ميماب_تركس_ملف_ديبكوبي": "trx.trx_file_memmap.TrxFile.deepcopy",
    "تركس_تركس_ملف_ميماب_تركس_ملف_ريسيز": "trx.trx_file_memmap.TrxFile.resize",
    "تركس_تركس_ملف_ميماب_تركس_ملف_سيليكت": "trx.trx_file_memmap.TrxFile.select",
    "تركس_تركس_ملف_ميماب_تركس_ملف_فروم_تراكتوجرام": "trx.trx_file_memmap.TrxFile.from_tractogram",
    "تركس_تركس_ملف_ميماب_تركس_ملف_فروم_سفت": "trx.trx_file_memmap.TrxFile.from_sft",
    "تركس_تركس_ملف_ميماب_تركس_ملف_فروم_كسول_تراكتوجرام": "trx.trx_file_memmap.TrxFile.from_lazy_tractogram",
    "تركس_تركس_ملف_ميماب_حمّل": "trx.trx_file_memmap.load",
    "تركس_تركس_ملف_ميماب_حمّل_فروم_اضمم": "trx.trx_file_memmap.load_from_zip",
    "تركس_تركس_ملف_ميماب_حمّل_فروم_ديريكتوري": "trx.trx_file_memmap.load_from_directory",
    "تركس_تركس_ملف_ميماب_ساف": "trx.trx_file_memmap.save",
    "تركس_تركس_ملف_ميماب_كونكاتينات": "trx.trx_file_memmap.concatenate",
    "تركس_ستريملينيس_وبس_اتحاد": "trx.streamlines_ops.union",
    "تركس_ستريملينيس_وبس_بيرفورم_ستريملينيس_وبيراتيون": "trx.streamlines_ops.perform_streamlines_operation",
    "تركس_ستريملينيس_وبس_تقاطع": "trx.streamlines_ops.intersection",
    "تركس_ستريملينيس_وبس_جلب_ستريملين_مفتاح": "trx.streamlines_ops.get_streamline_key",
    "تركس_ستريملينيس_وبس_فرق": "trx.streamlines_ops.difference",
    "تركس_ستريملينيس_وبس_هاش_ستريملينيس": "trx.streamlines_ops.hash_streamlines",
    "تركس_فيتشير_جلب_تيستينج_فيليس_قاموس": "trx.fetcher.get_testing_files_dict",
    "تركس_فيتشير_جلب_هوم": "trx.fetcher.get_home",
    "تركس_فيتشير_شا_256_مجموع": "trx.fetcher.sha256sum",
    "تركس_فيتشير_فيتش_بيانات": "trx.fetcher.fetch_data",
    "تركس_فيتشير_مد_5_مجموع": "trx.fetcher.md5sum",
    "تركس_كلي_جينيرات": "trx.cli.generate",
    "تركس_كلي_فاليدات": "trx.cli.validate",
    "تركس_كلي_فيريفي_هيدير": "trx.cli.verify_header",
    "تركس_كلي_كومبار": "trx.cli.compare",
    "تركس_كلي_كونفيرت": "trx.cli.convert",
    "تركس_كلي_كونفيرت_دسي": "trx.cli.convert_dsi",
    "تركس_كلي_كونكاتينات_تراكتوجرامس": "trx.cli.concatenate_tractograms",
    "تركس_كلي_مانيبولات_دتيب": "trx.cli.manipulate_dtype",
    "تركس_كلي_معلومات": "trx.cli.info",
    "تركس_كلي_مين": "trx.cli.main",
    "تركس_وتيلس_أغلق_ور_احذف_ماب": "trx.utils.close_or_delete_mmap",
    "تركس_وتيلس_ألحق_جينيراتور_إلى_قاموس": "trx.utils.append_generator_to_dict",
    "تركس_وتيلس_جلب_اعكس_ينوم": "trx.utils.get_reverse_enum",
    "تركس_وتيلس_جلب_اكسيس_شيفت_فيكتور": "trx.utils.get_axis_shift_vector",
    "تركس_وتيلس_جلب_اكسيس_فليب_فيكتور": "trx.utils.get_axis_flip_vector",
    "تركس_وتيلس_جلب_ريفيرينك_معلومات_غلاف": "trx.utils.get_reference_info_wrapper",
    "تركس_وتيلس_جلب_شيفت_فيكتور": "trx.utils.get_shift_vector",
    "تركس_وتيلس_حمّل_ماتريكس_ين_أي_فورمات": "trx.utils.load_matrix_in_any_format",
    "تركس_وتيلس_فليب_سفت": "trx.utils.flip_sft",
    "تركس_وتيلس_فيريفي_تركس_دتيب": "trx.utils.verify_trx_dtype",
    "تركس_وتيلس_قسّم_اسم_ويث_جز": "trx.utils.split_name_with_gz",
    "تركس_وتيلس_كونفيرت_بيانات_قاموس_إلى_تراكتوجرام": "trx.utils.convert_data_dict_to_tractogram",
    "تركس_وتيلس_هل_هيدير_كومباتيبل": "trx.utils.is_header_compatible",
    "تركس_وركفلوس_تراكتوجرام_سيمبل_كومبار": "trx.workflows.tractogram_simple_compare",
    "تركس_وركفلوس_جينيرات_تركس_فروم_سكراتش": "trx.workflows.generate_trx_from_scratch",
    "تركس_وركفلوس_فاليدات_تراكتوجرام": "trx.workflows.validate_tractogram",
    "تركس_وركفلوس_فيريفي_هيدير_كومباتيبيليتي": "trx.workflows.verify_header_compatibility",
    "تركس_وركفلوس_كونفيرت_تراكتوجرام": "trx.workflows.convert_tractogram",
    "تركس_وركفلوس_كونفيرت_دسي_ستوديو": "trx.workflows.convert_dsi_studio",
    "تركس_وركفلوس_مانيبولات_تركس_داتاتيب": "trx.workflows.manipulate_trx_datatype",
    "تركس_يو_جلب_تركس_تمب_دير": "trx.io.get_trx_tmp_dir",
    "تركس_يو_حمّل": "trx.io.load",
    "تركس_يو_حمّل_سفت_ويث_ريفيرينك": "trx.io.load_sft_with_reference",
    "تركس_يو_ساف": "trx.io.save",
}

TRX_PYTHON_CONSTS = {
    "تركس_ستريملينيس_وبس_MIN_NB_بوينتس": "trx.streamlines_ops.MIN_NB_POINTS",
    "تركس_فيتشير_TEST_DATA_API_URL": "trx.fetcher.TEST_DATA_API_URL",
    "تركس_فيتشير_TEST_DATA_BASE_URL": "trx.fetcher.TEST_DATA_BASE_URL",
    "تركس_فيتشير_TEST_DATA_REPO": "trx.fetcher.TEST_DATA_REPO",
    "تركس_فيتشير_TEST_DATA_TAG": "trx.fetcher.TEST_DATA_TAG",
}

IMPORT_MODULES = ['trx', 'trx.cli', 'trx.fetcher', 'trx.io', 'trx.streamlines_ops', 'trx.trx_file_memmap', 'trx.utils', 'trx.workflows']
IMPORT_CHECK = r"(?<![\w.])(?:trx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRX_PYTHON_HELP = [
    "# trx_python - مكتبة trx للغة APL",
]

_TRX_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trx_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRX_PYTHON_CONSTS:
        return TRX_PYTHON_CONSTS[word]
    if word in TRX_PYTHON_FUNCS:
        return TRX_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRX_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRX_PYTHON_TOKEN.sub(_trx_python_replace, text)
