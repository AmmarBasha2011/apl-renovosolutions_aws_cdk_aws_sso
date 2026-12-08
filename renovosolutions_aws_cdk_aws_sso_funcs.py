"""مولّد تلقائياً — مكتبة renovosolutions_aws_cdk_aws_sso لـ APL.

مكتبة renovosolutions_aws_sso للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية renovosolutions_aws_sso، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_FUNCS = {
    "رينوفوسولوتيونس_اوس_سو_I_اسيجنمينت": "renovosolutions_aws_sso.IAssignment",
    "رينوفوسولوتيونس_اوس_سو_I_بيرميسيون_ضبط": "renovosolutions_aws_sso.IPermissionSet",
    "رينوفوسولوتيونس_اوس_سو_I_بيرميسيون_ضبط_جرانت": "renovosolutions_aws_sso.IPermissionSet.grant",
    "رينوفوسولوتيونس_اوس_سو_اسيجنمينت": "renovosolutions_aws_sso.Assignment",
    "رينوفوسولوتيونس_اوس_سو_اسيجنمينت_اتريبوتيس": "renovosolutions_aws_sso.AssignmentAttributes",
    "رينوفوسولوتيونس_اوس_سو_اسيجنمينت_بروبس": "renovosolutions_aws_sso.AssignmentProps",
    "رينوفوسولوتيونس_اوس_سو_اسيجنمينت_خيارات": "renovosolutions_aws_sso.AssignmentOptions",
    "رينوفوسولوتيونس_اوس_سو_برينسيبال_أنواع": "renovosolutions_aws_sso.PrincipalTypes",
    "رينوفوسولوتيونس_اوس_سو_برينسيبال_بروبيرتي": "renovosolutions_aws_sso.PrincipalProperty",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_باونداري": "renovosolutions_aws_sso.PermissionBoundary",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_ضبط": "renovosolutions_aws_sso.PermissionSet",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_ضبط_اتريبوتيس": "renovosolutions_aws_sso.PermissionSetAttributes",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_ضبط_بروبس": "renovosolutions_aws_sso.PermissionSetProps",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_ضبط_جرانت": "renovosolutions_aws_sso.PermissionSet.grant",
    "رينوفوسولوتيونس_اوس_سو_بيرميسيون_ضبط_فروم_بيرميسيون_ضبط_ارن": "renovosolutions_aws_sso.PermissionSet.from_permission_set_arn",
    "رينوفوسولوتيونس_اوس_سو_تارجيت_أنواع": "renovosolutions_aws_sso.TargetTypes",
    "رينوفوسولوتيونس_اوس_سو_كوستومير_ماناجيد_بوليسي_ريفيرينك": "renovosolutions_aws_sso.CustomerManagedPolicyReference",
}

RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_CONSTS = {
}

IMPORT_MODULES = ['renovosolutions_aws_sso']
IMPORT_CHECK = r"(?<![\w.])(?:renovosolutions_aws_sso)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_HELP = [
    "# renovosolutions_aws_cdk_aws_sso - مكتبة renovosolutions_aws_sso للغة APL",
]

_RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _renovosolutions_aws_cdk_aws_sso_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_CONSTS:
        return RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_CONSTS[word]
    if word in RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_FUNCS:
        return RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RENOVOSOLUTIONS_AWS_CDK_AWS_SSO_TOKEN.sub(_renovosolutions_aws_cdk_aws_sso_replace, text)
