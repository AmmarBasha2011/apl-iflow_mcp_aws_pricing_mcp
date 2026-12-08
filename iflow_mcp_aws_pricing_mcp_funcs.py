"""مولّد تلقائياً — مكتبة iflow_mcp_aws_pricing_mcp لـ APL.

مكتبة lambda للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lambda، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IFLOW_MCP_AWS_PRICING_MCP_FUNCS = {
    "لامبدا_لامبدا_هاندلير_إنشاء_خطأ_ريسبونس": "lambda.lambda_handler.create_error_response",
    "لامبدا_لامبدا_هاندلير_إنشاء_سوكسيس_ريسبونس": "lambda.lambda_handler.create_success_response",
    "لامبدا_لامبدا_هاندلير_بروسيس_مكب_ريكويست": "lambda.lambda_handler.process_mcp_request",
    "لامبدا_لامبدا_هاندلير_دونلود_اند_ذاكرة_مؤقتة_بريسينج_بيانات": "lambda.lambda_handler.download_and_cache_pricing_data",
    "لامبدا_لامبدا_هاندلير_سجل_خطأ": "lambda.lambda_handler.log_error",
    "لامبدا_لامبدا_هاندلير_لامبدا_هاندلير": "lambda.lambda_handler.lambda_handler",
    "لامبدا_لامبدا_هاندلير_هاندل_برومبتس_جلب": "lambda.lambda_handler.handle_prompts_get",
    "لامبدا_لامبدا_هاندلير_هاندل_برومبتس_قائمة": "lambda.lambda_handler.handle_prompts_list",
    "لامبدا_لامبدا_هاندلير_هاندل_بينج": "lambda.lambda_handler.handle_ping",
    "لامبدا_لامبدا_هاندلير_هاندل_تولس_استدعاء": "lambda.lambda_handler.handle_tools_call",
    "لامبدا_لامبدا_هاندلير_هاندل_تولس_قائمة": "lambda.lambda_handler.handle_tools_list",
    "لامبدا_لامبدا_هاندلير_هاندل_ريساورسيس_اقرأ": "lambda.lambda_handler.handle_resources_read",
    "لامبدا_لامبدا_هاندلير_هاندل_ريساورسيس_قائمة": "lambda.lambda_handler.handle_resources_list",
    "لامبدا_لامبدا_هاندلير_هاندل_ينيتياليز": "lambda.lambda_handler.handle_initialize",
    "لامبدا_لامبدا_هاندلير_يك_2_ينستانسيس_بريسينج": "lambda.lambda_handler.ec2_instances_pricing",
}

IFLOW_MCP_AWS_PRICING_MCP_CONSTS = {
    "لامبدا_لامبدا_هاندلير_CACHE_دوراتيون": "lambda.lambda_handler.CACHE_DURATION",
    "لامبدا_لامبدا_هاندلير_بروتوكول_فيرسيون": "lambda.lambda_handler.PROTOCOL_VERSION",
    "لامبدا_لامبدا_هاندلير_بريسينج_DATA_LAST_حدّث": "lambda.lambda_handler.PRICING_DATA_LAST_UPDATE",
}

IMPORT_MODULES = ['lambda', 'lambda.lambda_handler']
IMPORT_CHECK = r"(?<![\w.])(?:lambda)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IFLOW_MCP_AWS_PRICING_MCP_HELP = [
    "# iflow_mcp_aws_pricing_mcp - مكتبة lambda للغة APL",
]

_IFLOW_MCP_AWS_PRICING_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iflow_mcp_aws_pricing_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IFLOW_MCP_AWS_PRICING_MCP_CONSTS:
        return IFLOW_MCP_AWS_PRICING_MCP_CONSTS[word]
    if word in IFLOW_MCP_AWS_PRICING_MCP_FUNCS:
        return IFLOW_MCP_AWS_PRICING_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IFLOW_MCP_AWS_PRICING_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IFLOW_MCP_AWS_PRICING_MCP_TOKEN.sub(_iflow_mcp_aws_pricing_mcp_replace, text)
