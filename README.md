# مكتبة iflow_mcp_aws_pricing_mcp للغة APL

مكتبة lambda للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lambda`.

## التثبيت

```
عمار مكتبة تحميل iflow_mcp_aws_pricing_mcp
```

أو من داخل مشروعك:

```apl
استورد lambda
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lambda`، فلازم تكون متسطبة:

```
pip install iflow-mcp_aws-pricing-mcp
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 15، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لامبدا_لامبدا_هاندلير_إنشاء_خطأ_ريسبونس` | `lambda.lambda_handler.create_error_response` | دالة |
| `لامبدا_لامبدا_هاندلير_إنشاء_سوكسيس_ريسبونس` | `lambda.lambda_handler.create_success_response` | دالة |
| `لامبدا_لامبدا_هاندلير_بروسيس_مكب_ريكويست` | `lambda.lambda_handler.process_mcp_request` | دالة |
| `لامبدا_لامبدا_هاندلير_دونلود_اند_ذاكرة_مؤقتة_بريسينج_بيانات` | `lambda.lambda_handler.download_and_cache_pricing_data` | دالة |
| `لامبدا_لامبدا_هاندلير_سجل_خطأ` | `lambda.lambda_handler.log_error` | دالة |
| `لامبدا_لامبدا_هاندلير_لامبدا_هاندلير` | `lambda.lambda_handler.lambda_handler` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_برومبتس_جلب` | `lambda.lambda_handler.handle_prompts_get` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_برومبتس_قائمة` | `lambda.lambda_handler.handle_prompts_list` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_بينج` | `lambda.lambda_handler.handle_ping` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_تولس_استدعاء` | `lambda.lambda_handler.handle_tools_call` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_تولس_قائمة` | `lambda.lambda_handler.handle_tools_list` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_ريساورسيس_اقرأ` | `lambda.lambda_handler.handle_resources_read` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_ريساورسيس_قائمة` | `lambda.lambda_handler.handle_resources_list` | دالة |
| `لامبدا_لامبدا_هاندلير_هاندل_ينيتياليز` | `lambda.lambda_handler.handle_initialize` | دالة |
| `لامبدا_لامبدا_هاندلير_يك_2_ينستانسيس_بريسينج` | `lambda.lambda_handler.ec2_instances_pricing` | دالة |
| `لامبدا_لامبدا_هاندلير_CACHE_دوراتيون` | `lambda.lambda_handler.CACHE_DURATION` | ثابت |
| `لامبدا_لامبدا_هاندلير_بروتوكول_فيرسيون` | `lambda.lambda_handler.PROTOCOL_VERSION` | ثابت |
| `لامبدا_لامبدا_هاندلير_بريسينج_DATA_LAST_حدّث` | `lambda.lambda_handler.PRICING_DATA_LAST_UPDATE` | ثابت |
