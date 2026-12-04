"""مولّد تلقائياً — مكتبة argh لـ APL.

مكتبة argh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية argh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARGH_FUNCS = {
    "ارغ_اسيمبلينج_أضف_سوبكوماندس": "argh.assembling.add_subcommands",
    "ارغ_اسيمبلينج_أضف_كوماندس": "argh.assembling.add_commands",
    "ارغ_اسيمبلينج_ارجومينت_اسم_مابينج_خطأ": "argh.assembling.ArgumentNameMappingError",
    "ارغ_اسيمبلينج_اسم_مابينج_بوليسي": "argh.assembling.NameMappingPolicy",
    "ارغ_اسيمبلينج_تيبينج_هينت_ارج_سبيك_جويسير": "argh.assembling.TypingHintArgSpecGuesser",
    "ارغ_اسيمبلينج_تيبينج_هينت_ارج_سبيك_جويسير_تيبينج_هينت_إلى_ارج_سبيك_بارامس": "argh.assembling.TypingHintArgSpecGuesser.typing_hint_to_arg_spec_params",
    "ارغ_اسيمبلينج_جويس_يكسترا_بارسير_أضف_ارجومينت_سبيك_كوارجس": "argh.assembling.guess_extra_parser_add_argument_spec_kwargs",
    "ارغ_اسيمبلينج_ضبط_افتراضي_كوماند": "argh.assembling.set_default_command",
    "ارغ_اسيمبلينج_ينفير_ارجسبيكس_فروم_فونكتيون": "argh.assembling.infer_argspecs_from_function",
    "ارغ_دتو_بارسير_أضف_ارجومينت_سبيك": "argh.dto.ParserAddArgumentSpec",
    "ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_جلب_كل_كوارجس": "argh.dto.ParserAddArgumentSpec.get_all_kwargs",
    "ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_حدّث": "argh.dto.ParserAddArgumentSpec.update",
    "ارغ_دتو_بارسير_أضف_ارجومينت_سبيك_ماك_فروم_كوارجس": "argh.dto.ParserAddArgumentSpec.make_from_kwargs",
    "ارغ_دتو_نوت_ديفينيد": "argh.dto.NotDefined",
    "ارغ_ديسباتشينج_ارغ_ناميسباك": "argh.dispatching.ArghNamespace",
    "ارغ_ديسباتشينج_ارغ_ناميسباك_جلب_فونكتيون": "argh.dispatching.ArghNamespace.get_function",
    "ارغ_ديسباتشينج_بارس_اند_ريسولف": "argh.dispatching.parse_and_resolve",
    "ارغ_ديسباتشينج_ديسباتش": "argh.dispatching.dispatch",
    "ارغ_ديسباتشينج_ديسباتش_كوماند": "argh.dispatching.dispatch_command",
    "ارغ_ديسباتشينج_ديسباتش_كوماندس": "argh.dispatching.dispatch_commands",
    "ارغ_ديسباتشينج_شغّل_يندبوينت_فونكتيون": "argh.dispatching.run_endpoint_function",
    "ارغ_ديسباتشينج_ينتري_بوينت": "argh.dispatching.EntryPoint",
    "ارغ_ديكوراتورس_ارج": "argh.decorators.arg",
    "ارغ_ديكوراتورس_الياسيس": "argh.decorators.aliases",
    "ارغ_ديكوراتورس_ناميد": "argh.decorators.named",
    "ارغ_ديكوراتورس_وراب_يرورس": "argh.decorators.wrap_errors",
    "ارغ_كومبليتيون_اوتوكومبليت": "argh.completion.autocomplete",
    "ارغ_كونستانتس_كوستوم_فورماتير": "argh.constants.CustomFormatter",
    "ارغ_هيلبيرس_ارغ_بارسير": "argh.helpers.ArghParser",
    "ارغ_هيلبيرس_ارغ_بارسير_أضف_كوماندس": "argh.helpers.ArghParser.add_commands",
    "ارغ_هيلبيرس_ارغ_بارسير_اوتوكومبليت": "argh.helpers.ArghParser.autocomplete",
    "ارغ_هيلبيرس_ارغ_بارسير_بارس_ارجس": "argh.helpers.ArghParser.parse_args",
    "ارغ_هيلبيرس_ارغ_بارسير_ديسباتش": "argh.helpers.ArghParser.dispatch",
    "ارغ_هيلبيرس_ارغ_بارسير_ضبط_افتراضي_كوماند": "argh.helpers.ArghParser.set_default_command",
    "ارغ_وتيلس_ارغ_خطأ": "argh.utils.ArghError",
    "ارغ_وتيلس_تو_كثير_بوسيتيونال_ارجومينت_ناميس": "argh.utils.TooManyPositionalArgumentNames",
    "ارغ_وتيلس_جلب_سوبارسيرس": "argh.utils.get_subparsers",
    "ارغ_وتيلس_سوبارسيرس_نوت_ديفينيد_خطأ": "argh.utils.SubparsersNotDefinedError",
    "ارغ_وتيلس_كلي_ارج_إلى_فونك_ارج_جويسينج_خطأ": "argh.utils.CliArgToFuncArgGuessingError",
    "ارغ_وتيلس_ميكسيد_بوسيتيونال_اند_وبتيونال_ارجس_خطأ": "argh.utils.MixedPositionalAndOptionalArgsError",
    "ارغ_وتيلس_نيف_جويس_فونك_ارج_اسم": "argh.utils.naive_guess_func_arg_name",
    "ارغ_وتيلس_ونيندينت": "argh.utils.unindent",
    "ارغ_يكسيبتيونس_اسيمبلينج_خطأ": "argh.exceptions.AssemblingError",
    "ارغ_يكسيبتيونس_ديسباتشينج_خطأ": "argh.exceptions.DispatchingError",
    "ارغ_يكسيبتيونس_كوماند_خطأ": "argh.exceptions.CommandError",
    "ارغ_ينتيراكتيون_كونفيرم": "argh.interaction.confirm",
}

ARGH_CONSTS = {
    "ارغ_اسيمبلينج_ATTR_ARGS": "argh.assembling.ATTR_ARGS",
    "ارغ_اسيمبلينج_ATTR_NAME": "argh.assembling.ATTR_NAME",
    "ارغ_اسيمبلينج_ATTR_الياسيس": "argh.assembling.ATTR_ALIASES",
    "ارغ_اسيمبلينج_DEST_فونكتيون": "argh.assembling.DEST_FUNCTION",
    "ارغ_اسيمبلينج_ZERO_OR_MORE": "argh.assembling.ZERO_OR_MORE",
    "ارغ_اسيمبلينج_افتراضي_ارجومينت_تيمبلات": "argh.assembling.DEFAULT_ARGUMENT_TEMPLATE",
    "ارغ_اسيمبلينج_كومبليتيون_ينابليد": "argh.assembling.COMPLETION_ENABLED",
    "ارغ_اسيمبلينج_وبتيونال": "argh.assembling.OPTIONAL",
    "ارغ_ديسباتشينج_ATTR_ورابيد_يكسيبتيونس": "argh.dispatching.ATTR_WRAPPED_EXCEPTIONS",
    "ارغ_ديسباتشينج_ATTR_ورابيد_يكسيبتيونس_بروسيسور": "argh.dispatching.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR",
    "ارغ_ديسباتشينج_DEST_فونكتيون": "argh.dispatching.DEST_FUNCTION",
    "ارغ_ديكوراتورس_ATTR_ARGS": "argh.decorators.ATTR_ARGS",
    "ارغ_ديكوراتورس_ATTR_NAME": "argh.decorators.ATTR_NAME",
    "ارغ_ديكوراتورس_ATTR_الياسيس": "argh.decorators.ATTR_ALIASES",
    "ارغ_ديكوراتورس_ATTR_ورابيد_يكسيبتيونس": "argh.decorators.ATTR_WRAPPED_EXCEPTIONS",
    "ارغ_ديكوراتورس_ATTR_ورابيد_يكسيبتيونس_بروسيسور": "argh.decorators.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR",
    "ارغ_كومبليتيون_كومبليتيون_ينابليد": "argh.completion.COMPLETION_ENABLED",
    "ارغ_كونستانتس_ATTR_ARGS": "argh.constants.ATTR_ARGS",
    "ارغ_كونستانتس_ATTR_NAME": "argh.constants.ATTR_NAME",
    "ارغ_كونستانتس_ATTR_الياسيس": "argh.constants.ATTR_ALIASES",
    "ارغ_كونستانتس_ATTR_ورابيد_يكسيبتيونس": "argh.constants.ATTR_WRAPPED_EXCEPTIONS",
    "ارغ_كونستانتس_ATTR_ورابيد_يكسيبتيونس_بروسيسور": "argh.constants.ATTR_WRAPPED_EXCEPTIONS_PROCESSOR",
    "ارغ_كونستانتس_DEST_فونكتيون": "argh.constants.DEST_FUNCTION",
    "ارغ_كونستانتس_افتراضي_ارجومينت_تيمبلات": "argh.constants.DEFAULT_ARGUMENT_TEMPLATE",
    "ارغ_ينتيراكتيون_MAX_كونفيرم_يتيراتيونس": "argh.interaction.MAX_CONFIRM_ITERATIONS",
}

IMPORT_MODULES = ['argh', 'argh.assembling', 'argh.completion', 'argh.constants', 'argh.decorators', 'argh.dispatching', 'argh.dto', 'argh.exceptions', 'argh.helpers', 'argh.interaction', 'argh.utils']
IMPORT_CHECK = r"(?<![\w.])(?:argh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARGH_HELP = [
    "# argh - مكتبة argh للغة APL",
]

_ARGH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _argh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARGH_CONSTS:
        return ARGH_CONSTS[word]
    if word in ARGH_FUNCS:
        return ARGH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARGH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARGH_TOKEN.sub(_argh_replace, text)
