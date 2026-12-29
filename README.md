Last updated: 2026-12-05

# مكتبة pygeoif للغة APL

مكتبة pygeoif للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygeoif`.

## التثبيت

```
عمار مكتبة تحميل pygeoif
```

أو من داخل مشروعك:

```apl
استورد pygeoif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygeoif`، فلازم تكون متسطبة:

```
pip install pygeoif
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 47، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجيويف_أنواع_جيو_فيتور_كوليكتيون_ينتيرفاك` | `pygeoif.types.GeoFeatureCollectionInterface` | دالة |
| `بيجيويف_أنواع_جيو_فيتور_ينتيرفاك` | `pygeoif.types.GeoFeatureInterface` | دالة |
| `بيجيويف_أنواع_جيو_كوليكتيون_نوع` | `pygeoif.types.GeoCollectionType` | دالة |
| `بيجيويف_أنواع_جيو_كوليكتيون_ينتيرفاك` | `pygeoif.types.GeoCollectionInterface` | دالة |
| `بيجيويف_أنواع_جيو_نوع` | `pygeoif.types.GeoType` | دالة |
| `بيجيويف_أنواع_جيو_ينتيرفاك` | `pygeoif.types.GeoInterface` | دالة |
| `بيجيويف_جيوميتري_بوليجون` | `pygeoif.geometry.Polygon` | دالة |
| `بيجيويف_جيوميتري_بوليجون_فروم_كورديناتيس` | `pygeoif.geometry.Polygon.from_coordinates` | دالة |
| `بيجيويف_جيوميتري_بوليجون_فروم_لينير_رينجس` | `pygeoif.geometry.Polygon.from_linear_rings` | دالة |
| `بيجيويف_جيوميتري_بوينت` | `pygeoif.geometry.Point` | دالة |
| `بيجيويف_جيوميتري_بوينت_فروم_كورديناتيس` | `pygeoif.geometry.Point.from_coordinates` | دالة |
| `بيجيويف_جيوميتري_جيوميتري_كوليكتيون` | `pygeoif.geometry.GeometryCollection` | دالة |
| `بيجيويف_جيوميتري_سطر_نص` | `pygeoif.geometry.LineString` | دالة |
| `بيجيويف_جيوميتري_سطر_نص_فروم_بوينتس` | `pygeoif.geometry.LineString.from_points` | دالة |
| `بيجيويف_جيوميتري_سطر_نص_فروم_كورديناتيس` | `pygeoif.geometry.LineString.from_coordinates` | دالة |
| `بيجيويف_جيوميتري_لينير_رينج` | `pygeoif.geometry.LinearRing` | دالة |
| `بيجيويف_جيوميتري_مولتي_بوليجون` | `pygeoif.geometry.MultiPolygon` | دالة |
| `بيجيويف_جيوميتري_مولتي_بوليجون_فروم_بوليجونس` | `pygeoif.geometry.MultiPolygon.from_polygons` | دالة |
| `بيجيويف_جيوميتري_مولتي_بوينت` | `pygeoif.geometry.MultiPoint` | دالة |
| `بيجيويف_جيوميتري_مولتي_بوينت_فروم_بوينتس` | `pygeoif.geometry.MultiPoint.from_points` | دالة |
| `بيجيويف_جيوميتري_مولتي_سطر_نص` | `pygeoif.geometry.MultiLineString` | دالة |
| `بيجيويف_جيوميتري_مولتي_سطر_نص_فروم_لينيسترينجس` | `pygeoif.geometry.MultiLineString.from_linestrings` | دالة |
| `بيجيويف_فاكتوريس_بوكس` | `pygeoif.factories.box` | دالة |
| `بيجيويف_فاكتوريس_جلب_ورينتيد_رينج` | `pygeoif.factories.get_oriented_ring` | دالة |
| `بيجيويف_فاكتوريس_شاب` | `pygeoif.factories.shape` | دالة |
| `بيجيويف_فاكتوريس_فروم_وكت` | `pygeoif.factories.from_wkt` | دالة |
| `بيجيويف_فاكتوريس_فورك_2_د` | `pygeoif.factories.force_2d` | دالة |
| `بيجيويف_فاكتوريس_فورك_3_د` | `pygeoif.factories.force_3d` | دالة |
| `بيجيويف_فاكتوريس_قسّم_وكت_كومبونينتس` | `pygeoif.factories.split_wkt_components` | دالة |
| `بيجيويف_فاكتوريس_مابينج` | `pygeoif.factories.mapping` | دالة |
| `بيجيويف_فاكتوريس_نوم` | `pygeoif.factories.num` | دالة |
| `بيجيويف_فاكتوريس_ورينت` | `pygeoif.factories.orient` | دالة |
| `بيجيويف_فونكتيونس_ديدوب` | `pygeoif.functions.dedupe` | دالة |
| `بيجيويف_فونكتيونس_سيجنيد_اري` | `pygeoif.functions.signed_area` | دالة |
| `بيجيويف_فونكتيونس_سينترويد` | `pygeoif.functions.centroid` | دالة |
| `بيجيويف_فونكتيونس_كومبار_جيو_ينتيرفاك` | `pygeoif.functions.compare_geo_interface` | دالة |
| `بيجيويف_فونكتيونس_كومبار_كورديناتيس` | `pygeoif.functions.compare_coordinates` | دالة |
| `بيجيويف_فونكتيونس_كونفيكس_هول` | `pygeoif.functions.convex_hull` | دالة |
| `بيجيويف_فونكتيونس_موف_جيو_ينتيرفاك` | `pygeoif.functions.move_geo_interface` | دالة |
| `بيجيويف_فونكتيونس_موف_كوردينات` | `pygeoif.functions.move_coordinate` | دالة |
| `بيجيويف_فونكتيونس_موف_كورديناتيس` | `pygeoif.functions.move_coordinates` | دالة |
| `بيجيويف_فيتور_فيتور` | `pygeoif.feature.Feature` | دالة |
| `بيجيويف_فيتور_فيتور_جيو_ينتيرفاك_يكوالس` | `pygeoif.feature.feature_geo_interface_equals` | دالة |
| `بيجيويف_فيتور_فيتور_كوليكتيون` | `pygeoif.feature.FeatureCollection` | دالة |
| `بيجيويف_يكسيبتيونس_WKT_بارسير_خطأ` | `pygeoif.exceptions.WKTParserError` | دالة |
| `بيجيويف_يكسيبتيونس_ديمينسيون_خطأ` | `pygeoif.exceptions.DimensionError` | دالة |
| `بيجيويف_يكسيبتيونس_ينفاليد_جيوميتري_خطأ` | `pygeoif.exceptions.InvalidGeometryError` | دالة |
