"""مولّد تلقائياً — مكتبة colcon_argcomplete لـ APL.

مكتبة colcon_argcomplete للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colcon_argcomplete، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLCON_ARGCOMPLETE_FUNCS = {
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_ارجكومبليت_كومبليتير_يكستينسيون_بوينت": "colcon_argcomplete.argcomplete_completer.ArgcompleteCompleterExtensionPoint",
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_ارجكومبليت_كومبليتير_يكستينسيون_بوينت_جلب_كومبليتير": "colcon_argcomplete.argcomplete_completer.ArgcompleteCompleterExtensionPoint.get_completer",
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_جلب_ارجكومبليت_كومبليتير": "colcon_argcomplete.argcomplete_completer.get_argcomplete_completer",
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_جلب_ارجكومبليت_كومبليتير_يكستينسيونس": "colcon_argcomplete.argcomplete_completer.get_argcomplete_completer_extensions",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_ارجومينت_بارسير_مزخرف": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteArgumentParserDecorator",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_ارجومينت_بارسير_مزخرف_ديكورات_ارجومينت_بارسير": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteArgumentParserDecorator.decorate_argument_parser",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_مزخرف": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteDecorator",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_مزخرف_أضف_ارجومينت": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteDecorator.add_argument",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_مزخرف_بارس_ارجس": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteDecorator.parse_args",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_ارجكومبليت_مزخرف_بارس_كنون_ارجس": "colcon_argcomplete.argument_parser.argcomplete.ArgcompleteDecorator.parse_known_args",
    "كولكون_ارجكومبليت_ارجومينت_بارسير_ارجكومبليت_كومبليتير_باكاج_اسم_باكاج_اسم_كومبليتير": "colcon_argcomplete.argument_parser.argcomplete.completer.package_name.package_name_completer",
}

COLCON_ARGCOMPLETE_CONSTS = {
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_ارجكومبليت_كومبليتير_يكستينسيون_بوينت_بريوريتي": "colcon_argcomplete.argcomplete_completer.ArgcompleteCompleterExtensionPoint.PRIORITY",
    "كولكون_ارجكومبليت_ارجكومبليت_كومبليتير_ارجكومبليت_كومبليتير_يكستينسيون_بوينت_يكستينسيون_POINT_فيرسيون": "colcon_argcomplete.argcomplete_completer.ArgcompleteCompleterExtensionPoint.EXTENSION_POINT_VERSION",
}

IMPORT_MODULES = ['colcon_argcomplete', 'colcon_argcomplete.argcomplete_completer', 'colcon_argcomplete.argument_parser.argcomplete', 'colcon_argcomplete.argument_parser.argcomplete.completer.package_name']
IMPORT_CHECK = r"(?<![\w.])(?:colcon_argcomplete)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLCON_ARGCOMPLETE_HELP = [
    "# colcon_argcomplete - مكتبة colcon_argcomplete للغة APL",
]

_COLCON_ARGCOMPLETE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colcon_argcomplete_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLCON_ARGCOMPLETE_CONSTS:
        return COLCON_ARGCOMPLETE_CONSTS[word]
    if word in COLCON_ARGCOMPLETE_FUNCS:
        return COLCON_ARGCOMPLETE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLCON_ARGCOMPLETE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLCON_ARGCOMPLETE_TOKEN.sub(_colcon_argcomplete_replace, text)
