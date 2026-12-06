"""مولّد تلقائياً — مكتبة openapi3 لـ APL.

مكتبة openapi3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openapi3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENAPI3_FUNCS = {
    "وبينابي_3_باثس_باراميتير": "openapi3.paths.Parameter",
    "وبينابي_3_باثس_ريسبونس": "openapi3.paths.Response",
    "وبينابي_3_باثس_ريكويست_بودي": "openapi3.paths.RequestBody",
    "وبينابي_3_باثس_سيكوريتي_ريكويريمينت": "openapi3.paths.SecurityRequirement",
    "وبينابي_3_باثس_سيكوريتي_ريكويريمينت_كان_بارس": "openapi3.paths.SecurityRequirement.can_parse",
    "وبينابي_3_باثس_لينك": "openapi3.paths.Link",
    "وبينابي_3_باثس_مسار": "openapi3.paths.Path",
    "وبينابي_3_باثس_ميديا_نوع": "openapi3.paths.MediaType",
    "وبينابي_3_باثس_وبيراتيون": "openapi3.paths.Operation",
    "وبينابي_3_باثس_وبيراتيون_ريكويست": "openapi3.paths.Operation.request",
    "وبينابي_3_تاج_تاج": "openapi3.tag.Tag",
    "وبينابي_3_جينيرال_ريفيرينك": "openapi3.general.Reference",
    "وبينابي_3_جينيرال_ريفيرينك_كان_بارس": "openapi3.general.Reference.can_parse",
    "وبينابي_3_جينيرال_يكستيرنال_دوكومينتاتيون": "openapi3.general.ExternalDocumentation",
    "وبينابي_3_ستشيماس_ستشيما": "openapi3.schemas.Schema",
    "وبينابي_3_ستشيماس_ستشيما_جلب_ريكويست_نوع": "openapi3.schemas.Schema.get_request_type",
    "وبينابي_3_ستشيماس_ستشيما_جلب_نوع": "openapi3.schemas.Schema.get_type",
    "وبينابي_3_ستشيماس_ستشيما_ريكويست_موديل": "openapi3.schemas.Schema.request_model",
    "وبينابي_3_ستشيماس_ستشيما_موديل": "openapi3.schemas.Schema.model",
    "وبينابي_3_ستشيماس_موديل": "openapi3.schemas.Model",
    "وبينابي_3_سيرفيرس_سيرفير": "openapi3.servers.Server",
    "وبينابي_3_سيرفيرس_سيرفير_فاريابل": "openapi3.servers.ServerVariable",
    "وبينابي_3_سيكوريتي_سيكوريتي_ستشيم": "openapi3.security.SecurityScheme",
    "وبينابي_3_كومبونينتس_كومبونينتس": "openapi3.components.Components",
    "وبينابي_3_معلومات_كونتاكت": "openapi3.info.Contact",
    "وبينابي_3_معلومات_ليسينس": "openapi3.info.License",
    "وبينابي_3_معلومات_معلومات": "openapi3.info.Info",
    "وبينابي_3_وبجيكت_أساس_ريس_عند_ونكنون_نوع": "openapi3.object_base.raise_on_unknown_type",
    "وبينابي_3_وبجيكت_أساس_ريفيرينك_بروكسي": "openapi3.object_base.ReferenceProxy",
    "وبينابي_3_وبجيكت_أساس_طبّق": "openapi3.object_base.Map",
    "وبينابي_3_وبجيكت_أساس_طبّق_جلب_مسار": "openapi3.object_base.Map.get_path",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس": "openapi3.object_base.ObjectBase",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_بارس_قائمة": "openapi3.object_base.ObjectBase.parse_list",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_جلب_مسار": "openapi3.object_base.ObjectBase.get_path",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_جلب_وبجيكت_نوع": "openapi3.object_base.ObjectBase.get_object_type",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_كان_بارس": "openapi3.object_base.ObjectBase.can_parse",
    "وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_مفتاح_كونتينيد": "openapi3.object_base.ObjectBase.key_contained",
    "وبينابي_3_وبينابي_افتح_API": "openapi3.openapi.OpenAPI",
    "وبينابي_3_وبينابي_افتح_API_اوثينتيكات": "openapi3.openapi.OpenAPI.authenticate",
    "وبينابي_3_وبينابي_افتح_API_اوثينتيكت": "openapi3.openapi.OpenAPI.authenticte",
    "وبينابي_3_وبينابي_افتح_API_ريسولف_مسار": "openapi3.openapi.OpenAPI.resolve_path",
    "وبينابي_3_وبينابي_افتح_API_سجل_سبيك_خطأ": "openapi3.openapi.OpenAPI.log_spec_error",
    "وبينابي_3_وبينابي_افتح_API_يرورس": "openapi3.openapi.OpenAPI.errors",
    "وبينابي_3_وبينابي_وبيراتيون_كالابل": "openapi3.openapi.OperationCallable",
    "وبينابي_3_يرورس_ريفيرينك_ريسولوتيون_خطأ": "openapi3.errors.ReferenceResolutionError",
    "وبينابي_3_يرورس_سبيك_خطأ": "openapi3.errors.SpecError",
    "وبينابي_3_يرورس_موديل_خطأ": "openapi3.errors.ModelError",
    "وبينابي_3_يرورس_ونيكسبيكتيد_ريسبونس_خطأ": "openapi3.errors.UnexpectedResponseError",
    "وبينابي_3_يكسامبل_يكسامبل": "openapi3.example.Example",
}

OPENAPI3_CONSTS = {
    "وبينابي_3_وبجيكت_أساس_IS_بيثون_2": "openapi3.object_base.IS_PYTHON_2",
}

IMPORT_MODULES = ['openapi3', 'openapi3.components', 'openapi3.errors', 'openapi3.example', 'openapi3.general', 'openapi3.info', 'openapi3.object_base', 'openapi3.openapi', 'openapi3.paths', 'openapi3.schemas', 'openapi3.security', 'openapi3.servers', 'openapi3.tag']
IMPORT_CHECK = r"(?<![\w.])(?:openapi3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENAPI3_HELP = [
    "# openapi3 - مكتبة openapi3 للغة APL",
]

_OPENAPI3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openapi3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENAPI3_CONSTS:
        return OPENAPI3_CONSTS[word]
    if word in OPENAPI3_FUNCS:
        return OPENAPI3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENAPI3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENAPI3_TOKEN.sub(_openapi3_replace, text)
