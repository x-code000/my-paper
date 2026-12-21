[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25496970.svg)](https://doi.org/10.5281/zenodo.25496970)

# نقاط الشبكة الصحيحة على محيط الدائرة والكرة والأبعاد العليا

## Integer Lattice Points on the Circumference of a Circle, on a Sphere, and in Higher Dimensions

دراسة شاملة في الأسس النظرية والمتتاليات ودوال ثيتا، مع صيغ تقريبية مغلقة
وموحّدة للتنبؤ بمواضع تلامس نقاط الشبكة الصحيحة مع محيط الدائرة في بعدين،
وسطح الكرة في ثلاثة أبعاد، والكرات الفائقة في الأبعاد الأعلى.

*A comprehensive study of the theoretical foundations, integer sequences, and
theta functions behind lattice-point contacts, with calibrated closed-form
formulas that predict, in a single O(1) step, where the k-th contact occurs
and how many lattice points it contains — for the circle (d = 2), the sphere
(d = 3), and hyperspheres in higher dimensions (d ≥ 4).*

## محتويات المستودع · Contents

داخل مجلد [`hypersphere-lattice-points`](hypersphere-lattice-points/):

- [`hypersphere_lattice_points_summary_ar.txt`](hypersphere-lattice-points/hypersphere_lattice_points_summary_ar.txt) — الدراسة بالعربية
- [`hypersphere_lattice_points_summary_en.txt`](hypersphere-lattice-points/hypersphere_lattice_points_summary_en.txt) — the study in English
- [`predict_hypersphere_lattice.py`](hypersphere-lattice-points/predict_hypersphere_lattice.py) — برنامج Python الموحّد لكل الأبعاد

## أبرز النتائج · Highlights

- **بعدان (الدائرة):** صيغة مغلقة معايَرة لموضع التلامس رقم k وعدد النقاط
  المتوقع، بدقة موضع مُبلَّغ عنها في الدراسة تبلغ 99.92% عند التحقق حتى
  k = 20,000.
- **ثلاثة أبعاد (الكرة):** كثافة التلامس ثابتة وتساوي 5/6، وموضع التلامس
  خطّي تقريبًا: n̂ₖ = 1.2k − 4.5، بدقة موضع مُبلَّغ عنها تبلغ 99.96%.
- **أربعة أبعاد فأكثر:** تختفي الفجوات تمامًا (الكثافة = 1)، وصيغة موحّدة
  واحدة تعطي العدد المتوقع للنقاط في أي بُعد.

- **2D (circle):** calibrated closed-form prediction of the k-th contact
  location and point count, with 99.92% location accuracy reported in the
  study for validation up to k = 20,000.
- **3D (sphere):** constant contact density of 5/6 and a near-linear contact
  location, n̂ₖ = 1.2k − 4.5, with 99.96% reported location accuracy.
- **d ≥ 4:** gaps disappear entirely (density = 1), and one unified formula
  gives the expected point count in any dimension.

## تشغيل البرنامج · Running the code

```bash
python hypersphere-lattice-points/predict_hypersphere_lattice.py
```

يطبع البرنامج تنبؤات التلامس رقم 1000 في الأبعاد 2 و3 و4 و5. ويمكن استيراد
الدالة `predict_hypersphere_lattice(k, d)` واستدعاؤها لأي رقم تلامس k
وأي بُعد d ≥ 2.

*The script prints predictions for the 1000th contact in dimensions 2–5.
Import `predict_hypersphere_lattice(k, d)` to query any contact index k in
any dimension d ≥ 2.*

## الاستشهاد · Citation

Ismail Al Ali. *Integer Lattice Points on the Circumference of a Circle, on a Sphere, and in Higher Dimensions.* Zenodo, 2026. DOI: [10.5281/zenodo.25496970](https://doi.org/10.5281/zenodo.25496970)
