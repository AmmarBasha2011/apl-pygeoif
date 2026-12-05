"""مولّد تلقائياً — مكتبة pygeoif لـ APL.

مكتبة pygeoif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygeoif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGEOIF_FUNCS = {
    "بيجيويف_أنواع_جيو_فيتور_كوليكتيون_ينتيرفاك": "pygeoif.types.GeoFeatureCollectionInterface",
    "بيجيويف_أنواع_جيو_فيتور_ينتيرفاك": "pygeoif.types.GeoFeatureInterface",
    "بيجيويف_أنواع_جيو_كوليكتيون_نوع": "pygeoif.types.GeoCollectionType",
    "بيجيويف_أنواع_جيو_كوليكتيون_ينتيرفاك": "pygeoif.types.GeoCollectionInterface",
    "بيجيويف_أنواع_جيو_نوع": "pygeoif.types.GeoType",
    "بيجيويف_أنواع_جيو_ينتيرفاك": "pygeoif.types.GeoInterface",
    "بيجيويف_جيوميتري_بوليجون": "pygeoif.geometry.Polygon",
    "بيجيويف_جيوميتري_بوليجون_فروم_كورديناتيس": "pygeoif.geometry.Polygon.from_coordinates",
    "بيجيويف_جيوميتري_بوليجون_فروم_لينير_رينجس": "pygeoif.geometry.Polygon.from_linear_rings",
    "بيجيويف_جيوميتري_بوينت": "pygeoif.geometry.Point",
    "بيجيويف_جيوميتري_بوينت_فروم_كورديناتيس": "pygeoif.geometry.Point.from_coordinates",
    "بيجيويف_جيوميتري_جيوميتري_كوليكتيون": "pygeoif.geometry.GeometryCollection",
    "بيجيويف_جيوميتري_سطر_نص": "pygeoif.geometry.LineString",
    "بيجيويف_جيوميتري_سطر_نص_فروم_بوينتس": "pygeoif.geometry.LineString.from_points",
    "بيجيويف_جيوميتري_سطر_نص_فروم_كورديناتيس": "pygeoif.geometry.LineString.from_coordinates",
    "بيجيويف_جيوميتري_لينير_رينج": "pygeoif.geometry.LinearRing",
    "بيجيويف_جيوميتري_مولتي_بوليجون": "pygeoif.geometry.MultiPolygon",
    "بيجيويف_جيوميتري_مولتي_بوليجون_فروم_بوليجونس": "pygeoif.geometry.MultiPolygon.from_polygons",
    "بيجيويف_جيوميتري_مولتي_بوينت": "pygeoif.geometry.MultiPoint",
    "بيجيويف_جيوميتري_مولتي_بوينت_فروم_بوينتس": "pygeoif.geometry.MultiPoint.from_points",
    "بيجيويف_جيوميتري_مولتي_سطر_نص": "pygeoif.geometry.MultiLineString",
    "بيجيويف_جيوميتري_مولتي_سطر_نص_فروم_لينيسترينجس": "pygeoif.geometry.MultiLineString.from_linestrings",
    "بيجيويف_فاكتوريس_بوكس": "pygeoif.factories.box",
    "بيجيويف_فاكتوريس_جلب_ورينتيد_رينج": "pygeoif.factories.get_oriented_ring",
    "بيجيويف_فاكتوريس_شاب": "pygeoif.factories.shape",
    "بيجيويف_فاكتوريس_فروم_وكت": "pygeoif.factories.from_wkt",
    "بيجيويف_فاكتوريس_فورك_2_د": "pygeoif.factories.force_2d",
    "بيجيويف_فاكتوريس_فورك_3_د": "pygeoif.factories.force_3d",
    "بيجيويف_فاكتوريس_قسّم_وكت_كومبونينتس": "pygeoif.factories.split_wkt_components",
    "بيجيويف_فاكتوريس_مابينج": "pygeoif.factories.mapping",
    "بيجيويف_فاكتوريس_نوم": "pygeoif.factories.num",
    "بيجيويف_فاكتوريس_ورينت": "pygeoif.factories.orient",
    "بيجيويف_فونكتيونس_ديدوب": "pygeoif.functions.dedupe",
    "بيجيويف_فونكتيونس_سيجنيد_اري": "pygeoif.functions.signed_area",
    "بيجيويف_فونكتيونس_سينترويد": "pygeoif.functions.centroid",
    "بيجيويف_فونكتيونس_كومبار_جيو_ينتيرفاك": "pygeoif.functions.compare_geo_interface",
    "بيجيويف_فونكتيونس_كومبار_كورديناتيس": "pygeoif.functions.compare_coordinates",
    "بيجيويف_فونكتيونس_كونفيكس_هول": "pygeoif.functions.convex_hull",
    "بيجيويف_فونكتيونس_موف_جيو_ينتيرفاك": "pygeoif.functions.move_geo_interface",
    "بيجيويف_فونكتيونس_موف_كوردينات": "pygeoif.functions.move_coordinate",
    "بيجيويف_فونكتيونس_موف_كورديناتيس": "pygeoif.functions.move_coordinates",
    "بيجيويف_فيتور_فيتور": "pygeoif.feature.Feature",
    "بيجيويف_فيتور_فيتور_جيو_ينتيرفاك_يكوالس": "pygeoif.feature.feature_geo_interface_equals",
    "بيجيويف_فيتور_فيتور_كوليكتيون": "pygeoif.feature.FeatureCollection",
    "بيجيويف_يكسيبتيونس_WKT_بارسير_خطأ": "pygeoif.exceptions.WKTParserError",
    "بيجيويف_يكسيبتيونس_ديمينسيون_خطأ": "pygeoif.exceptions.DimensionError",
    "بيجيويف_يكسيبتيونس_ينفاليد_جيوميتري_خطأ": "pygeoif.exceptions.InvalidGeometryError",
}

PYGEOIF_CONSTS = {
}

IMPORT_MODULES = ['pygeoif', 'pygeoif.exceptions', 'pygeoif.factories', 'pygeoif.feature', 'pygeoif.functions', 'pygeoif.geometry', 'pygeoif.types']
IMPORT_CHECK = r"(?<![\w.])(?:pygeoif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGEOIF_HELP = [
    "# pygeoif - مكتبة pygeoif للغة APL",
]

_PYGEOIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygeoif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGEOIF_CONSTS:
        return PYGEOIF_CONSTS[word]
    if word in PYGEOIF_FUNCS:
        return PYGEOIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGEOIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGEOIF_TOKEN.sub(_pygeoif_replace, text)
