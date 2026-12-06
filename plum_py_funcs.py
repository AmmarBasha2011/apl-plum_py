"""مولّد تلقائياً — مكتبة plum_py لـ APL.

مكتبة plum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLUM_PY_FUNCS = {
    "بلوم_اترديكت_اتر_قاموس": "plum.attrdict.AttrDict",
    "بلوم_اترديكت_اتر_قاموس_X": "plum.attrdict.AttrDictX",
    "بلوم_اري_اري_X": "plum.array.ArrayX",
    "بلوم_اري_كرر_ديمس": "plum.array.iterate_dims",
    "بلوم_بايتات_بايتات_X": "plum.bytes.BytesX",
    "بلوم_بوفير_بوفير": "plum.buffer.Buffer",
    "بلوم_بوفير_بوفير_ونباك": "plum.buffer.Buffer.unpack",
    "بلوم_بوفير_بوفير_ونباك_اند_فرّغ": "plum.buffer.Buffer.unpack_and_dump",
    "بلوم_بيانات_بيانات": "plum.data.Data",
    "بلوم_بيانات_بيانات_باك": "plum.data.Data.pack",
    "بلوم_بيانات_بيانات_باك_اند_فرّغ": "plum.data.Data.pack_and_dump",
    "بلوم_بيانات_بيانات_عرض": "plum.data.Data.view",
    "بلوم_بيانات_بيانات_ميتا": "plum.data.DataMeta",
    "بلوم_بيانات_بيانات_ونباك": "plum.data.Data.unpack",
    "بلوم_بيانات_بيانات_ونباك_اند_فرّغ": "plum.data.Data.unpack_and_dump",
    "بلوم_بيانات_بيانات_يباك": "plum.data.Data.ipack",
    "بلوم_بيانات_بيانات_يباك_اند_فرّغ": "plum.data.Data.ipack_and_dump",
    "بلوم_بيتفيلدس_بيت_فيلد": "plum.bitfields.BitField",
    "بلوم_بيتفيلدس_بيت_فيلد_جيتير": "plum.bitfields.BitField.getter",
    "بلوم_بيتفيلدس_بيت_فيلد_ديليتير": "plum.bitfields.BitField.deleter",
    "بلوم_بيتفيلدس_بيت_فيلد_سيتير": "plum.bitfields.BitField.setter",
    "بلوم_بيتفيلدس_بيت_فيلد_فينيش_ينيتياليزاتيون": "plum.bitfields.BitField.finish_initialization",
    "بلوم_بيتفيلدس_بيت_فيلدس": "plum.bitfields.BitFields",
    "بلوم_بيتفيلدس_بيت_فيلدس_اسديكت": "plum.bitfields.BitFields.asdict",
    "بلوم_بيتفيلدس_بيت_فيلدس_فروم_صحيح": "plum.bitfields.BitFields.from_int",
    "بلوم_بيتفيلدس_بيت_فيلدس_ميتا": "plum.bitfields.BitFieldsMeta",
    "بلوم_بيتفيلدس_بيتفيلد": "plum.bitfields.bitfield",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير": "plum.bitfields.code_maker.CodeMaker",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_أسطر": "plum.bitfields.code_maker.CodeMaker.iter_lines",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_جيتير_أسطر": "plum.bitfields.code_maker.CodeMaker.iter_getter_lines",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_ريبر_أسطر": "plum.bitfields.code_maker.CodeMaker.iter_repr_lines",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_سيتير_أسطر": "plum.bitfields.code_maker.CodeMaker.iter_setter_lines",
    "بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_ينيت_أسطر": "plum.bitfields.code_maker.CodeMaker.iter_init_lines",
    "بلوم_بيتفيلدس_ميتا_بلينديد_افتراضي": "plum.bitfields.meta.BlendedDefault",
    "بلوم_بيتفيلدس_ميتا_بلينديد_افتراضي_أضف": "plum.bitfields.meta.BlendedDefault.add",
    "بلوم_ترانسفورم_ترانسفورم": "plum.transform.Transform",
    "بلوم_ترانسفورم_ترانسفورم_باك": "plum.transform.Transform.pack",
    "بلوم_ترانسفورم_ترانسفورم_باك_اند_فرّغ": "plum.transform.Transform.pack_and_dump",
    "بلوم_ترانسفورم_ترانسفورم_عرض": "plum.transform.Transform.view",
    "بلوم_ترانسفورم_ترانسفورم_ميتا": "plum.transform.TransformMeta",
    "بلوم_ترانسفورم_ترانسفورم_ونباك": "plum.transform.Transform.unpack",
    "بلوم_ترانسفورم_ترانسفورم_ونباك_اند_فرّغ": "plum.transform.Transform.unpack_and_dump",
    "بلوم_ديسيمال_ديسيمال_X": "plum.decimal.DecimalX",
    "بلوم_ستروكتور_بيتفيلد_ميمبير": "plum.structure.bitfield_member",
    "بلوم_ستروكتور_ديميد_ميمبير": "plum.structure.dimmed_member",
    "بلوم_ستروكتور_ستروكتور": "plum.structure.Structure",
    "بلوم_ستروكتور_ستروكتور_اسديكت": "plum.structure.Structure.asdict",
    "بلوم_ستروكتور_ستروكتور_ميتا": "plum.structure.StructureMeta",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض": "plum.structure.structureview.StructureView",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_أدرج": "plum.structure.structureview.StructureView.insert",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_ألحق": "plum.structure.structureview.StructureView.append",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_احذف": "plum.structure.structureview.StructureView.remove",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اسحب": "plum.structure.structureview.StructureView.pop",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اسديكت": "plum.structure.structureview.StructureView.asdict",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اعكس": "plum.structure.structureview.StructureView.reverse",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_امسح": "plum.structure.structureview.StructureView.clear",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_انسخ": "plum.structure.structureview.StructureView.copy",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_رتّب": "plum.structure.structureview.StructureView.sort",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_عدد": "plum.structure.structureview.StructureView.count",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_فهرس": "plum.structure.structureview.StructureView.index",
    "بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_مدّد": "plum.structure.structureview.StructureView.extend",
    "بلوم_ستروكتور_سيزيد_ميمبير": "plum.structure.sized_member",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير": "plum.structure.code_maker.CodeMaker",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_أسطر": "plum.structure.code_maker.CodeMaker.iter_lines",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_باك_أسطر": "plum.structure.code_maker.CodeMaker.iter_pack_lines",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ريبر": "plum.structure.code_maker.CodeMaker.iter_repr",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_كومبار": "plum.structure.code_maker.CodeMaker.iter_compare",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_كومبار_ونفولد": "plum.structure.code_maker.CodeMaker.iter_compare_unfold",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ونباك_أسطر": "plum.structure.code_maker.CodeMaker.iter_unpack_lines",
    "بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ينيت_أسطر": "plum.structure.code_maker.CodeMaker.iter_init_lines",
    "بلوم_ستروكتور_ميتا_جلب_وفسيتس_اند_نبيتيس": "plum.structure.meta.get_offsets_and_nbytes",
    "بلوم_ستروكتور_ميمبير": "plum.structure.member",
    "بلوم_سيزيد_سيزيد_X": "plum.sized.SizedX",
    "بلوم_صحيح_صحيح_X": "plum.int.IntX",
    "بلوم_صحيح_صحيح_عرض": "plum.int.IntView",
    "بلوم_صحيح_صحيح_عرض_إلى_بايتات": "plum.int.IntView.to_bytes",
    "بلوم_عرض_بلوم_عرض": "plum.view.PlumView",
    "بلوم_عرض_بلوم_عرض_باك": "plum.view.PlumView.pack",
    "بلوم_عرض_بلوم_عرض_باك_اند_فرّغ": "plum.view.PlumView.pack_and_dump",
    "بلوم_عرض_بلوم_عرض_ضبط": "plum.view.PlumView.set",
    "بلوم_عرض_بلوم_عرض_كاست": "plum.view.PlumView.cast",
    "بلوم_عرض_بلوم_عرض_ونباك": "plum.view.PlumView.unpack",
    "بلوم_عرض_بلوم_عرض_ونباك_اند_فرّغ": "plum.view.PlumView.unpack_and_dump",
    "بلوم_عرض_بلوم_عرض_يباك": "plum.view.PlumView.ipack",
    "بلوم_عرض_بلوم_عرض_يباك_اند_فرّغ": "plum.view.PlumView.ipack_and_dump",
    "بلوم_عرض_رقم_عرض": "plum.view.NumberView",
    "بلوم_عشري_عشري_X": "plum.float.FloatX",
    "بلوم_عشري_عشري_عرض": "plum.float.FloatView",
    "بلوم_علم_علم_X": "plum.flag.FlagX",
    "بلوم_عناصر_افتراضي": "plum.items.Default",
    "بلوم_عناصر_عناصر_X": "plum.items.ItemsX",
    "بلوم_عناصر_كالكسيز": "plum.items.calcsize",
    "بلوم_فرّغ_أساس": "plum.dump.Base",
    "بلوم_فرّغ_أساس_أضف_ريكورد": "plum.dump.Base.add_record",
    "بلوم_فرّغ_أساس_أضف_يكسترا_بايتات": "plum.dump.Base.add_extra_bytes",
    "بلوم_فرّغ_ريكورد": "plum.dump.Record",
    "بلوم_فرّغ_ريكورد_تكرار_ريكوردس": "plum.dump.Record.iter_records",
    "بلوم_فرّغ_فرّغ": "plum.dump.Dump",
    "بلوم_فرّغ_فرّغ_تريم_بلانك_ريكورد": "plum.dump.Dump.trim_blank_record",
    "بلوم_فرّغ_فرّغ_تكرار_ريكوردس": "plum.dump.Dump.iter_records",
    "بلوم_كونفورمانك_كاس": "plum.conformance.Case",
    "بلوم_كونفورمانك_كاس_بيانات": "plum.conformance.CaseData",
    "بلوم_كونفورمانك_كاس_تيست_بوفير_ونباك": "plum.conformance.Case.test_buffer_unpack",
    "بلوم_كونفورمانك_كاس_تيست_بوفير_ونباك_اند_فرّغ": "plum.conformance.Case.test_buffer_unpack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_فرّغ": "plum.conformance.Case.test_data_store_dump",
    "بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_نبيتيس_بروبيرتي": "plum.conformance.Case.test_data_store_nbytes_property",
    "بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_يباك": "plum.conformance.Case.test_data_store_ipack",
    "بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_يباك_اند_فرّغ": "plum.conformance.Case.test_data_store_ipack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_ترانسفورم_باك": "plum.conformance.Case.test_transform_pack",
    "بلوم_كونفورمانك_كاس_تيست_ترانسفورم_باك_اند_فرّغ": "plum.conformance.Case.test_transform_pack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_ترانسفورم_نبيتيس_بروبيرتي": "plum.conformance.Case.test_transform_nbytes_property",
    "بلوم_كونفورمانك_كاس_تيست_ترانسفورم_ونباك": "plum.conformance.Case.test_transform_unpack",
    "بلوم_كونفورمانك_كاس_تيست_ترانسفورم_ونباك_اند_فرّغ": "plum.conformance.Case.test_transform_unpack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_وتيليتي_باك": "plum.conformance.Case.test_utility_pack",
    "بلوم_كونفورمانك_كاس_تيست_وتيليتي_باك_اند_فرّغ": "plum.conformance.Case.test_utility_pack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_وتيليتي_ونباك": "plum.conformance.Case.test_utility_unpack",
    "بلوم_كونفورمانك_كاس_تيست_وتيليتي_ونباك_اند_فرّغ": "plum.conformance.Case.test_utility_unpack_and_dump",
    "بلوم_كونفورمانك_كاس_تيست_ونباك_شورتاج": "plum.conformance.Case.test_unpack_shortage",
    "بلوم_كونفورمانك_كاس_تيست_ونباك_يكسيس": "plum.conformance.Case.test_unpack_excess",
    "بلوم_كونفورمانك_كاس_تيست_يمبليمينتاتيون": "plum.conformance.Case.test_implementation",
    "بلوم_كونفورمانك_وراب_ميساج": "plum.conformance.wrap_message",
    "بلوم_كونفورمانك_يكستراكت_ميثود_كود": "plum.conformance.extract_method_code",
    "بلوم_لاشيء_لاشيء_X": "plum.none.NoneX",
    "بلوم_نص_نص_X": "plum.str.StrX",
    "بلوم_وبتيونال_وبتيونال_X": "plum.optional.OptionalX",
    "بلوم_وبجيكت_وبجيكت_X": "plum.object.ObjectX",
    "بلوم_وتيليتيس_باك": "plum.utilities.pack",
    "بلوم_وتيليتيس_باك_اند_فرّغ": "plum.utilities.pack_and_dump",
    "بلوم_وتيليتيس_كالكسيز": "plum.utilities.calcsize",
    "بلوم_وتيليتيس_ونباك": "plum.utilities.unpack",
    "بلوم_وتيليتيس_ونباك_اند_فرّغ": "plum.utilities.unpack_and_dump",
    "بلوم_يبادريس_I_بف_4_ادريس_X": "plum.ipaddress.IPv4AddressX",
    "بلوم_يكسيبتيونس_باك_خطأ": "plum.exceptions.PackError",
    "بلوم_يكسيبتيونس_حجم_خطأ": "plum.exceptions.SizeError",
    "بلوم_يكسيبتيونس_ونباك_خطأ": "plum.exceptions.UnpackError",
    "بلوم_يكسيبتيونس_يكسيس_ميموري_خطأ": "plum.exceptions.ExcessMemoryError",
    "بلوم_يكسيبتيونس_يمبليمينتاتيون_خطأ": "plum.exceptions.ImplementationError",
    "بلوم_يكسيبتيونس_ينسوفيسينت_ميموري_خطأ": "plum.exceptions.InsufficientMemoryError",
    "بلوم_ينوم_ينوم_X": "plum.enum.EnumX",
}

PLUM_PY_CONSTS = {
    "بلوم_بيتفيلدس_كود_ماكير_يندينت": "plum.bitfields.code_maker.INDENT",
}

IMPORT_MODULES = ['plum', 'plum.array', 'plum.attrdict', 'plum.bitfields', 'plum.bitfields.code_maker', 'plum.bitfields.meta', 'plum.buffer', 'plum.bytes', 'plum.conformance', 'plum.data', 'plum.decimal', 'plum.dump', 'plum.enum', 'plum.exceptions', 'plum.flag', 'plum.float', 'plum.int', 'plum.ipaddress', 'plum.items', 'plum.none', 'plum.object', 'plum.optional', 'plum.sized', 'plum.str', 'plum.structure', 'plum.structure.bitfield_member', 'plum.structure.code_maker', 'plum.structure.dimmed_member', 'plum.structure.member', 'plum.structure.meta', 'plum.structure.sized_member', 'plum.structure.structureview', 'plum.transform', 'plum.utilities', 'plum.view']
IMPORT_CHECK = r"(?<![\w.])(?:plum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLUM_PY_HELP = [
    "# plum_py - مكتبة plum للغة APL",
]

_PLUM_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plum_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLUM_PY_CONSTS:
        return PLUM_PY_CONSTS[word]
    if word in PLUM_PY_FUNCS:
        return PLUM_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLUM_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLUM_PY_TOKEN.sub(_plum_py_replace, text)
