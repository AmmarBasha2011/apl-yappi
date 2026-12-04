# مكتبة yappi للغة APL

مكتبة yappi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yappi`.

## التثبيت

```
عمار مكتبة تحميل yappi
```

أو من داخل مشروعك:

```apl
استورد yappi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yappi`، فلازم تكون متسطبة:

```
pip install yappi
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 59، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يابي_Y_إحصاءات` | `yappi.YStats` | دالة |
| `يابي_Y_إحصاءات_ألحق` | `yappi.YStats.append` | دالة |
| `يابي_Y_إحصاءات_اسحب` | `yappi.YStats.pop` | دالة |
| `يابي_Y_إحصاءات_امسح` | `yappi.YStats.clear` | دالة |
| `يابي_Y_إحصاءات_جلب` | `yappi.YStats.get` | دالة |
| `يابي_Y_إحصاءات_رتّب` | `yappi.YStats.sort` | دالة |
| `يابي_Y_إحصاءات_عدد` | `yappi.YStats.count` | دالة |
| `يابي_Y_إحصاءات_يمبتي` | `yappi.YStats.empty` | دالة |
| `يابي_Y_إحصاءات_ينديكسابل` | `yappi.YStatsIndexable` | دالة |
| `يابي_Y_إحصاءات_ينديكسابل_ألحق` | `yappi.YStatsIndexable.append` | دالة |
| `يابي_Y_إحصاءات_ينديكسابل_اسحب` | `yappi.YStatsIndexable.pop` | دالة |
| `يابي_Y_إحصاءات_ينديكسابل_امسح` | `yappi.YStatsIndexable.clear` | دالة |
| `يابي_Y_تشيلد_فونك_إحصاءات` | `yappi.YChildFuncStats` | دالة |
| `يابي_Y_تشيلد_فونك_إحصاءات_برينت_كل` | `yappi.YChildFuncStats.print_all` | دالة |
| `يابي_Y_تشيلد_فونك_إحصاءات_رتّب` | `yappi.YChildFuncStats.sort` | دالة |
| `يابي_Y_تشيلد_فونك_إحصاءات_ستريب_ديرس` | `yappi.YChildFuncStats.strip_dirs` | دالة |
| `يابي_Y_تشيلد_فونك_حالة` | `yappi.YChildFuncStat` | دالة |
| `يابي_Y_ثريد_إحصاءات` | `yappi.YThreadStats` | دالة |
| `يابي_Y_ثريد_حالة` | `yappi.YThreadStat` | دالة |
| `يابي_Y_جرينليت_إحصاءات` | `yappi.YGreenletStats` | دالة |
| `يابي_Y_جرينليت_حالة` | `yappi.YGreenletStat` | دالة |
| `يابي_Y_حالة` | `yappi.YStat` | دالة |
| `يابي_Y_فونك_إحصاءات` | `yappi.YFuncStats` | دالة |
| `يابي_Y_فونك_إحصاءات_أضف` | `yappi.YFuncStats.add` | دالة |
| `يابي_Y_فونك_إحصاءات_برينت_كل` | `yappi.YFuncStats.print_all` | دالة |
| `يابي_Y_فونك_إحصاءات_جلب` | `yappi.YFuncStats.get` | دالة |
| `يابي_Y_فونك_إحصاءات_ديبوج_برينت` | `yappi.YFuncStats.debug_print` | دالة |
| `يابي_Y_فونك_إحصاءات_رتّب` | `yappi.YFuncStats.sort` | دالة |
| `يابي_Y_فونك_إحصاءات_ساف` | `yappi.YFuncStats.save` | دالة |
| `يابي_Y_فونك_إحصاءات_ستريب_ديرس` | `yappi.YFuncStats.strip_dirs` | دالة |
| `يابي_Y_فونك_حالة` | `yappi.YFuncStat` | دالة |
| `يابي_Y_فونك_حالة_ستريب_ديرس` | `yappi.YFuncStat.strip_dirs` | دالة |
| `يابي_Y_فونك_حالة_هل_ريكورسيف` | `yappi.YFuncStat.is_recursive` | دالة |
| `يابي_إيقاف` | `yappi.stop` | دالة |
| `يابي_امسح_إحصاءات` | `yappi.clear_stats` | دالة |
| `يابي_بدء` | `yappi.start` | دالة |
| `يابي_بروفيل` | `yappi.profile` | دالة |
| `يابي_جلب_ثريد_إحصاءات` | `yappi.get_thread_stats` | دالة |
| `يابي_جلب_جرينليت_إحصاءات` | `yappi.get_greenlet_stats` | دالة |
| `يابي_جلب_فونك_إحصاءات` | `yappi.get_func_stats` | دالة |
| `يابي_جلب_كلوك_معلومات` | `yappi.get_clock_info` | دالة |
| `يابي_جلب_كلوك_نوع` | `yappi.get_clock_type` | دالة |
| `يابي_جلب_كلوك_وقت` | `yappi.get_clock_time` | دالة |
| `يابي_جلب_ميم_وساج` | `yappi.get_mem_usage` | دالة |
| `يابي_حالة_نص` | `yappi.StatString` | دالة |
| `يابي_حالة_نص_رتريم` | `yappi.StatString.rtrim` | دالة |
| `يابي_حالة_نص_لتريم` | `yappi.StatString.ltrim` | دالة |
| `يابي_شغّل` | `yappi.run` | دالة |
| `يابي_ضبط_تاج_رد_نداء` | `yappi.set_tag_callback` | دالة |
| `يابي_ضبط_كلوك_نوع` | `yappi.set_clock_type` | دالة |
| `يابي_ضبط_كونتيكست_اسم_رد_نداء` | `yappi.set_context_name_callback` | دالة |
| `يابي_ضبط_كونتيكست_باكيند` | `yappi.set_context_backend` | دالة |
| `يابي_ضبط_كونتيكست_يد_رد_نداء` | `yappi.set_context_id_callback` | دالة |
| `يابي_فونك_مطابقات` | `yappi.func_matches` | دالة |
| `يابي_كونفيرت_2_بستاتس` | `yappi.convert2pstats` | دالة |
| `يابي_مودول_مطابقات` | `yappi.module_matches` | دالة |
| `يابي_مين` | `yappi.main` | دالة |
| `يابي_هل_رونينج` | `yappi.is_running` | دالة |
| `يابي_يابي_خطأ` | `yappi.YappiError` | دالة |
| `يابي_افتراضي_SORT_ORDER` | `yappi.DEFAULT_SORT_ORDER` | ثابت |
| `يابي_افتراضي_SORT_TYPE` | `yappi.DEFAULT_SORT_TYPE` | ثابت |
| `يابي_جرينليت` | `yappi.GREENLET` | ثابت |
| `يابي_كولومن_GAP` | `yappi.COLUMN_GAP` | ثابت |
| `يابي_لينيسيب` | `yappi.LINESEP` | ثابت |
| `يابي_ناتيف_ثريد` | `yappi.NATIVE_THREAD` | ثابت |
| `يابي_يبيكل_بروتوكول` | `yappi.YPICKLE_PROTOCOL` | ثابت |
