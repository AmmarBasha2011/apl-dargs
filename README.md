# مكتبة dargs للغة APL

مكتبة dargs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dargs`.

## التثبيت

```
عمار مكتبة تحميل dargs
```

أو من داخل مشروعك:

```apl
استورد dargs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dargs`، فلازم تكون متسطبة:

```
pip install dargs
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 57، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دارجس_تشيك_تشيك` | `dargs.check.check` | دالة |
| `دارجس_جسون_ستشيما_جينيرات_جسون_ستشيما` | `dargs.json_schema.generate_json_schema` | دالة |
| `دارجس_دارجس_ارجومينت` | `dargs.dargs.Argument` | دالة |
| `دارجس_دارجس_ارجومينت_أضف_سوبفاريانت` | `dargs.dargs.Argument.add_subvariant` | دالة |
| `دارجس_دارجس_ارجومينت_أضف_سوبفيلد` | `dargs.dargs.Argument.add_subfield` | دالة |
| `دارجس_دارجس_ارجومينت_ترافيرس` | `dargs.dargs.Argument.traverse` | دالة |
| `دارجس_دارجس_ارجومينت_ترافيرس_قيمة` | `dargs.dargs.Argument.traverse_value` | دالة |
| `دارجس_دارجس_ارجومينت_تشيك` | `dargs.dargs.Argument.check` | دالة |
| `دارجس_دارجس_ارجومينت_تشيك_قيمة` | `dargs.dargs.Argument.check_value` | دالة |
| `دارجس_دارجس_ارجومينت_جين_دوك` | `dargs.dargs.Argument.gen_doc` | دالة |
| `دارجس_دارجس_ارجومينت_جين_دوك_بودي` | `dargs.dargs.Argument.gen_doc_body` | دالة |
| `دارجس_دارجس_ارجومينت_جين_دوك_رأس` | `dargs.dargs.Argument.gen_doc_head` | دالة |
| `دارجس_دارجس_ارجومينت_جين_دوك_مسار` | `dargs.dargs.Argument.gen_doc_path` | دالة |
| `دارجس_دارجس_ارجومينت_خطأ` | `dargs.dargs.ArgumentError` | دالة |
| `دارجس_دارجس_ارجومينت_سطّح_سوب` | `dargs.dargs.Argument.flatten_sub` | دالة |
| `دارجس_دارجس_ارجومينت_ضبط_دتيب` | `dargs.dargs.Argument.set_dtype` | دالة |
| `دارجس_دارجس_ارجومينت_ضبط_كرر` | `dargs.dargs.Argument.set_repeat` | دالة |
| `دارجس_دارجس_ارجومينت_قيمة_خطأ` | `dargs.dargs.ArgumentValueError` | دالة |
| `دارجس_دارجس_ارجومينت_مدّد_سوبفاريانتس` | `dargs.dargs.Argument.extend_subvariants` | دالة |
| `دارجس_دارجس_ارجومينت_مدّد_سوبفيلدس` | `dargs.dargs.Argument.extend_subfields` | دالة |
| `دارجس_دارجس_ارجومينت_مفتاح_خطأ` | `dargs.dargs.ArgumentKeyError` | دالة |
| `دارجس_دارجس_ارجومينت_نورماليز` | `dargs.dargs.Argument.normalize` | دالة |
| `دارجس_دارجس_ارجومينت_نورماليز_قيمة` | `dargs.dargs.Argument.normalize_value` | دالة |
| `دارجس_دارجس_ارجومينت_نوع_خطأ` | `dargs.dargs.ArgumentTypeError` | دالة |
| `دارجس_دارجس_ارجومينت_ينكودير` | `dargs.dargs.ArgumentEncoder` | دالة |
| `دارجس_دارجس_ارجومينت_ينكودير_افتراضي` | `dargs.dargs.ArgumentEncoder.default` | دالة |
| `دارجس_دارجس_تريم_حسب_باتيرن` | `dargs.dargs.trim_by_pattern` | دالة |
| `دارجس_دارجس_حدّث_نودوب` | `dargs.dargs.update_nodup` | دالة |
| `دارجس_دارجس_ديد_ياو_متوسط` | `dargs.dargs.did_you_mean` | دالة |
| `دارجس_دارجس_فاريانت` | `dargs.dargs.Variant` | دالة |
| `دارجس_دارجس_فاريانت_أضف_تشويك` | `dargs.dargs.Variant.add_choice` | دالة |
| `دارجس_دارجس_فاريانت_جلب_تشويك` | `dargs.dargs.Variant.get_choice` | دالة |
| `دارجس_دارجس_فاريانت_جين_دوك` | `dargs.dargs.Variant.gen_doc` | دالة |
| `دارجس_دارجس_فاريانت_جين_دوك_علم` | `dargs.dargs.Variant.gen_doc_flag` | دالة |
| `دارجس_دارجس_فاريانت_دومي_ارجومينت` | `dargs.dargs.Variant.dummy_argument` | دالة |
| `دارجس_دارجس_فاريانت_سطّح_سوب` | `dargs.dargs.Variant.flatten_sub` | دالة |
| `دارجس_دارجس_فاريانت_ضبط_افتراضي` | `dargs.dargs.Variant.set_default` | دالة |
| `دارجس_دارجس_فاريانت_مدّد_تشويسيس` | `dargs.dargs.Variant.extend_choices` | دالة |
| `دارجس_دارجس_ماك_رست_ريفيد` | `dargs.dargs.make_rst_refid` | دالة |
| `دارجس_دارجس_ماك_ريف_زوج` | `dargs.dargs.make_ref_pair` | دالة |
| `دارجس_دارجس_يسينستانك_انوتاتيون` | `dargs.dargs.isinstance_annotation` | دالة |
| `دارجس_سفينكس_دارجس_دومين` | `dargs.sphinx.DargsDomain` | دالة |
| `دارجس_سفينكس_دارجس_دومين_ريسولف_كسريف` | `dargs.sphinx.DargsDomain.resolve_xref` | دالة |
| `دارجس_سفينكس_دارجس_ديريكتيف` | `dargs.sphinx.DargsDirective` | دالة |
| `دارجس_سفينكس_دارجس_ديريكتيف_شغّل` | `dargs.sphinx.DargsDirective.run` | دالة |
| `دارجس_سفينكس_دارجس_وبجيكت` | `dargs.sphinx.DargsObject` | دالة |
| `دارجس_سفينكس_دارجس_وبجيكت_أضف_تارجيت_اند_فهرس` | `dargs.sphinx.DargsObject.add_target_and_index` | دالة |
| `دارجس_سفينكس_دارجس_وبجيكت_هاندل_سيجناتور` | `dargs.sphinx.DargsObject.handle_signature` | دالة |
| `دارجس_سفينكس_سيتوب` | `dargs.sphinx.setup` | دالة |
| `دارجس_كلي_تشيك_كلي` | `dargs.cli.check_cli` | دالة |
| `دارجس_كلي_دوك_كلي` | `dargs.cli.doc_cli` | دالة |
| `دارجس_كلي_مين` | `dargs.cli.main` | دالة |
| `دارجس_كلي_مين_بارسير` | `dargs.cli.main_parser` | دالة |
| `دارجس_نوتيبوك_JSON` | `dargs.notebook.JSON` | دالة |
| `دارجس_نوتيبوك_ارجومينت_بيانات` | `dargs.notebook.ArgumentData` | دالة |
| `دارجس_نوتيبوك_ارجومينت_بيانات_برينت_هتمل` | `dargs.notebook.ArgumentData.print_html` | دالة |
| `دارجس_نوتيبوك_برينت_هتمل` | `dargs.notebook.print_html` | دالة |
| `دارجس_دارجس_RAW_انتشور` | `dargs.dargs.RAW_ANCHOR` | ثابت |
| `دارجس_دارجس_يندينت` | `dargs.dargs.INDENT` | ثابت |
| `دارجس_سفينكس_TYPE_تشيكينج` | `dargs.sphinx.TYPE_CHECKING` | ثابت |
