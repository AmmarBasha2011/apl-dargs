"""مولّد تلقائياً — مكتبة dargs لـ APL.

مكتبة dargs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dargs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DARGS_FUNCS = {
    "دارجس_تشيك_تشيك": "dargs.check.check",
    "دارجس_جسون_ستشيما_جينيرات_جسون_ستشيما": "dargs.json_schema.generate_json_schema",
    "دارجس_دارجس_ارجومينت": "dargs.dargs.Argument",
    "دارجس_دارجس_ارجومينت_أضف_سوبفاريانت": "dargs.dargs.Argument.add_subvariant",
    "دارجس_دارجس_ارجومينت_أضف_سوبفيلد": "dargs.dargs.Argument.add_subfield",
    "دارجس_دارجس_ارجومينت_ترافيرس": "dargs.dargs.Argument.traverse",
    "دارجس_دارجس_ارجومينت_ترافيرس_قيمة": "dargs.dargs.Argument.traverse_value",
    "دارجس_دارجس_ارجومينت_تشيك": "dargs.dargs.Argument.check",
    "دارجس_دارجس_ارجومينت_تشيك_قيمة": "dargs.dargs.Argument.check_value",
    "دارجس_دارجس_ارجومينت_جين_دوك": "dargs.dargs.Argument.gen_doc",
    "دارجس_دارجس_ارجومينت_جين_دوك_بودي": "dargs.dargs.Argument.gen_doc_body",
    "دارجس_دارجس_ارجومينت_جين_دوك_رأس": "dargs.dargs.Argument.gen_doc_head",
    "دارجس_دارجس_ارجومينت_جين_دوك_مسار": "dargs.dargs.Argument.gen_doc_path",
    "دارجس_دارجس_ارجومينت_خطأ": "dargs.dargs.ArgumentError",
    "دارجس_دارجس_ارجومينت_سطّح_سوب": "dargs.dargs.Argument.flatten_sub",
    "دارجس_دارجس_ارجومينت_ضبط_دتيب": "dargs.dargs.Argument.set_dtype",
    "دارجس_دارجس_ارجومينت_ضبط_كرر": "dargs.dargs.Argument.set_repeat",
    "دارجس_دارجس_ارجومينت_قيمة_خطأ": "dargs.dargs.ArgumentValueError",
    "دارجس_دارجس_ارجومينت_مدّد_سوبفاريانتس": "dargs.dargs.Argument.extend_subvariants",
    "دارجس_دارجس_ارجومينت_مدّد_سوبفيلدس": "dargs.dargs.Argument.extend_subfields",
    "دارجس_دارجس_ارجومينت_مفتاح_خطأ": "dargs.dargs.ArgumentKeyError",
    "دارجس_دارجس_ارجومينت_نورماليز": "dargs.dargs.Argument.normalize",
    "دارجس_دارجس_ارجومينت_نورماليز_قيمة": "dargs.dargs.Argument.normalize_value",
    "دارجس_دارجس_ارجومينت_نوع_خطأ": "dargs.dargs.ArgumentTypeError",
    "دارجس_دارجس_ارجومينت_ينكودير": "dargs.dargs.ArgumentEncoder",
    "دارجس_دارجس_ارجومينت_ينكودير_افتراضي": "dargs.dargs.ArgumentEncoder.default",
    "دارجس_دارجس_تريم_حسب_باتيرن": "dargs.dargs.trim_by_pattern",
    "دارجس_دارجس_حدّث_نودوب": "dargs.dargs.update_nodup",
    "دارجس_دارجس_ديد_ياو_متوسط": "dargs.dargs.did_you_mean",
    "دارجس_دارجس_فاريانت": "dargs.dargs.Variant",
    "دارجس_دارجس_فاريانت_أضف_تشويك": "dargs.dargs.Variant.add_choice",
    "دارجس_دارجس_فاريانت_جلب_تشويك": "dargs.dargs.Variant.get_choice",
    "دارجس_دارجس_فاريانت_جين_دوك": "dargs.dargs.Variant.gen_doc",
    "دارجس_دارجس_فاريانت_جين_دوك_علم": "dargs.dargs.Variant.gen_doc_flag",
    "دارجس_دارجس_فاريانت_دومي_ارجومينت": "dargs.dargs.Variant.dummy_argument",
    "دارجس_دارجس_فاريانت_سطّح_سوب": "dargs.dargs.Variant.flatten_sub",
    "دارجس_دارجس_فاريانت_ضبط_افتراضي": "dargs.dargs.Variant.set_default",
    "دارجس_دارجس_فاريانت_مدّد_تشويسيس": "dargs.dargs.Variant.extend_choices",
    "دارجس_دارجس_ماك_رست_ريفيد": "dargs.dargs.make_rst_refid",
    "دارجس_دارجس_ماك_ريف_زوج": "dargs.dargs.make_ref_pair",
    "دارجس_دارجس_يسينستانك_انوتاتيون": "dargs.dargs.isinstance_annotation",
    "دارجس_سفينكس_دارجس_دومين": "dargs.sphinx.DargsDomain",
    "دارجس_سفينكس_دارجس_دومين_ريسولف_كسريف": "dargs.sphinx.DargsDomain.resolve_xref",
    "دارجس_سفينكس_دارجس_ديريكتيف": "dargs.sphinx.DargsDirective",
    "دارجس_سفينكس_دارجس_ديريكتيف_شغّل": "dargs.sphinx.DargsDirective.run",
    "دارجس_سفينكس_دارجس_وبجيكت": "dargs.sphinx.DargsObject",
    "دارجس_سفينكس_دارجس_وبجيكت_أضف_تارجيت_اند_فهرس": "dargs.sphinx.DargsObject.add_target_and_index",
    "دارجس_سفينكس_دارجس_وبجيكت_هاندل_سيجناتور": "dargs.sphinx.DargsObject.handle_signature",
    "دارجس_سفينكس_سيتوب": "dargs.sphinx.setup",
    "دارجس_كلي_تشيك_كلي": "dargs.cli.check_cli",
    "دارجس_كلي_دوك_كلي": "dargs.cli.doc_cli",
    "دارجس_كلي_مين": "dargs.cli.main",
    "دارجس_كلي_مين_بارسير": "dargs.cli.main_parser",
    "دارجس_نوتيبوك_JSON": "dargs.notebook.JSON",
    "دارجس_نوتيبوك_ارجومينت_بيانات": "dargs.notebook.ArgumentData",
    "دارجس_نوتيبوك_ارجومينت_بيانات_برينت_هتمل": "dargs.notebook.ArgumentData.print_html",
    "دارجس_نوتيبوك_برينت_هتمل": "dargs.notebook.print_html",
}

DARGS_CONSTS = {
    "دارجس_دارجس_RAW_انتشور": "dargs.dargs.RAW_ANCHOR",
    "دارجس_دارجس_يندينت": "dargs.dargs.INDENT",
    "دارجس_سفينكس_TYPE_تشيكينج": "dargs.sphinx.TYPE_CHECKING",
}

IMPORT_MODULES = ['dargs', 'dargs.check', 'dargs.cli', 'dargs.dargs', 'dargs.json_schema', 'dargs.notebook', 'dargs.sphinx']
IMPORT_CHECK = r"(?<![\w.])(?:dargs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DARGS_HELP = [
    "# dargs - مكتبة dargs للغة APL",
]

_DARGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dargs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DARGS_CONSTS:
        return DARGS_CONSTS[word]
    if word in DARGS_FUNCS:
        return DARGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DARGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DARGS_TOKEN.sub(_dargs_replace, text)
