# Tehran Liquidity Lab | تحلیل ظرفیت سفارش در بورس تهران

[فارسی](#فارسی) · [English](#english)

## فارسی

این نوت‌بوک به یک سؤال پیش از معامله پاسخ می‌دهد. آیا سفارش یک‌هزار میلیارد ریالی، معادل ۱۰۰ میلیارد تومان، با سقف مشارکت ۵٪ از ارزش معاملات روزانه در پنج جلسهٔ معاملاتی جا می‌شود؟

[مشاهدهٔ نوت‌بوک اجراشده](tehran_liquidity_lab.ipynb)

![ظرفیت برآوردی پنج نماد در افق پنج جلسه و مقایسه با مبلغ سفارش](assets/capacity.svg)

### نتیجهٔ نمونه

| نماد | ظرفیت پنج‌جلسه‌ای در حالت کم‌حجم، میلیارد ریال | تعداد جلسهٔ برآوردی |
| --- | ---: | ---: |
| وبملت | ۱٬۹۳۶ | ۳ |
| شپنا | ۱٬۶۴۰ | ۴ |
| فولاد | ۱٬۴۴۳ | ۴ |
| فملی | ۹۷۵ | ۶ |
| خودرو | ۸۶۴ | ۶ |

این مقایسه از ۲۰ جلسهٔ پایانی داده تا **۲۸ سپتامبر ۲۰۲۶** استفاده می‌کند.
در آزمون تاریخی، پنج نماد در ۱۱۴ تاریخ تصمیم بررسی شدند. برآورد مبتنی بر میانه در **۱۶ مورد از ۷۲** پیش‌بینی مثبت بیش‌برآورد داشت. این عدد برای صدک ۲۵ به **۶ مورد از ۴۰** رسید. در مقابل، تعداد مواردی که مدل سفارش را رد کرد ولی گردش معاملات بعدی برای آن کافی بود، از ۵۰ به ۷۲ رسید.

### روش

مدل ارزش معاملات روزانه را با میانه و صدک ۲۵ در پنجرهٔ ۲۰جلسه‌ای خلاصه می‌کند. در هر تاریخ تصمیم، فقط داده‌های تا پایان همان جلسه وارد برآورد می‌شوند و نتیجه با ارزش معاملات پنج جلسهٔ بعد مقایسه می‌شود. «ظرفیت» سهم فرضی از ارزش معاملات ثبت‌شده است. صف خرید و فروش، دامنهٔ نوسان، کارمزد، اثر سفارش بر قیمت و امکان دسترسی به حجم در سمت خرید یا فروش در دادهٔ روزانه لحاظ نشده‌اند. روز معاملاتی از تقویم مشاهده‌شدهٔ همین پنج نماد می‌آید و نبود رکورد یک نماد در آن روز به معنی ظرفیت برآوردی صفر است.

مبلغ سفارش، سقف مشارکت و مهلت را در سلول اول نوت‌بوک تغییر بده. جدول حساسیت نشان می‌دهد چه ترکیب‌هایی با هر نماد سازگارند.

### اجرا

```bash
python -m pip install -r requirements.txt
python -m notebook tehran_liquidity_lab.ipynb
```

دادهٔ تاریخی بورس تهران از TSETMC و از طریق [نمونهٔ ثابت Market Data Warehouse](https://github.com/amirmohamadazimi/market-data-warehouse/tree/1ebbb31a912a577a2318b63bf0197a0f86f5a158/data/sample/tse/2026-09-28) تهیه شده است. برای اجرای تحلیل پس از نصب وابستگی‌ها، داده داخل پروژه موجود است.

## English

This Jupyter project asks a pre-trade question. Can an illustrative IRR 1 trillion order fit within five observed Tehran Stock Exchange sessions at a 5% share of reported daily market turnover?

[Open the executed notebook](tehran_liquidity_lab.ipynb) · [View the capacity chart](assets/capacity.svg)

### Example result

| Symbol | Five-session lower-volume capacity, billion IRR | Estimated sessions |
| --- | ---: | ---: |
| VBMELLAT | 1,936 | 3 |
| SHEPNA | 1,640 | 4 |
| FOOLAD | 1,443 | 4 |
| FAMELI | 975 | 6 |
| KHODRO | 864 | 6 |

The snapshot uses the 20 observed sessions through **28 September 2026**. A walk-forward comparison across five stocks and 114 non-overlapping decision dates found that the median forecast overestimated capacity on **16 of 72** positive calls, compared with **6 of 40** for the 25th-percentile rule. The more conservative rule also increased missed capacity opportunities from 50 to 72.

### How it works

The model calculates trailing 20-session turnover percentiles at each close. It evaluates each forecast against reported turnover over the next five sessions and skips incomplete outcome windows. The notebook tests different order sizes and participation limits. Capacity is a share of aggregate traded value and uses the trading calendar observed across the five stocks. A missing symbol record on an otherwise observed session contributes zero modeled capacity. The model omits bid–ask spreads, queues, price limits, fees, market impact and direction-specific liquidity.

**Résumé bullet.** Built a reproducible TSE order-capacity dashboard in Jupyter and ran a walk-forward comparison across five equities and 114 decision dates, quantifying the trade-off between optimistic capacity forecasts and missed opportunities.

### Run locally

```bash
python -m pip install -r requirements.txt
python -m notebook tehran_liquidity_lab.ipynb
```

The bundled data traces to TSETMC via the pinned [Market Data Warehouse sample](https://github.com/amirmohamadazimi/market-data-warehouse/tree/1ebbb31a912a577a2318b63bf0197a0f86f5a158/data/sample/tse/2026-09-28). The notebook runs offline after dependencies are installed. Provenance and redistribution notice are in [data](data).
