Last updated: 2026-12-04

# مكتبة argh للغة APL

مكتبة argh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `argh`.

## التثبيت

```
عمار مكتبة تحميل argh
```

أو من داخل مشروعك:

```apl
استورد argh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `argh`، فلازم تكون متسطبة:

```
pip install argh
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 46، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ارغ_اسيمبلينج_أضف_سوبكوماندس` | `argh.assembling.add_subcommands` | دالة |
| `ارغ_اسيمبلينج_أضف_كوماندس` | `argh.assembling.add_commands` | دالة |
| `ارغ_اسيمبلينج_ارجومينت_اسم_مابينج_خطأ` | `argh.assembling.ArgumentNameMappingError` | دالة |
| `ارغ_اسيمبلينج_اسم_مابينج_بوليسي` | `argh.assembling.NameMappingPolicy` | دالة |
| `ارغ_اسيمبلينج_تيبينج_هينت_ارج_سبيك_جويسير` | `argh.assembling.TypingHintArgSpecGuesser` | دالة |
| `ارغ_اسيمبلينج_تيبينج_هينت_ارج_سبيك_جويسير_تيبينج_هينت_إلى_ارج_سبيك_بارامس` | `argh.assembling.TypingHintArgSpecGuesser.typing_hint_to_arg_spec_params` | دالة |
| `ارغ_اسيمبلينج_جويس_يكسترا_بارسير_أضف_ارجومينت_سبيك_كوارجس` | `argh.assembling.guess_extra_parser_add_argument_spec_kwargs` | دالة |
| `ارغ_اسيمبلينج_ضبط_افتراضي_كوماند` | `argh.assembling.set_default_command` | دالة |
| `ارغ_اسيمبلينج_ينفير_ارجسبيكس_فروم_فونكتيون` | `argh.assembling.infer_argspecs_from_function` | دالة |
| `ارغ_دتو_بارسير_أضف_ارجومينت_سبيك` | `argh.dto.ParserAddArgumentSpec` | دالة |
| `ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_جلب_كل_كوارجس` | `argh.dto.ParserAddArgumentSpec.get_all_kwargs` | دالة |
| `ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_حدّث` | `argh.dto.ParserAddArgumentSpec.update` | دالة |
| `ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_ماك_فروم_كوارجس` | `argh.dto.ParserAddArgumentSpec.make_from_kwargs` | دالة |
| `ارغ_دتو_نوت_ديفينيد` | `argh.dto.NotDefined` | دالة |
| `ارغ_ديسباتشينج_ارغ_ناميسباك` | `argh.dispatching.ArghNamespace` | دالة |
| `ارغ_ديسباتشينج_ارغ_ناميسباك_جلب_فونكتيون` | `argh.dispatching.ArghNamespace.get_function` | دالة |
| `ارغ_ديسباتشينج_بارس_اند_ريسولف` | `argh.dispatching.parse_and_resolve` | دالة |
| `ارغ_ديسباتشينج_ديسباتش` | `argh.dispatching.dispatch` | دالة |
| `ارغ_ديسباتشينج_ديسباتش_كوماند` | `argh.dispatching.dispatch_command` | دالة |
| `ارغ_ديسباتشينج_ديسباتش_كوماندس` | `argh.dispatching.dispatch_commands` | دالة |
| `ارغ_ديسباتشينج_شغّل_يندبوينت_فونكتيون` | `argh.dispatching.run_endpoint_function` | دالة |
| `ارغ_ديسباتشينج_ينتري_بوينت` | `argh.dispatching.EntryPoint` | دالة |
| `ارغ_ديكوراتورس_ارج` | `argh.decorators.arg` | دالة |
| `ارغ_ديكوراتورس_الياسيس` | `argh.decorators.aliases` | دالة |
| `ارغ_ديكوراتورس_ناميد` | `argh.decorators.named` | دالة |
| `ارغ_ديكوراتورس_وراب_يرورس` | `argh.decorators.wrap_errors` | دالة |
| `ارغ_كومبليتيون_اوتوكومبليت` | `argh.completion.autocomplete` | دالة |
| `ارغ_كونستانتس_كوستوم_فورماتير` | `argh.constants.CustomFormatter` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير` | `argh.helpers.ArghParser` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير_أضف_كوماندس` | `argh.helpers.ArghParser.add_commands` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير_اوتوكومبليت` | `argh.helpers.ArghParser.autocomplete` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير_بارس_ارجس` | `argh.helpers.ArghParser.parse_args` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير_ديسباتش` | `argh.helpers.ArghParser.dispatch` | دالة |
| `ارغ_هيلبيرس_ارغ_بارسير_ضبط_افتراضي_كوماند` | `argh.helpers.ArghParser.set_default_command` | دالة |
| `ارغ_وتيلس_ارغ_خطأ` | `argh.utils.ArghError` | دالة |
| `ارغ_وتيلس_تو_كثير_بوسيتيونال_ارجومينت_ناميس` | `argh.utils.TooManyPositionalArgumentNames` | دالة |
| `ارغ_وتيلس_جلب_سوبارسيرس` | `argh.utils.get_subparsers` | دالة |
| `ارغ_وتيلس_سوبارسيرس_نوت_ديفينيد_خطأ` | `argh.utils.SubparsersNotDefinedError` | دالة |
| `ارغ_وتيلس_كلي_ارج_إلى_فونك_ارج_جويسينج_خطأ` | `argh.utils.CliArgToFuncArgGuessingError` | دالة |
| `ارغ_وتيلس_ميكسيد_بوسيتيونال_اند_وبتيونال_ارجس_خطأ` | `argh.utils.MixedPositionalAndOptionalArgsError` | دالة |
| `ارغ_وتيلس_نيف_جويس_فونك_ارج_اسم` | `argh.utils.naive_guess_func_arg_name` | دالة |
| `ارغ_وتيلس_ونيندينت` | `argh.utils.unindent` | دالة |
| `ارغ_يكسيبتيونس_اسيمبلينج_خطأ` | `argh.exceptions.AssemblingError` | دالة |
| `ارغ_يكسيبتيونس_ديسباتشينج_خطأ` | `argh.exceptions.DispatchingError` | دالة |
| `ارغ_يكسيبتيونس_كوماند_خطأ` | `argh.exceptions.CommandError` | دالة |
| `ارغ_ينتيراكتيون_كونفيرم` | `argh.interaction.confirm` | دالة |
| `ارغ_اسيمبلينج_ATTR_ARGS` | `argh.assembling.ATTR_ARGS` | ثابت |
| `ارغ_اسيمبلينج_ATTR_NAME` | `argh.assembling.ATTR_NAME` | ثابت |
| `ارغ_اسيمبلينج_ATTR_الياسيس` | `argh.assembling.ATTR_ALIASES` | ثابت |
| `ارغ_اسيمبلينج_DEST_فونكتيون` | `argh.assembling.DEST_FUNCTION` | ثابت |
| `ارغ_اسيمبلينج_ZERO_OR_MORE` | `argh.assembling.ZERO_OR_MORE` | ثابت |
| `ارغ_اسيمبلينج_افتراضي_ارجومينت_تيمبلات` | `argh.assembling.DEFAULT_ARGUMENT_TEMPLATE` | ثابت |
| `ارغ_اسيمبلينج_كومبليتيون_ينابليد` | `argh.assembling.COMPLETION_ENABLED` | ثابت |
| `ارغ_اسيمبلينج_وبتيونال` | `argh.assembling.OPTIONAL` | ثابت |
| `ارغ_ديسباتشينج_ATTR_ورابيد_يكسيبتيونس` | `argh.dispatching.ATTR_WRAPPED_EXCEPTIONS` | ثابت |
| `ارغ_ديسباتشينج_ATTR_ورابيد_يكسيبتيونس_بروسيسور` | `argh.dispatching.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR` | ثابت |
| `ارغ_ديسباتشينج_DEST_فونكتيون` | `argh.dispatching.DEST_FUNCTION` | ثابت |
| `ارغ_ديكوراتورس_ATTR_ARGS` | `argh.decorators.ATTR_ARGS` | ثابت |
| `ارغ_ديكوراتورس_ATTR_NAME` | `argh.decorators.ATTR_NAME` | ثابت |
| `ارغ_ديكوراتورس_ATTR_الياسيس` | `argh.decorators.ATTR_ALIASES` | ثابت |
| `ارغ_ديكوراتورس_ATTR_ورابيد_يكسيبتيونس` | `argh.decorators.ATTR_WRAPPED_EXCEPTIONS` | ثابت |
| `ارغ_ديكوراتورس_ATTR_ورابيد_يكسيبتيونس_بروسيسور` | `argh.decorators.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR` | ثابت |
| `ارغ_كومبليتيون_كومبليتيون_ينابليد` | `argh.completion.COMPLETION_ENABLED` | ثابت |
| `ارغ_كونستانتس_ATTR_ARGS` | `argh.constants.ATTR_ARGS` | ثابت |
| `ارغ_كونستانتس_ATTR_NAME` | `argh.constants.ATTR_NAME` | ثابت |
| `ارغ_كونستانتس_ATTR_الياسيس` | `argh.constants.ATTR_ALIASES` | ثابت |
| `ارغ_كونستانتس_ATTR_ورابيد_يكسيبتيونس` | `argh.constants.ATTR_WRAPPED_EXCEPTIONS` | ثابت |
| `ارغ_كونستانتس_ATTR_ورابيد_يكسيبتيونس_بروسيسور` | `argh.constants.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR` | ثابت |
| `ارغ_كونستانتس_DEST_فونكتيون` | `argh.constants.DEST_FUNCTION` | ثابت |
| `ارغ_كونستانتس_افتراضي_ارجومينت_تيمبلات` | `argh.constants.DEFAULT_ARGUMENT_TEMPLATE` | ثابت |
| `ارغ_ينتيراكتيون_MAX_كونفيرم_يتيراتيونس` | `argh.interaction.MAX_CONFIRM_ITERATIONS` | ثابت |
