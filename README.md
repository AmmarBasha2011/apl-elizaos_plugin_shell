# مكتبة elizaos_plugin_shell للغة APL

مكتبة elizaos_plugin_shell للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `elizaos_plugin_shell`.

## التثبيت

```
عمار مكتبة تحميل elizaos_plugin_shell
```

أو من داخل مشروعك:

```apl
استورد elizaos_plugin_shell
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `elizaos_plugin_shell`، فلازم تكون متسطبة:

```
pip install elizaos-plugin-shell
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 36، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد` | `elizaos_plugin_shell.types.ShellConfig` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد_فاليدات_ديريكتوري` | `elizaos_plugin_shell.types.ShellConfig.validate_directory` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد_فروم_ينف` | `elizaos_plugin_shell.types.ShellConfig.from_env` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_كوماند_نتيجة` | `elizaos_plugin_shell.types.CommandResult` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_كوماند_هيستوري_ينتري` | `elizaos_plugin_shell.types.CommandHistoryEntry` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون` | `elizaos_plugin_shell.types.FileOperation` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع` | `elizaos_plugin_shell.types.FileOperationType` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_اكتيون_نتيجة` | `elizaos_plugin_shell.actions.clear_history.ActionResult` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_اكتيون_يكسامبل` | `elizaos_plugin_shell.actions.clear_history.ActionExample` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون` | `elizaos_plugin_shell.actions.clear_history.ClearHistoryAction` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_فاليدات` | `elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.validate` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_هاندلير` | `elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.handler` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_يكسامبليس` | `elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.examples` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_جلب_شيل_اكتيون_ناميس` | `elizaos_plugin_shell.actions.get_shell_action_names` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_جلب_شيل_اكتيونس` | `elizaos_plugin_shell.actions.get_shell_actions` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_اكتيون_نتيجة` | `elizaos_plugin_shell.actions.execute_command.ActionResult` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_اكتيون_يكسامبل` | `elizaos_plugin_shell.actions.execute_command.ActionExample` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون` | `elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_فاليدات` | `elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.validate` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_هاندلير` | `elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.handler` | دالة |
| `يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_يكسامبليس` | `elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.examples` | دالة |
| `يليزاوس_بلوجين_شيل_بروفيديرس_جلب_شيل_بروفيدير_ناميس` | `elizaos_plugin_shell.providers.get_shell_provider_names` | دالة |
| `يليزاوس_بلوجين_شيل_بروفيديرس_جلب_شيل_بروفيديرس` | `elizaos_plugin_shell.providers.get_shell_providers` | دالة |
| `يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_بروفيدير_نتيجة` | `elizaos_plugin_shell.providers.shell_history.ProviderResult` | دالة |
| `يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_شيل_هيستوري_بروفيدير` | `elizaos_plugin_shell.providers.shell_history.ShellHistoryProvider` | دالة |
| `يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_شيل_هيستوري_بروفيدير_جلب` | `elizaos_plugin_shell.providers.shell_history.ShellHistoryProvider.get` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك` | `elizaos_plugin_shell.service.ShellService` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_امسح_كوماند_هيستوري` | `elizaos_plugin_shell.service.ShellService.clear_command_history` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_الويد_ديريكتوري` | `elizaos_plugin_shell.service.ShellService.get_allowed_directory` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_كورينت_ديريكتوري` | `elizaos_plugin_shell.service.ShellService.get_current_directory` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_كوماند_هيستوري` | `elizaos_plugin_shell.service.ShellService.get_command_history` | دالة |
| `يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_يكسيكوت_كوماند` | `elizaos_plugin_shell.service.ShellService.execute_command` | دالة |
| `يليزاوس_بلوجين_شيل_مسار_وتيلس_فاليدات_مسار` | `elizaos_plugin_shell.path_utils.validate_path` | دالة |
| `يليزاوس_بلوجين_شيل_مسار_وتيلس_هل_ساف_كوماند` | `elizaos_plugin_shell.path_utils.is_safe_command` | دالة |
| `يليزاوس_بلوجين_شيل_مسار_وتيلس_هل_فوربيدين_كوماند` | `elizaos_plugin_shell.path_utils.is_forbidden_command` | دالة |
| `يليزاوس_بلوجين_شيل_مسار_وتيلس_يكستراكت_أساس_كوماند` | `elizaos_plugin_shell.path_utils.extract_base_command` | دالة |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_COPY` | `elizaos_plugin_shell.types.FileOperationType.COPY` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_MKDIR` | `elizaos_plugin_shell.types.FileOperationType.MKDIR` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_MOVE` | `elizaos_plugin_shell.types.FileOperationType.MOVE` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_READ` | `elizaos_plugin_shell.types.FileOperationType.READ` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_WRITE` | `elizaos_plugin_shell.types.FileOperationType.WRITE` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_إنشاء` | `elizaos_plugin_shell.types.FileOperationType.CREATE` | ثابت |
| `يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_احذف` | `elizaos_plugin_shell.types.FileOperationType.DELETE` | ثابت |
| `يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_MAX_اوتبوت_طول` | `elizaos_plugin_shell.providers.shell_history.MAX_OUTPUT_LENGTH` | ثابت |
| `يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_ترونكات_سيجمينت_طول` | `elizaos_plugin_shell.providers.shell_history.TRUNCATE_SEGMENT_LENGTH` | ثابت |
| `يليزاوس_بلوجين_شيل_بلوجين_NAME` | `elizaos_plugin_shell.PLUGIN_NAME` | ثابت |
| `يليزاوس_بلوجين_شيل_بلوجين_ديسكريبتيون` | `elizaos_plugin_shell.PLUGIN_DESCRIPTION` | ثابت |
