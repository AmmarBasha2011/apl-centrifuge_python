# مكتبة centrifuge_python للغة APL

مكتبة centrifuge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `centrifuge`.

## التثبيت

```
عمار مكتبة تحميل centrifuge_python
```

أو من داخل مشروعك:

```apl
استورد centrifuge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `centrifuge`، فلازم تكون متسطبة:

```
pip install centrifuge-python
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 105، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينتريفوج_أنواع_بريسينك_إحصاءات_نتيجة` | `centrifuge.types.PresenceStatsResult` | دالة |
| `سينتريفوج_أنواع_بريسينك_نتيجة` | `centrifuge.types.PresenceResult` | دالة |
| `سينتريفوج_أنواع_بوبليش_نتيجة` | `centrifuge.types.PublishResult` | دالة |
| `سينتريفوج_أنواع_بوبليكاتيون` | `centrifuge.types.Publication` | دالة |
| `سينتريفوج_أنواع_تدفق_بوسيتيون` | `centrifuge.types.StreamPosition` | دالة |
| `سينتريفوج_أنواع_ربك_نتيجة` | `centrifuge.types.RpcResult` | دالة |
| `سينتريفوج_أنواع_كلينت_معلومات` | `centrifuge.types.ClientInfo` | دالة |
| `سينتريفوج_أنواع_هيستوري_نتيجة` | `centrifuge.types.HistoryResult` | دالة |
| `سينتريفوج_صفّي_صفّي` | `centrifuge.filter.Filter` | دالة |
| `سينتريفوج_صفّي_صفّي_أي` | `centrifuge.filter.Filter.any` | دالة |
| `سينتريفوج_صفّي_صفّي_جت` | `centrifuge.filter.Filter.gt` | دالة |
| `سينتريفوج_صفّي_صفّي_جت_2` | `centrifuge.filter.Filter.gte` | دالة |
| `سينتريفوج_صفّي_صفّي_ستارتس_ويث` | `centrifuge.filter.Filter.starts_with` | دالة |
| `سينتريفوج_صفّي_صفّي_كل` | `centrifuge.filter.Filter.all` | دالة |
| `سينتريفوج_صفّي_صفّي_لت` | `centrifuge.filter.Filter.lt` | دالة |
| `سينتريفوج_صفّي_صفّي_لت_2` | `centrifuge.filter.Filter.lte` | دالة |
| `سينتريفوج_صفّي_صفّي_نهاية_ويث` | `centrifuge.filter.Filter.ends_with` | دالة |
| `سينتريفوج_صفّي_صفّي_نوت_يكسيستس` | `centrifuge.filter.Filter.not_exists` | دالة |
| `سينتريفوج_صفّي_صفّي_نوت_ين` | `centrifuge.filter.Filter.not_in` | دالة |
| `سينتريفوج_صفّي_صفّي_نود` | `centrifuge.filter.FilterNode` | دالة |
| `سينتريفوج_صفّي_صفّي_نيجات` | `centrifuge.filter.Filter.negate` | دالة |
| `سينتريفوج_صفّي_صفّي_نيق` | `centrifuge.filter.Filter.neq` | دالة |
| `سينتريفوج_صفّي_صفّي_هل_ين` | `centrifuge.filter.Filter.is_in` | دالة |
| `سينتريفوج_صفّي_صفّي_يحتوي` | `centrifuge.filter.Filter.contains` | دالة |
| `سينتريفوج_صفّي_صفّي_يق` | `centrifuge.filter.Filter.eq` | دالة |
| `سينتريفوج_صفّي_صفّي_يكسيستس` | `centrifuge.filter.Filter.exists` | دالة |
| `سينتريفوج_فوسيل_ابلي_فرق` | `centrifuge.fossil.apply_delta` | دالة |
| `سينتريفوج_فوسيل_تشيكسوم` | `centrifuge.fossil.checksum` | دالة |
| `سينتريفوج_فوسيل_ريدير` | `centrifuge.fossil.Reader` | دالة |
| `سينتريفوج_فوسيل_ريدير_جلب_بيت` | `centrifuge.fossil.Reader.get_byte` | دالة |
| `سينتريفوج_فوسيل_ريدير_جلب_حرف` | `centrifuge.fossil.Reader.get_char` | دالة |
| `سينتريفوج_فوسيل_ريدير_جلب_صحيح` | `centrifuge.fossil.Reader.get_int` | دالة |
| `سينتريفوج_فوسيل_ريدير_هاف_بايتات` | `centrifuge.fossil.Reader.have_bytes` | دالة |
| `سينتريفوج_فوسيل_وريتير` | `centrifuge.fossil.Writer` | دالة |
| `سينتريفوج_فوسيل_وريتير_إلى_بيت_اري` | `centrifuge.fossil.Writer.to_byte_array` | دالة |
| `سينتريفوج_فوسيل_وريتير_بوت_اري` | `centrifuge.fossil.Writer.put_array` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون` | `centrifuge.client.Subscription` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_بريسينك` | `centrifuge.client.Subscription.presence` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_بريسينك_إحصاءات` | `centrifuge.client.Subscription.presence_stats` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_بوبليش` | `centrifuge.client.Subscription.publish` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_حالة` | `centrifuge.client.SubscriptionState` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_ريدي` | `centrifuge.client.Subscription.ready` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_سوبسكريب` | `centrifuge.client.Subscription.subscribe` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_ضبط_تاجس_صفّي` | `centrifuge.client.Subscription.set_tags_filter` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_هيستوري` | `centrifuge.client.Subscription.history` | دالة |
| `سينتريفوج_كلينت_سوبسكريبتيون_ونسوبسكريب` | `centrifuge.client.Subscription.unsubscribe` | دالة |
| `سينتريفوج_كلينت_فرق_نوع` | `centrifuge.client.DeltaType` | دالة |
| `سينتريفوج_كلينت_كلينت` | `centrifuge.client.Client` | دالة |
| `سينتريفوج_كلينت_كلينت_احذف_سوبسكريبتيون` | `centrifuge.client.Client.remove_subscription` | دالة |
| `سينتريفوج_كلينت_كلينت_بريسينك` | `centrifuge.client.Client.presence` | دالة |
| `سينتريفوج_كلينت_كلينت_بريسينك_إحصاءات` | `centrifuge.client.Client.presence_stats` | دالة |
| `سينتريفوج_كلينت_كلينت_بوبليش` | `centrifuge.client.Client.publish` | دالة |
| `سينتريفوج_كلينت_كلينت_جديد_سوبسكريبتيون` | `centrifuge.client.Client.new_subscription` | دالة |
| `سينتريفوج_كلينت_كلينت_جلب_سوبسكريبتيون` | `centrifuge.client.Client.get_subscription` | دالة |
| `سينتريفوج_كلينت_كلينت_حالة` | `centrifuge.client.ClientState` | دالة |
| `سينتريفوج_كلينت_كلينت_ديسكونيكت` | `centrifuge.client.Client.disconnect` | دالة |
| `سينتريفوج_كلينت_كلينت_ربك` | `centrifuge.client.Client.rpc` | دالة |
| `سينتريفوج_كلينت_كلينت_ريدي` | `centrifuge.client.Client.ready` | دالة |
| `سينتريفوج_كلينت_كلينت_سوبسكريبتيونس` | `centrifuge.client.Client.subscriptions` | دالة |
| `سينتريفوج_كلينت_كلينت_ضبط_توكين` | `centrifuge.client.Client.set_token` | دالة |
| `سينتريفوج_كلينت_كلينت_كونيكت` | `centrifuge.client.Client.connect` | دالة |
| `سينتريفوج_كلينت_كلينت_هيستوري` | `centrifuge.client.Client.history` | دالة |
| `سينتريفوج_كونتيكستس_اربط_كونتيكست` | `centrifuge.contexts.JoinContext` | دالة |
| `سينتريفوج_كونتيكستس_بوبليكاتيون_كونتيكست` | `centrifuge.contexts.PublicationContext` | دالة |
| `سينتريفوج_كونتيكستس_خطأ_كونتيكست` | `centrifuge.contexts.ErrorContext` | دالة |
| `سينتريفوج_كونتيكستس_ديسكونيكتيد_كونتيكست` | `centrifuge.contexts.DisconnectedContext` | دالة |
| `سينتريفوج_كونتيكستس_سوبسكريبتيون_خطأ_كونتيكست` | `centrifuge.contexts.SubscriptionErrorContext` | دالة |
| `سينتريفوج_كونتيكستس_سوبسكريبيد_كونتيكست` | `centrifuge.contexts.SubscribedContext` | دالة |
| `سينتريفوج_كونتيكستس_سوبسكريبينج_كونتيكست` | `centrifuge.contexts.SubscribingContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_اربط_كونتيكست` | `centrifuge.contexts.ServerJoinContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_بوبليكاتيون_كونتيكست` | `centrifuge.contexts.ServerPublicationContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_سوبسكريبيد_كونتيكست` | `centrifuge.contexts.ServerSubscribedContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_سوبسكريبينج_كونتيكست` | `centrifuge.contexts.ServerSubscribingContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_ليف_كونتيكست` | `centrifuge.contexts.ServerLeaveContext` | دالة |
| `سينتريفوج_كونتيكستس_سيرفير_ونسوبسكريبيد_كونتيكست` | `centrifuge.contexts.ServerUnsubscribedContext` | دالة |
| `سينتريفوج_كونتيكستس_كونيكتيد_كونتيكست` | `centrifuge.contexts.ConnectedContext` | دالة |
| `سينتريفوج_كونتيكستس_كونيكتينج_كونتيكست` | `centrifuge.contexts.ConnectingContext` | دالة |
| `سينتريفوج_كونتيكستس_ليف_كونتيكست` | `centrifuge.contexts.LeaveContext` | دالة |
| `سينتريفوج_كونتيكستس_ونسوبسكريبيد_كونتيكست` | `centrifuge.contexts.UnsubscribedContext` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير` | `centrifuge.handlers.SubscriptionEventHandler` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_اربط` | `centrifuge.handlers.SubscriptionEventHandler.on_join` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_بوبليكاتيون` | `centrifuge.handlers.SubscriptionEventHandler.on_publication` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_خطأ` | `centrifuge.handlers.SubscriptionEventHandler.on_error` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_سوبسكريبيد` | `centrifuge.handlers.SubscriptionEventHandler.on_subscribed` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_سوبسكريبينج` | `centrifuge.handlers.SubscriptionEventHandler.on_subscribing` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_ليف` | `centrifuge.handlers.SubscriptionEventHandler.on_leave` | دالة |
| `سينتريفوج_هاندليرس_سوبسكريبتيون_يفينت_هاندلير_عند_ونسوبسكريبيد` | `centrifuge.handlers.SubscriptionEventHandler.on_unsubscribed` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير` | `centrifuge.handlers.ClientEventHandler` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_اربط` | `centrifuge.handlers.ClientEventHandler.on_join` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_بوبليكاتيون` | `centrifuge.handlers.ClientEventHandler.on_publication` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_خطأ` | `centrifuge.handlers.ClientEventHandler.on_error` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ديسكونيكتيد` | `centrifuge.handlers.ClientEventHandler.on_disconnected` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_سوبسكريبيد` | `centrifuge.handlers.ClientEventHandler.on_subscribed` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_سوبسكريبينج` | `centrifuge.handlers.ClientEventHandler.on_subscribing` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_كونيكتيد` | `centrifuge.handlers.ClientEventHandler.on_connected` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_كونيكتينج` | `centrifuge.handlers.ClientEventHandler.on_connecting` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ليف` | `centrifuge.handlers.ClientEventHandler.on_leave` | دالة |
| `سينتريفوج_هاندليرس_كلينت_يفينت_هاندلير_عند_ونسوبسكريبيد` | `centrifuge.handlers.ClientEventHandler.on_unsubscribed` | دالة |
| `سينتريفوج_يكسيبتيونس_دوبليكات_سوبسكريبتيون_خطأ` | `centrifuge.exceptions.DuplicateSubscriptionError` | دالة |
| `سينتريفوج_يكسيبتيونس_ريبلي_خطأ` | `centrifuge.exceptions.ReplyError` | دالة |
| `سينتريفوج_يكسيبتيونس_سوبسكريبتيون_ونسوبسكريبيد_خطأ` | `centrifuge.exceptions.SubscriptionUnsubscribedError` | دالة |
| `سينتريفوج_يكسيبتيونس_سينتريفوج_خطأ` | `centrifuge.exceptions.CentrifugeError` | دالة |
| `سينتريفوج_يكسيبتيونس_كلينت_ديسكونيكتيد_خطأ` | `centrifuge.exceptions.ClientDisconnectedError` | دالة |
| `سينتريفوج_يكسيبتيونس_وبيراتيون_مهلة_خطأ` | `centrifuge.exceptions.OperationTimeoutError` | دالة |
| `سينتريفوج_يكسيبتيونس_وناوثوريزيد_خطأ` | `centrifuge.exceptions.UnauthorizedError` | دالة |
| `سينتريفوج_كلينت_TYPE_تشيكينج` | `centrifuge.client.TYPE_CHECKING` | ثابت |
| `سينتريفوج_كوديكس_TYPE_تشيكينج` | `centrifuge.codecs.TYPE_CHECKING` | ثابت |
| `سينتريفوج_وتيلس_MAX_STEP` | `centrifuge.utils.MAX_STEP` | ثابت |
