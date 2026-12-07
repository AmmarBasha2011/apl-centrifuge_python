"""مولّد تلقائياً — مكتبة centrifuge_python لـ APL.

مكتبة centrifuge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية centrifuge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CENTRIFUGE_PYTHON_FUNCS = {
    "سينتريفوج_أنواع_بريسينك_إحصاءات_نتيجة": "centrifuge.types.PresenceStatsResult",
    "سينتريفوج_أنواع_بريسينك_نتيجة": "centrifuge.types.PresenceResult",
    "سينتريفوج_أنواع_بوبليش_نتيجة": "centrifuge.types.PublishResult",
    "سينتريفوج_أنواع_بوبليكاتيون": "centrifuge.types.Publication",
    "سينتريفوج_أنواع_تدفق_بوسيتيون": "centrifuge.types.StreamPosition",
    "سينتريفوج_أنواع_ربك_نتيجة": "centrifuge.types.RpcResult",
    "سينتريفوج_أنواع_كلينت_معلومات": "centrifuge.types.ClientInfo",
    "سينتريفوج_أنواع_هيستوري_نتيجة": "centrifuge.types.HistoryResult",
    "سينتريفوج_صفّي_صفّي": "centrifuge.filter.Filter",
    "سينتريفوج_صفّي_صفّي_أي": "centrifuge.filter.Filter.any",
    "سينتريفوج_صفّي_صفّي_جت": "centrifuge.filter.Filter.gt",
    "سينتريفوج_صفّي_صفّي_جت_2": "centrifuge.filter.Filter.gte",
    "سينتريفوج_صفّي_صفّي_ستارتس_ويث": "centrifuge.filter.Filter.starts_with",
    "سينتريفوج_صفّي_صفّي_كل": "centrifuge.filter.Filter.all",
    "سينتريفوج_صفّي_صفّي_لت": "centrifuge.filter.Filter.lt",
    "سينتريفوج_صفّي_صفّي_لت_2": "centrifuge.filter.Filter.lte",
    "سينتريفوج_صفّي_صفّي_نهاية_ويث": "centrifuge.filter.Filter.ends_with",
    "سينتريفوج_صفّي_صفّي_نوت_يكسيستس": "centrifuge.filter.Filter.not_exists",
    "سينتريفوج_صفّي_صفّي_نوت_ين": "centrifuge.filter.Filter.not_in",
    "سينتريفوج_صفّي_صفّي_نود": "centrifuge.filter.FilterNode",
    "سينتريفوج_صفّي_صفّي_نيجات": "centrifuge.filter.Filter.negate",
    "سينتريفوج_صفّي_صفّي_نيق": "centrifuge.filter.Filter.neq",
    "سينتريفوج_صفّي_صفّي_هل_ين": "centrifuge.filter.Filter.is_in",
    "سينتريفوج_صفّي_صفّي_يحتوي": "centrifuge.filter.Filter.contains",
    "سينتريفوج_صفّي_صفّي_يق": "centrifuge.filter.Filter.eq",
    "سينتريفوج_صفّي_صفّي_يكسيستس": "centrifuge.filter.Filter.exists",
    "سينتريفوج_فوسيل_ابلي_فرق": "centrifuge.fossil.apply_delta",
    "سينتريفوج_فوسيل_تشيكسوم": "centrifuge.fossil.checksum",
    "سينتريفوج_فوسيل_ريدير": "centrifuge.fossil.Reader",
    "سينتريفوج_فوسيل_ريدير_جلب_بيت": "centrifuge.fossil.Reader.get_byte",
    "سينتريفوج_فوسيل_ريدير_جلب_حرف": "centrifuge.fossil.Reader.get_char",
    "سينتريفوج_فوسيل_ريدير_جلب_صحيح": "centrifuge.fossil.Reader.get_int",
    "سينتريفوج_فوسيل_ريدير_هاف_بايتات": "centrifuge.fossil.Reader.have_bytes",
    "سينتريفوج_فوسيل_وريتير": "centrifuge.fossil.Writer",
    "سينتريفوج_فوسيل_وريتير_إلى_بيت_اري": "centrifuge.fossil.Writer.to_byte_array",
    "سينتريفوج_فوسيل_وريتير_بوت_اري": "centrifuge.fossil.Writer.put_array",
    "سينتريفوج_كلينت_سوبسكريبتيون": "centrifuge.client.Subscription",
    "سينتريفوج_كلينت_سوبسكريبتيون_بريسينك": "centrifuge.client.Subscription.presence",
    "سينتريفوج_كلينت_سوبسكريبتيون_بريسينك_إحصاءات": "centrifuge.client.Subscription.presence_stats",
    "سينتريفوج_كلينت_سوبسكريبتيون_بوبليش": "centrifuge.client.Subscription.publish",
    "سينتريفوج_كلينت_سوبسكريبتيون_حالة": "centrifuge.client.SubscriptionState",
    "سينتريفوج_كلينت_سوبسكريبتيون_ريدي": "centrifuge.client.Subscription.ready",
    "سينتريفوج_كلينت_سوبسكريبتيون_سوبسكريب": "centrifuge.client.Subscription.subscribe",
    "سينتريفوج_كلينت_سوبسكريبتيون_ضبط_تاجس_صفّي": "centrifuge.client.Subscription.set_tags_filter",
    "سينتريفوج_كلينت_سوبسكريبتيون_هيستوري": "centrifuge.client.Subscription.history",
    "سينتريفوج_كلينت_سوبسكريبتيون_ونسوبسكريب": "centrifuge.client.Subscription.unsubscribe",
    "سينتريفوج_كلينت_فرق_نوع": "centrifuge.client.DeltaType",
    "سينتريفوج_كلينت_كلينت": "centrifuge.client.Client",
    "سينتريفوج_كلينت_كلينت_احذف_سوبسكريبتيون": "centrifuge.client.Client.remove_subscription",
    "سينتريفوج_كلينت_كلينت_بريسينك": "centrifuge.client.Client.presence",
    "سينتريفوج_كلينت_كلينت_بريسينك_إحصاءات": "centrifuge.client.Client.presence_stats",
    "سينتريفوج_كلينت_كلينت_بوبليش": "centrifuge.client.Client.publish",
    "سينتريفوج_كلينت_كلينت_جديد_سوبسكريبتيون": "centrifuge.client.Client.new_subscription",
    "سينتريفوج_كلينت_كلينت_جلب_سوبسكريبتيون": "centrifuge.client.Client.get_subscription",
    "سينتريفوج_كلينت_كلينت_حالة": "centrifuge.client.ClientState",
    "سينتريفوج_كلينت_كلينت_ديسكونيكت": "centrifuge.client.Client.disconnect",
    "سينتريفوج_كلينت_كلينت_ربك": "centrifuge.client.Client.rpc",
    "سينتريفوج_كلينت_كلينت_ريدي": "centrifuge.client.Client.ready",
    "سينتريفوج_كلينت_كلينت_سوبسكريبتيونس": "centrifuge.client.Client.subscriptions",
    "سينتريفوج_كلينت_كلينت_ضبط_توكين": "centrifuge.client.Client.set_token",
    "سينتريفوج_كلينت_كلينت_كونيكت": "centrifuge.client.Client.connect",
    "سينتريفوج_كلينت_كلينت_هيستوري": "centrifuge.client.Client.history",
    "سينتريفوج_كونتيكستس_اربط_كونتيكست": "centrifuge.contexts.JoinContext",
    "سينتريفوج_كونتيكستس_بوبليكاتيون_كونتيكست": "centrifuge.contexts.PublicationContext",
    "سينتريفوج_كونتيكستس_خطأ_كونتيكست": "centrifuge.contexts.ErrorContext",
    "سينتريفوج_كونتيكستس_ديسكونيكتيد_كونتيكست": "centrifuge.contexts.DisconnectedContext",
    "سينتريفوج_كونتيكستس_سوبسكريبتيون_خطأ_كونتيكست": "centrifuge.contexts.SubscriptionErrorContext",
    "سينتريفوج_كونتيكستس_سوبسكريبيد_كونتيكست": "centrifuge.contexts.SubscribedContext",
    "سينتريفوج_كونتيكستس_سوبسكريبينج_كونتيكست": "centrifuge.contexts.SubscribingContext",
    "سينتريفوج_كونتيكستس_سيرفير_اربط_كونتيكست": "centrifuge.contexts.ServerJoinContext",
    "سينتريفوج_كونتيكستس_سيرفير_بوبليكاتيون_كونتيكست": "centrifuge.contexts.ServerPublicationContext",
    "سينتريفوج_كونتيكستس_سيرفير_سوبسكريبيد_كونتيكست": "centrifuge.contexts.ServerSubscribedContext",
    "سينتريفوج_كونتيكستس_سيرفير_سوبسكريبينج_كونتيكست": "centrifuge.contexts.ServerSubscribingContext",
    "سينتريفوج_كونتيكستس_سيرفير_ليف_كونتيكست": "centrifuge.contexts.ServerLeaveContext",
    "سينتريفوج_كونتيكستس_سيرفير_ونسوبسكريبيد_كونتيكست": "centrifuge.contexts.ServerUnsubscribedContext",
    "سينتريفوج_كونتيكستس_كونيكتيد_كونتيكست": "centrifuge.contexts.ConnectedContext",
    "سينتريفوج_كونتيكستس_كونيكتينج_كونتيكست": "centrifuge.contexts.ConnectingContext",
    "سينتريفوج_كونتيكستس_ليف_كونتيكست": "centrifuge.contexts.LeaveContext",
    "سينتريفوج_كونتيكستس_ونسوبسكريبيد_كونتيكست": "centrifuge.contexts.UnsubscribedContext",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير": "centrifuge.handlers.SubscriptionEventHandler",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_اربط": "centrifuge.handlers.SubscriptionEventHandler.on_join",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_بوبليكاتيون": "centrifuge.handlers.SubscriptionEventHandler.on_publication",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_خطأ": "centrifuge.handlers.SubscriptionEventHandler.on_error",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_سوبسكريبيد": "centrifuge.handlers.SubscriptionEventHandler.on_subscribed",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_سوبسكريبينج": "centrifuge.handlers.SubscriptionEventHandler.on_subscribing",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_ليف": "centrifuge.handlers.SubscriptionEventHandler.on_leave",
    "سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_ونسوبسكريبيد": "centrifuge.handlers.SubscriptionEventHandler.on_unsubscribed",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير": "centrifuge.handlers.ClientEventHandler",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_اربط": "centrifuge.handlers.ClientEventHandler.on_join",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_بوبليكاتيون": "centrifuge.handlers.ClientEventHandler.on_publication",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_خطأ": "centrifuge.handlers.ClientEventHandler.on_error",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ديسكونيكتيد": "centrifuge.handlers.ClientEventHandler.on_disconnected",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_سوبسكريبيد": "centrifuge.handlers.ClientEventHandler.on_subscribed",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_سوبسكريبينج": "centrifuge.handlers.ClientEventHandler.on_subscribing",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_كونيكتيد": "centrifuge.handlers.ClientEventHandler.on_connected",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_كونيكتينج": "centrifuge.handlers.ClientEventHandler.on_connecting",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ليف": "centrifuge.handlers.ClientEventHandler.on_leave",
    "سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ونسوبسكريبيد": "centrifuge.handlers.ClientEventHandler.on_unsubscribed",
    "سينتريفوج_يكسيبتيونس_دوبليكات_سوبسكريبتيون_خطأ": "centrifuge.exceptions.DuplicateSubscriptionError",
    "سينتريفوج_يكسيبتيونس_ريبلي_خطأ": "centrifuge.exceptions.ReplyError",
    "سينتريفوج_يكسيبتيونس_سوبسكريبتيون_ونسوبسكريبيد_خطأ": "centrifuge.exceptions.SubscriptionUnsubscribedError",
    "سينتريفوج_يكسيبتيونس_سينتريفوج_خطأ": "centrifuge.exceptions.CentrifugeError",
    "سينتريفوج_يكسيبتيونس_كلينت_ديسكونيكتيد_خطأ": "centrifuge.exceptions.ClientDisconnectedError",
    "سينتريفوج_يكسيبتيونس_وبيراتيون_مهلة_خطأ": "centrifuge.exceptions.OperationTimeoutError",
    "سينتريفوج_يكسيبتيونس_وناوثوريزيد_خطأ": "centrifuge.exceptions.UnauthorizedError",
}

CENTRIFUGE_PYTHON_CONSTS = {
    "سينتريفوج_كلينت_TYPE_تشيكينج": "centrifuge.client.TYPE_CHECKING",
    "سينتريفوج_كوديكس_TYPE_تشيكينج": "centrifuge.codecs.TYPE_CHECKING",
    "سينتريفوج_وتيلس_MAX_STEP": "centrifuge.utils.MAX_STEP",
}

IMPORT_MODULES = ['centrifuge', 'centrifuge.client', 'centrifuge.codecs', 'centrifuge.contexts', 'centrifuge.exceptions', 'centrifuge.filter', 'centrifuge.fossil', 'centrifuge.handlers', 'centrifuge.types', 'centrifuge.utils']
IMPORT_CHECK = r"(?<![\w.])(?:centrifuge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CENTRIFUGE_PYTHON_HELP = [
    "# centrifuge_python - مكتبة centrifuge للغة APL",
]

_CENTRIFUGE_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _centrifuge_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CENTRIFUGE_PYTHON_CONSTS:
        return CENTRIFUGE_PYTHON_CONSTS[word]
    if word in CENTRIFUGE_PYTHON_FUNCS:
        return CENTRIFUGE_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CENTRIFUGE_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CENTRIFUGE_PYTHON_TOKEN.sub(_centrifuge_python_replace, text)
