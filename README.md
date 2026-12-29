Last updated: 2026-12-06

# مكتبة openapi3 للغة APL

مكتبة openapi3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openapi3`.

## التثبيت

```
عمار مكتبة تحميل openapi3
```

أو من داخل مشروعك:

```apl
استورد openapi3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openapi3`، فلازم تكون متسطبة:

```
pip install openapi3
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 49، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينابي_3_باثس_باراميتير` | `openapi3.paths.Parameter` | دالة |
| `وبينابي_3_باثس_ريسبونس` | `openapi3.paths.Response` | دالة |
| `وبينابي_3_باثس_ريكويست_بودي` | `openapi3.paths.RequestBody` | دالة |
| `وبينابي_3_باثس_سيكوريتي_ريكويريمينت` | `openapi3.paths.SecurityRequirement` | دالة |
| `وبينابي_3_باثس_سيكوريتي_ريكويريمينت_كان_بارس` | `openapi3.paths.SecurityRequirement.can_parse` | دالة |
| `وبينابي_3_باثس_لينك` | `openapi3.paths.Link` | دالة |
| `وبينابي_3_باثس_مسار` | `openapi3.paths.Path` | دالة |
| `وبينابي_3_باثس_ميديا_نوع` | `openapi3.paths.MediaType` | دالة |
| `وبينابي_3_باثس_وبيراتيون` | `openapi3.paths.Operation` | دالة |
| `وبينابي_3_باثس_وبيراتيون_ريكويست` | `openapi3.paths.Operation.request` | دالة |
| `وبينابي_3_تاج_تاج` | `openapi3.tag.Tag` | دالة |
| `وبينابي_3_جينيرال_ريفيرينك` | `openapi3.general.Reference` | دالة |
| `وبينابي_3_جينيرال_ريفيرينك_كان_بارس` | `openapi3.general.Reference.can_parse` | دالة |
| `وبينابي_3_جينيرال_يكستيرنال_دوكومينتاتيون` | `openapi3.general.ExternalDocumentation` | دالة |
| `وبينابي_3_ستشيماس_ستشيما` | `openapi3.schemas.Schema` | دالة |
| `وبينابي_3_ستشيماس_ستشيما_جلب_ريكويست_نوع` | `openapi3.schemas.Schema.get_request_type` | دالة |
| `وبينابي_3_ستشيماس_ستشيما_جلب_نوع` | `openapi3.schemas.Schema.get_type` | دالة |
| `وبينابي_3_ستشيماس_ستشيما_ريكويست_موديل` | `openapi3.schemas.Schema.request_model` | دالة |
| `وبينابي_3_ستشيماس_ستشيما_موديل` | `openapi3.schemas.Schema.model` | دالة |
| `وبينابي_3_ستشيماس_موديل` | `openapi3.schemas.Model` | دالة |
| `وبينابي_3_سيرفيرس_سيرفير` | `openapi3.servers.Server` | دالة |
| `وبينابي_3_سيرفيرس_سيرفير_فاريابل` | `openapi3.servers.ServerVariable` | دالة |
| `وبينابي_3_سيكوريتي_سيكوريتي_ستشيم` | `openapi3.security.SecurityScheme` | دالة |
| `وبينابي_3_كومبونينتس_كومبونينتس` | `openapi3.components.Components` | دالة |
| `وبينابي_3_معلومات_كونتاكت` | `openapi3.info.Contact` | دالة |
| `وبينابي_3_معلومات_ليسينس` | `openapi3.info.License` | دالة |
| `وبينابي_3_معلومات_معلومات` | `openapi3.info.Info` | دالة |
| `وبينابي_3_وبجيكت_أساس_ريس_عند_ونكنون_نوع` | `openapi3.object_base.raise_on_unknown_type` | دالة |
| `وبينابي_3_وبجيكت_أساس_ريفيرينك_بروكسي` | `openapi3.object_base.ReferenceProxy` | دالة |
| `وبينابي_3_وبجيكت_أساس_طبّق` | `openapi3.object_base.Map` | دالة |
| `وبينابي_3_وبجيكت_أساس_طبّق_جلب_مسار` | `openapi3.object_base.Map.get_path` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس` | `openapi3.object_base.ObjectBase` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_بارس_قائمة` | `openapi3.object_base.ObjectBase.parse_list` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_جلب_مسار` | `openapi3.object_base.ObjectBase.get_path` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_جلب_وبجيكت_نوع` | `openapi3.object_base.ObjectBase.get_object_type` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_كان_بارس` | `openapi3.object_base.ObjectBase.can_parse` | دالة |
| `وبينابي_3_وبجيكت_أساس_وبجيكت_أساس_مفتاح_كونتينيد` | `openapi3.object_base.ObjectBase.key_contained` | دالة |
| `وبينابي_3_وبينابي_افتح_API` | `openapi3.openapi.OpenAPI` | دالة |
| `وبينابي_3_وبينابي_افتح_API_اوثينتيكات` | `openapi3.openapi.OpenAPI.authenticate` | دالة |
| `وبينابي_3_وبينابي_افتح_API_اوثينتيكت` | `openapi3.openapi.OpenAPI.authenticte` | دالة |
| `وبينابي_3_وبينابي_افتح_API_ريسولف_مسار` | `openapi3.openapi.OpenAPI.resolve_path` | دالة |
| `وبينابي_3_وبينابي_افتح_API_سجل_سبيك_خطأ` | `openapi3.openapi.OpenAPI.log_spec_error` | دالة |
| `وبينابي_3_وبينابي_افتح_API_يرورس` | `openapi3.openapi.OpenAPI.errors` | دالة |
| `وبينابي_3_وبينابي_وبيراتيون_كالابل` | `openapi3.openapi.OperationCallable` | دالة |
| `وبينابي_3_يرورس_ريفيرينك_ريسولوتيون_خطأ` | `openapi3.errors.ReferenceResolutionError` | دالة |
| `وبينابي_3_يرورس_سبيك_خطأ` | `openapi3.errors.SpecError` | دالة |
| `وبينابي_3_يرورس_موديل_خطأ` | `openapi3.errors.ModelError` | دالة |
| `وبينابي_3_يرورس_ونيكسبيكتيد_ريسبونس_خطأ` | `openapi3.errors.UnexpectedResponseError` | دالة |
| `وبينابي_3_يكسامبل_يكسامبل` | `openapi3.example.Example` | دالة |
| `وبينابي_3_وبجيكت_أساس_IS_بيثون_2` | `openapi3.object_base.IS_PYTHON_2` | ثابت |
