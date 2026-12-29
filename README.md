Last updated: 2026-12-07

# مكتبة runstats للغة APL

مكتبة runstats للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `runstats`.

## التثبيت

```
عمار مكتبة تحميل runstats
```

أو من داخل مشروعك:

```apl
استورد runstats
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `runstats`، فلازم تكون متسطبة:

```
pip install runstats
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 37، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رونستاتس_كور_أسّي_إحصاءات` | `runstats.core.ExponentialStatistics` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_امسح` | `runstats.core.ExponentialStatistics.clear` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_انسخ` | `runstats.core.ExponentialStatistics.copy` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_بوش` | `runstats.core.ExponentialStatistics.push` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_جلب_حالة` | `runstats.core.ExponentialStatistics.get_state` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_ستديف` | `runstats.core.ExponentialStatistics.stddev` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_ضبط_حالة` | `runstats.core.ExponentialStatistics.set_state` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_فاريانك` | `runstats.core.ExponentialStatistics.variance` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_فرومستات` | `runstats.core.ExponentialStatistics.fromstate` | دالة |
| `رونستاتس_كور_أسّي_إحصاءات_متوسط` | `runstats.core.ExponentialStatistics.mean` | دالة |
| `رونستاتس_كور_إحصاءات` | `runstats.core.Statistics` | دالة |
| `رونستاتس_كور_إحصاءات_امسح` | `runstats.core.Statistics.clear` | دالة |
| `رونستاتس_كور_إحصاءات_انسخ` | `runstats.core.Statistics.copy` | دالة |
| `رونستاتس_كور_إحصاءات_بوش` | `runstats.core.Statistics.push` | دالة |
| `رونستاتس_كور_إحصاءات_جلب_حالة` | `runstats.core.Statistics.get_state` | دالة |
| `رونستاتس_كور_إحصاءات_ستديف` | `runstats.core.Statistics.stddev` | دالة |
| `رونستاتس_كور_إحصاءات_سكيونيس` | `runstats.core.Statistics.skewness` | دالة |
| `رونستاتس_كور_إحصاءات_ضبط_حالة` | `runstats.core.Statistics.set_state` | دالة |
| `رونستاتس_كور_إحصاءات_فاريانك` | `runstats.core.Statistics.variance` | دالة |
| `رونستاتس_كور_إحصاءات_فرومستات` | `runstats.core.Statistics.fromstate` | دالة |
| `رونستاتس_كور_إحصاءات_كورتوسيس` | `runstats.core.Statistics.kurtosis` | دالة |
| `رونستاتس_كور_إحصاءات_ماكسيموم` | `runstats.core.Statistics.maximum` | دالة |
| `رونستاتس_كور_إحصاءات_متوسط` | `runstats.core.Statistics.mean` | دالة |
| `رونستاتس_كور_إحصاءات_مينيموم` | `runstats.core.Statistics.minimum` | دالة |
| `رونستاتس_كور_ريجريسيون` | `runstats.core.Regression` | دالة |
| `رونستاتس_كور_ريجريسيون_امسح` | `runstats.core.Regression.clear` | دالة |
| `رونستاتس_كور_ريجريسيون_انسخ` | `runstats.core.Regression.copy` | دالة |
| `رونستاتس_كور_ريجريسيون_بوش` | `runstats.core.Regression.push` | دالة |
| `رونستاتس_كور_ريجريسيون_جلب_حالة` | `runstats.core.Regression.get_state` | دالة |
| `رونستاتس_كور_ريجريسيون_سلوب` | `runstats.core.Regression.slope` | دالة |
| `رونستاتس_كور_ريجريسيون_ضبط_حالة` | `runstats.core.Regression.set_state` | دالة |
| `رونستاتس_كور_ريجريسيون_فرومستات` | `runstats.core.Regression.fromstate` | دالة |
| `رونستاتس_كور_ريجريسيون_كوريلاتيون` | `runstats.core.Regression.correlation` | دالة |
| `رونستاتس_كور_ريجريسيون_ينتيرسيبت` | `runstats.core.Regression.intercept` | دالة |
| `رونستاتس_كور_ماك_أسّي_إحصاءات` | `runstats.core.make_exponential_statistics` | دالة |
| `رونستاتس_كور_ماك_إحصاءات` | `runstats.core.make_statistics` | دالة |
| `رونستاتس_كور_ماك_ريجريسيون` | `runstats.core.make_regression` | دالة |
| `رونستاتس_كور_NAN` | `runstats.core.NAN` | ثابت |
