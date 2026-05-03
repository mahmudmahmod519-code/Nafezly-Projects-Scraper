# Nafezly Projects Scraper

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white&style=for-the-badge)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4.12+-green?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white&style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white&style=for-the-badge)

**أدا�� سحب بيانات مشاريع موقع نفذلي**

[English](#english-version) | [عربي](#-وصف-المشروع)

</div>

---

## 📋 وصف المشروع

أدا�� بايثون تقوم باستخراج بيانات جميع المشاريع المعروضة على موقع [نفذلي](https://nafezly.com/projects) بشكل تلقائي وتحويلها إلى ملفات **CSV** و **HTML** جاهزة للاستخدام.

### المميزات

- ✅ استخراج كامل للبيانات (العنوان - الرابط - الوصف - المعلومات الإضافية)
- ✅ دعم الصفحات المتعددة (Scraping جميع الصفحات)
- ✅ حفظ البيانات بتنسيقين (CSV + HTML)
- ✅ كود نظيف وموثق
- ✅ سهل التعديل والتوسع

---

## 🛠️ المتطلبات

```bash
beautifulsoup4
requests
pandas
opencv-python  # (مستورد لكنه غير مستخدم حالياً)
```
### تثبيت المتطلبات

```bash
pip install beautifulsoup4 requests pandas opencv-python
```

## طريقة الاستخدام

1. استنساخ المشروع

```bash
git clone https://github.com/yourusername/nafezly-scraper.git
cd nafezly-scraper
```
2. تشغيل السكريبت

```bash
python scraper.py
```
3. أثناء التشغيل:
- اختر هل تريد سحب كل المشاريع أم صفحة واحدة فقط.
- إذا اخترت صفحة واحدة، أدخل رقم الصفحة.

## الملفات الناتجة

- `projects.csv` → ملف إكسيل جاهز للتحليل
- `projects.html` → جدول HTML جميل يمكن فتحه في المتصفح
 
## هيكل الكود

```bash
nafezly-scraper/
├── scraper.py          # الكود الرئيسي
├── projects.csv        # (يُنشأ تلقائياً)
├── projects.html       # (يُنشأ تلقائياً)
├── README.md
└── requirements.txt
```