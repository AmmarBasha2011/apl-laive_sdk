# مكتبة laive_sdk للغة APL

مكتبة laive للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `laive`.

## التثبيت

```
عمار مكتبة تحميل laive_sdk
```

أو من داخل مشروعك:

```apl
استورد laive
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `laive`، فلازم تكون متسطبة:

```
pip install laive-sdk
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليف_سدك_باتش_وبلود_ريسبونس` | `laive.sdk.BatchUploadResponse` | دالة |
| `ليف_سدك_كويري_ريسبونس` | `laive.sdk.QueryResponse` | دالة |
| `ليف_سدك_كويري_ريسبونس_بريتيبرينت` | `laive.sdk.QueryResponse.prettyprint` | دالة |
| `ليف_سدك_ليف_كلينت` | `laive.sdk.LaiveClient` | دالة |
| `ليف_سدك_ليف_كلينت_إنشاء_فاولت` | `laive.sdk.LaiveClient.create_vault` | دالة |
| `ليف_سدك_ليف_كلينت_احذف_فاولت` | `laive.sdk.LaiveClient.delete_vault` | دالة |
| `ليف_سدك_ليف_كلينت_جلب_تاسك_ستاتوس` | `laive.sdk.LaiveClient.get_task_status` | دالة |
| `ليف_سدك_ليف_كلينت_جلب_فاولت` | `laive.sdk.LaiveClient.get_vault` | دالة |
| `ليف_سدك_ليف_كلينت_جلب_فاولتس` | `laive.sdk.LaiveClient.get_vaults` | دالة |
| `ليف_سدك_ليف_كلينت_كويري` | `laive.sdk.LaiveClient.query` | دالة |
| `ليف_سدك_ليف_كلينت_وبلود_فيليس` | `laive.sdk.LaiveClient.upload_files` | دالة |
