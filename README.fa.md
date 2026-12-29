<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio PDF">
  </picture>
  <h1>Papilio PDF</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-pdf/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-pdf?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-pdf/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-pdf/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-pdf/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

استخراج محتوا و پیوست، ویرایش صفحه، پیش‌نمایش، بهینه‌سازی و امضای PDF.

برای خواندن و ترکیب PDF نصب پایه کافی است. ویرایش، رندر، امضا و OCR افزونه‌های مستقلی دارند.

## نصب

<div dir="ltr">

```sh
python -m pip install "papilio-pdf[pdf-edit]"
```

</div>

## نمونهٔ استفاده

در یک پوشهٔ موقت PDF بسازید و متن صفحهٔ اول را بررسی کنید. به نمایشگر PDF نیازی نیست.

<div dir="ltr">

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_pdf import create, text

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.pdf"
    create(path, ["Hello"])
    assert "Hello" in next(text(path))
```

</div>

## امکانات اختیاری

`pdf-edit`, `sign`, `render`, `ocr`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-pdf[sign]"
```

</div>

## راهنماهای کاربردی

- [PDF pages and editing](https://github.com/PapilioAPI/papilio-pdf/blob/main/docs/pages.md)
- [PDF quality](https://github.com/PapilioAPI/papilio-pdf/blob/main/docs/quality.md)

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-pdf/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-pdf/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-pdf/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-pdf/blob/main/SECURITY.md)

</div>
