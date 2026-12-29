<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio PDF">
  </picture>
  <h1>Papilio PDF</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

استخراج محتوا و پیوست، ویرایش صفحه، پیش‌نمایش، بهینه‌سازی و امضای PDF.

برای خواندن و ترکیب PDF نصب پایه کافی است. ویرایش، رندر، امضا و OCR افزونه‌های مستقلی دارند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" "papilio-image @ git+https://github.com/PapilioAPI/papilio-image.git@main" ".[pdf-edit]"
```

برای نمونهٔ زیر • `pdf-edit`

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from papilio_pdf import create, text

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.pdf"
    create(path, ["Hello"])
    assert "Hello" in next(text(path))
```

## امکانات اختیاری

`pdf-edit`, `sign`, `render`, `ocr`, `all`

نمونهٔ نصب

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[sign]"
```

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-pdf/issues)
