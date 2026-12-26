# RAD GOSTAR — Brand Asset System

برند راد گستر | RAD GOSTAR  
هویت منتخب: **Architectural Infrastructure / Concept B**

این پوشه مرکز رسمی نگهداری هویت بصری راد گستر است. ساختار سایت موجود در ریشه مخزن تغییر داده نشده و تمام فایل‌های برند در همین مسیر مستقل نگهداری می‌شوند.

## دریافت خروجی‌ها
پس از اجرای موفق گردش‌کار GitHub Actions، فایل‌های آماده در این مسیر قرار می‌گیرند:

- [فایل‌های تولیدشده](./generated/)
- [راهنمای جامع هویت بصری PDF](./generated/print/rad-gostar-brand-guidelines.pdf)
- [برگه نسخه‌های لوگو PDF](./generated/print/rad-gostar-logo-system-sheet.pdf)
- [پکیج کامل ZIP](./RAD_GOSTAR_Complete_Brand_Assets.zip)

## انتخاب نسخه متناسب با کاربرد

| کاربرد | فایل پیشنهادی |
|---|---|
| سربرگ، قرارداد، پروپوزال و مکاتبات | `logos/svg/rad-gostar-primary-horizontal.svg` |
| تابلوهای عمودی، جلد و پوستر | `logos/svg/rad-gostar-stacked.svg` |
| سردر و نوار بالای وب‌سایت | `logos/svg/rad-gostar-website-header.svg` |
| فوتر، نوارهای باریک و امضا | `logos/svg/rad-gostar-wordmark.svg` |
| آواتار، تصویر پروفایل و اپلیکیشن | `logos/svg/rad-gostar-social-avatar.svg` یا `rad-gostar-symbol.svg` |
| فاوآیکون و اندازه‌های بسیار کوچک | `digital/favicon.svg` و فایل‌های ICO/PNG |
| مهر و چاپ تک‌رنگ | `logos/svg/rad-gostar-seal.svg` |
| زمینه‌های تیره، خودرو و پنل‌های تیره | `logos/svg/rad-gostar-primary-horizontal-reversed.svg` |
| سربرگ و اسناد تک‌رنگ | فایل‌های `monochrome-*.svg` |
| واترمارک/شناسه صفحات اسناد | `logos/svg/rad-gostar-document-mark.svg` |

## قالب‌ها و کیفیت
- **SVG:** مرجع اصلی برداری؛ برای وب، چاپ، تابلو، برش و بزرگ‌نمایی بدون پیکسل‌شدن.
- **PDF و EPS:** خروجی برداری مناسب چاپخانه، تابلو‌ساز و تأمین‌کننده خدمات ساخت.
- **PNG:** خروجی شفاف و رستری در ابعاد بزرگ (تا 4096 پیکسل برای نسخه‌های اصلی منتخب).
- **WebP و ICO:** استفاده دیجیتال و فاوآیکون.
- **Source SVG:** فایل‌های قابل ویرایش با متن زنده در پوشه `source/`.
- **Production SVG/PDF:** نوشته‌ها به مسیر تبدیل شده‌اند تا به فونت نصب‌شده وابسته نباشند.
- فایل ZIP شامل مجموعه خروجی‌های تولیدشده و سورس قابل ویرایش است.

## پالت رسمی
- Architectural Navy: `#182B3A`
- Bronze Gold: `#B68A45`
- Steel Blue: `#344B5C`
- Structural Silver: `#D6D9D8`
- Warm Ivory: `#F4F2EC`
- Industrial Black: `#101820`

توکن‌های JSON و CSS در `generated/colors/` موجودند.

## بازتولید خروجی‌ها
فایل ساخت در `tools/build_assets.py.gz.b64` به‌صورت gzip+Base64 نگهداری می‌شود تا مخزن سبک و قابل بازتولید باشد. گردش‌کار زیر آن را روی runner لینوکسی باز می‌کند، با Inkscape خروجی‌های برداری و با ابزارهای تصویر، خروجی‌های raster و PDF را می‌سازد و نتایج را در همین پوشه commit می‌کند. نسخه خوانای اسکریپت نیز در `generated/tools/build_assets.py` قرار می‌گیرد.

## کنترل کیفیت و چاپ
فایل‌های اصلی SVG/PDF/EPS برداری‌اند و در بزرگ‌نمایی پیکسلی نمی‌شوند. PNGها ذاتاً رستری‌اند و در ابعاد مشخص‌شده محدودیت بزرگ‌نمایی دارند. برای چاپ رنگی، چاپخانه باید رنگ‌های RGB را به فرایند CMYK یا رنگ اختصاصی دستگاه تبدیل و نمونه فیزیکی را تأیید کند. برای مهر از نسخه تک‌رنگ استفاده شود و حداقل جزئیات با مهرساز بررسی گردد.

## یادداشت حقوقی
فایل‌ها برای استفاده برند راد گستر آماده شده‌اند؛ جست‌وجو یا تأیید ثبت علامت تجاری در این بسته انجام نشده است.
