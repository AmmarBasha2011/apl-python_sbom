Last updated: 2026-12-05

# مكتبة python_sbom للغة APL

مكتبة python_sbom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `python_sbom`.

## التثبيت

```
عمار مكتبة تحميل python_sbom
```

أو من داخل مشروعك:

```apl
استورد python_sbom
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `python_sbom`، فلازم تكون متسطبة:

```
pip install python-sbom
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 8، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيثون_سبوم_باكيند_بويلد_سديست` | `python_sbom.backend.build_sdist` | دالة |
| `بيثون_سبوم_باكيند_بويلد_وهيل` | `python_sbom.backend.build_wheel` | دالة |
| `بيثون_سبوم_بدم_سبوم_بويلد_هوك` | `python_sbom.pdm.SbomBuildHook` | دالة |
| `بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_حدّث_فيليس` | `python_sbom.pdm.SbomBuildHook.pdm_build_update_files` | دالة |
| `بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_فيناليز` | `python_sbom.pdm.SbomBuildHook.pdm_build_finalize` | دالة |
| `بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_هوك_ينابليد` | `python_sbom.pdm.SbomBuildHook.pdm_build_hook_enabled` | دالة |
| `بيثون_سبوم_بدم_سبوم_بويلد_هوك_بدم_بويلد_ينيتياليز` | `python_sbom.pdm.SbomBuildHook.pdm_build_initialize` | دالة |
| `بيثون_سبوم_سيتوبتولس_فيناليز_ديستريبوتيون_خيارات` | `python_sbom.setuptools.finalize_distribution_options` | دالة |
| `بيثون_سبوم_باكيند_ريفيسيون_FILE` | `python_sbom.backend.REVISION_FILE` | ثابت |
| `بيثون_سبوم_بدم_TYPE_تشيكينج` | `python_sbom.pdm.TYPE_CHECKING` | ثابت |
| `بيثون_سبوم_بدم_ريفيسيون_FILE` | `python_sbom.pdm.REVISION_FILE` | ثابت |
| `بيثون_سبوم_سيتوبتولس_TYPE_تشيكينج` | `python_sbom.setuptools.TYPE_CHECKING` | ثابت |
| `بيثون_سبوم_سيتوبتولس_ريفيسيون_FILE` | `python_sbom.setuptools.REVISION_FILE` | ثابت |
