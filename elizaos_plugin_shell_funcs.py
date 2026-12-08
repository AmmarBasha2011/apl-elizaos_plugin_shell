"""مولّد تلقائياً — مكتبة elizaos_plugin_shell لـ APL.

مكتبة elizaos_plugin_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية elizaos_plugin_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELIZAOS_PLUGIN_SHELL_FUNCS = {
    "يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد": "elizaos_plugin_shell.types.ShellConfig",
    "يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد_فاليدات_ديريكتوري": "elizaos_plugin_shell.types.ShellConfig.validate_directory",
    "يليزاوس_بلوجين_شيل_أنواع_شيل_إعداد_فروم_ينف": "elizaos_plugin_shell.types.ShellConfig.from_env",
    "يليزاوس_بلوجين_شيل_أنواع_كوماند_نتيجة": "elizaos_plugin_shell.types.CommandResult",
    "يليزاوس_بلوجين_شيل_أنواع_كوماند_هيستوري_ينتري": "elizaos_plugin_shell.types.CommandHistoryEntry",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون": "elizaos_plugin_shell.types.FileOperation",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع": "elizaos_plugin_shell.types.FileOperationType",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_اكتيون_نتيجة": "elizaos_plugin_shell.actions.clear_history.ActionResult",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_اكتيون_يكسامبل": "elizaos_plugin_shell.actions.clear_history.ActionExample",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون": "elizaos_plugin_shell.actions.clear_history.ClearHistoryAction",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_فاليدات": "elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.validate",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_هاندلير": "elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.handler",
    "يليزاوس_بلوجين_شيل_اكتيونس_امسح_هيستوري_امسح_هيستوري_اكتيون_يكسامبليس": "elizaos_plugin_shell.actions.clear_history.ClearHistoryAction.examples",
    "يليزاوس_بلوجين_شيل_اكتيونس_جلب_شيل_اكتيون_ناميس": "elizaos_plugin_shell.actions.get_shell_action_names",
    "يليزاوس_بلوجين_شيل_اكتيونس_جلب_شيل_اكتيونس": "elizaos_plugin_shell.actions.get_shell_actions",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_اكتيون_نتيجة": "elizaos_plugin_shell.actions.execute_command.ActionResult",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_اكتيون_يكسامبل": "elizaos_plugin_shell.actions.execute_command.ActionExample",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون": "elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_فاليدات": "elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.validate",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_هاندلير": "elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.handler",
    "يليزاوس_بلوجين_شيل_اكتيونس_يكسيكوت_كوماند_يكسيكوت_كوماند_اكتيون_يكسامبليس": "elizaos_plugin_shell.actions.execute_command.ExecuteCommandAction.examples",
    "يليزاوس_بلوجين_شيل_بروفيديرس_جلب_شيل_بروفيدير_ناميس": "elizaos_plugin_shell.providers.get_shell_provider_names",
    "يليزاوس_بلوجين_شيل_بروفيديرس_جلب_شيل_بروفيديرس": "elizaos_plugin_shell.providers.get_shell_providers",
    "يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_بروفيدير_نتيجة": "elizaos_plugin_shell.providers.shell_history.ProviderResult",
    "يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_شيل_هيستوري_بروفيدير": "elizaos_plugin_shell.providers.shell_history.ShellHistoryProvider",
    "يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_شيل_هيستوري_بروفيدير_جلب": "elizaos_plugin_shell.providers.shell_history.ShellHistoryProvider.get",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك": "elizaos_plugin_shell.service.ShellService",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_امسح_كوماند_هيستوري": "elizaos_plugin_shell.service.ShellService.clear_command_history",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_الويد_ديريكتوري": "elizaos_plugin_shell.service.ShellService.get_allowed_directory",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_كورينت_ديريكتوري": "elizaos_plugin_shell.service.ShellService.get_current_directory",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_جلب_كوماند_هيستوري": "elizaos_plugin_shell.service.ShellService.get_command_history",
    "يليزاوس_بلوجين_شيل_سيرفيك_شيل_سيرفيك_يكسيكوت_كوماند": "elizaos_plugin_shell.service.ShellService.execute_command",
    "يليزاوس_بلوجين_شيل_مسار_وتيلس_فاليدات_مسار": "elizaos_plugin_shell.path_utils.validate_path",
    "يليزاوس_بلوجين_شيل_مسار_وتيلس_هل_ساف_كوماند": "elizaos_plugin_shell.path_utils.is_safe_command",
    "يليزاوس_بلوجين_شيل_مسار_وتيلس_هل_فوربيدين_كوماند": "elizaos_plugin_shell.path_utils.is_forbidden_command",
    "يليزاوس_بلوجين_شيل_مسار_وتيلس_يكستراكت_أساس_كوماند": "elizaos_plugin_shell.path_utils.extract_base_command",
}

ELIZAOS_PLUGIN_SHELL_CONSTS = {
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_COPY": "elizaos_plugin_shell.types.FileOperationType.COPY",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_MKDIR": "elizaos_plugin_shell.types.FileOperationType.MKDIR",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_MOVE": "elizaos_plugin_shell.types.FileOperationType.MOVE",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_READ": "elizaos_plugin_shell.types.FileOperationType.READ",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_WRITE": "elizaos_plugin_shell.types.FileOperationType.WRITE",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_إنشاء": "elizaos_plugin_shell.types.FileOperationType.CREATE",
    "يليزاوس_بلوجين_شيل_أنواع_ملف_وبيراتيون_نوع_احذف": "elizaos_plugin_shell.types.FileOperationType.DELETE",
    "يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_MAX_اوتبوت_طول": "elizaos_plugin_shell.providers.shell_history.MAX_OUTPUT_LENGTH",
    "يليزاوس_بلوجين_شيل_بروفيديرس_شيل_هيستوري_ترونكات_سيجمينت_طول": "elizaos_plugin_shell.providers.shell_history.TRUNCATE_SEGMENT_LENGTH",
    "يليزاوس_بلوجين_شيل_بلوجين_NAME": "elizaos_plugin_shell.PLUGIN_NAME",
    "يليزاوس_بلوجين_شيل_بلوجين_ديسكريبتيون": "elizaos_plugin_shell.PLUGIN_DESCRIPTION",
}

IMPORT_MODULES = ['elizaos_plugin_shell', 'elizaos_plugin_shell.actions', 'elizaos_plugin_shell.actions.clear_history', 'elizaos_plugin_shell.actions.execute_command', 'elizaos_plugin_shell.path_utils', 'elizaos_plugin_shell.providers', 'elizaos_plugin_shell.providers.shell_history', 'elizaos_plugin_shell.service', 'elizaos_plugin_shell.types']
IMPORT_CHECK = r"(?<![\w.])(?:elizaos_plugin_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELIZAOS_PLUGIN_SHELL_HELP = [
    "# elizaos_plugin_shell - مكتبة elizaos_plugin_shell للغة APL",
]

_ELIZAOS_PLUGIN_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _elizaos_plugin_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELIZAOS_PLUGIN_SHELL_CONSTS:
        return ELIZAOS_PLUGIN_SHELL_CONSTS[word]
    if word in ELIZAOS_PLUGIN_SHELL_FUNCS:
        return ELIZAOS_PLUGIN_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELIZAOS_PLUGIN_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELIZAOS_PLUGIN_SHELL_TOKEN.sub(_elizaos_plugin_shell_replace, text)
