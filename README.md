# مكتبة plum_py للغة APL

مكتبة plum للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plum`.

## التثبيت

```
عمار مكتبة تحميل plum_py
```

أو من داخل مشروعك:

```apl
استورد plum
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `plum`، فلازم تكون متسطبة:

```
pip install plum-py
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 139، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلوم_اترديكت_اتر_قاموس` | `plum.attrdict.AttrDict` | دالة |
| `بلوم_اترديكت_اتر_قاموس_X` | `plum.attrdict.AttrDictX` | دالة |
| `بلوم_اري_اري_X` | `plum.array.ArrayX` | دالة |
| `بلوم_اري_كرر_ديمس` | `plum.array.iterate_dims` | دالة |
| `بلوم_بايتات_بايتات_X` | `plum.bytes.BytesX` | دالة |
| `بلوم_بوفير_بوفير` | `plum.buffer.Buffer` | دالة |
| `بلوم_بوفير_بوفير_ونباك` | `plum.buffer.Buffer.unpack` | دالة |
| `بلوم_بوفير_بوفير_ونباك_اند_فرّغ` | `plum.buffer.Buffer.unpack_and_dump` | دالة |
| `بلوم_بيانات_بيانات` | `plum.data.Data` | دالة |
| `بلوم_بيانات_بيانات_باك` | `plum.data.Data.pack` | دالة |
| `بلوم_بيانات_بيانات_باك_اند_فرّغ` | `plum.data.Data.pack_and_dump` | دالة |
| `بلوم_بيانات_بيانات_عرض` | `plum.data.Data.view` | دالة |
| `بلوم_بيانات_بيانات_ميتا` | `plum.data.DataMeta` | دالة |
| `بلوم_بيانات_بيانات_ونباك` | `plum.data.Data.unpack` | دالة |
| `بلوم_بيانات_بيانات_ونباك_اند_فرّغ` | `plum.data.Data.unpack_and_dump` | دالة |
| `بلوم_بيانات_بيانات_يباك` | `plum.data.Data.ipack` | دالة |
| `بلوم_بيانات_بيانات_يباك_اند_فرّغ` | `plum.data.Data.ipack_and_dump` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلد` | `plum.bitfields.BitField` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلد_جيتير` | `plum.bitfields.BitField.getter` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلد_ديليتير` | `plum.bitfields.BitField.deleter` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلد_سيتير` | `plum.bitfields.BitField.setter` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلد_فينيش_ينيتياليزاتيون` | `plum.bitfields.BitField.finish_initialization` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلدس` | `plum.bitfields.BitFields` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلدس_اسديكت` | `plum.bitfields.BitFields.asdict` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلدس_فروم_صحيح` | `plum.bitfields.BitFields.from_int` | دالة |
| `بلوم_بيتفيلدس_بيت_فيلدس_ميتا` | `plum.bitfields.BitFieldsMeta` | دالة |
| `بلوم_بيتفيلدس_بيتفيلد` | `plum.bitfields.bitfield` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير` | `plum.bitfields.code_maker.CodeMaker` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_أسطر` | `plum.bitfields.code_maker.CodeMaker.iter_lines` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_جيتير_أسطر` | `plum.bitfields.code_maker.CodeMaker.iter_getter_lines` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_ريبر_أسطر` | `plum.bitfields.code_maker.CodeMaker.iter_repr_lines` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_سيتير_أسطر` | `plum.bitfields.code_maker.CodeMaker.iter_setter_lines` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_كود_ماكير_تكرار_ينيت_أسطر` | `plum.bitfields.code_maker.CodeMaker.iter_init_lines` | دالة |
| `بلوم_بيتفيلدس_ميتا_بلينديد_افتراضي` | `plum.bitfields.meta.BlendedDefault` | دالة |
| `بلوم_بيتفيلدس_ميتا_بلينديد_افتراضي_أضف` | `plum.bitfields.meta.BlendedDefault.add` | دالة |
| `بلوم_ترانسفورم_ترانسفورم` | `plum.transform.Transform` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_باك` | `plum.transform.Transform.pack` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_باك_اند_فرّغ` | `plum.transform.Transform.pack_and_dump` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_عرض` | `plum.transform.Transform.view` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_ميتا` | `plum.transform.TransformMeta` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_ونباك` | `plum.transform.Transform.unpack` | دالة |
| `بلوم_ترانسفورم_ترانسفورم_ونباك_اند_فرّغ` | `plum.transform.Transform.unpack_and_dump` | دالة |
| `بلوم_ديسيمال_ديسيمال_X` | `plum.decimal.DecimalX` | دالة |
| `بلوم_ستروكتور_بيتفيلد_ميمبير` | `plum.structure.bitfield_member` | دالة |
| `بلوم_ستروكتور_ديميد_ميمبير` | `plum.structure.dimmed_member` | دالة |
| `بلوم_ستروكتور_ستروكتور` | `plum.structure.Structure` | دالة |
| `بلوم_ستروكتور_ستروكتور_اسديكت` | `plum.structure.Structure.asdict` | دالة |
| `بلوم_ستروكتور_ستروكتور_ميتا` | `plum.structure.StructureMeta` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض` | `plum.structure.structureview.StructureView` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_أدرج` | `plum.structure.structureview.StructureView.insert` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_ألحق` | `plum.structure.structureview.StructureView.append` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_احذف` | `plum.structure.structureview.StructureView.remove` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اسحب` | `plum.structure.structureview.StructureView.pop` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اسديكت` | `plum.structure.structureview.StructureView.asdict` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_اعكس` | `plum.structure.structureview.StructureView.reverse` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_امسح` | `plum.structure.structureview.StructureView.clear` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_انسخ` | `plum.structure.structureview.StructureView.copy` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_رتّب` | `plum.structure.structureview.StructureView.sort` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_عدد` | `plum.structure.structureview.StructureView.count` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_فهرس` | `plum.structure.structureview.StructureView.index` | دالة |
| `بلوم_ستروكتور_ستروكتوريفيو_ستروكتور_عرض_مدّد` | `plum.structure.structureview.StructureView.extend` | دالة |
| `بلوم_ستروكتور_سيزيد_ميمبير` | `plum.structure.sized_member` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير` | `plum.structure.code_maker.CodeMaker` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_أسطر` | `plum.structure.code_maker.CodeMaker.iter_lines` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_باك_أسطر` | `plum.structure.code_maker.CodeMaker.iter_pack_lines` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ريبر` | `plum.structure.code_maker.CodeMaker.iter_repr` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_كومبار` | `plum.structure.code_maker.CodeMaker.iter_compare` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_كومبار_ونفولد` | `plum.structure.code_maker.CodeMaker.iter_compare_unfold` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ونباك_أسطر` | `plum.structure.code_maker.CodeMaker.iter_unpack_lines` | دالة |
| `بلوم_ستروكتور_كود_ماكير_كود_ماكير_تكرار_ينيت_أسطر` | `plum.structure.code_maker.CodeMaker.iter_init_lines` | دالة |
| `بلوم_ستروكتور_ميتا_جلب_وفسيتس_اند_نبيتيس` | `plum.structure.meta.get_offsets_and_nbytes` | دالة |
| `بلوم_ستروكتور_ميمبير` | `plum.structure.member` | دالة |
| `بلوم_سيزيد_سيزيد_X` | `plum.sized.SizedX` | دالة |
| `بلوم_صحيح_صحيح_X` | `plum.int.IntX` | دالة |
| `بلوم_صحيح_صحيح_عرض` | `plum.int.IntView` | دالة |
| `بلوم_صحيح_صحيح_عرض_إلى_بايتات` | `plum.int.IntView.to_bytes` | دالة |
| `بلوم_عرض_بلوم_عرض` | `plum.view.PlumView` | دالة |
| `بلوم_عرض_بلوم_عرض_باك` | `plum.view.PlumView.pack` | دالة |
| `بلوم_عرض_بلوم_عرض_باك_اند_فرّغ` | `plum.view.PlumView.pack_and_dump` | دالة |
| `بلوم_عرض_بلوم_عرض_ضبط` | `plum.view.PlumView.set` | دالة |
| `بلوم_عرض_بلوم_عرض_كاست` | `plum.view.PlumView.cast` | دالة |
| `بلوم_عرض_بلوم_عرض_ونباك` | `plum.view.PlumView.unpack` | دالة |
| `بلوم_عرض_بلوم_عرض_ونباك_اند_فرّغ` | `plum.view.PlumView.unpack_and_dump` | دالة |
| `بلوم_عرض_بلوم_عرض_يباك` | `plum.view.PlumView.ipack` | دالة |
| `بلوم_عرض_بلوم_عرض_يباك_اند_فرّغ` | `plum.view.PlumView.ipack_and_dump` | دالة |
| `بلوم_عرض_رقم_عرض` | `plum.view.NumberView` | دالة |
| `بلوم_عشري_عشري_X` | `plum.float.FloatX` | دالة |
| `بلوم_عشري_عشري_عرض` | `plum.float.FloatView` | دالة |
| `بلوم_علم_علم_X` | `plum.flag.FlagX` | دالة |
| `بلوم_عناصر_افتراضي` | `plum.items.Default` | دالة |
| `بلوم_عناصر_عناصر_X` | `plum.items.ItemsX` | دالة |
| `بلوم_عناصر_كالكسيز` | `plum.items.calcsize` | دالة |
| `بلوم_فرّغ_أساس` | `plum.dump.Base` | دالة |
| `بلوم_فرّغ_أساس_أضف_ريكورد` | `plum.dump.Base.add_record` | دالة |
| `بلوم_فرّغ_أساس_أضف_يكسترا_بايتات` | `plum.dump.Base.add_extra_bytes` | دالة |
| `بلوم_فرّغ_ريكورد` | `plum.dump.Record` | دالة |
| `بلوم_فرّغ_ريكورد_تكرار_ريكوردس` | `plum.dump.Record.iter_records` | دالة |
| `بلوم_فرّغ_فرّغ` | `plum.dump.Dump` | دالة |
| `بلوم_فرّغ_فرّغ_تريم_بلانك_ريكورد` | `plum.dump.Dump.trim_blank_record` | دالة |
| `بلوم_فرّغ_فرّغ_تكرار_ريكوردس` | `plum.dump.Dump.iter_records` | دالة |
| `بلوم_كونفورمانك_كاس` | `plum.conformance.Case` | دالة |
| `بلوم_كونفورمانك_كاس_بيانات` | `plum.conformance.CaseData` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بوفير_ونباك` | `plum.conformance.Case.test_buffer_unpack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بوفير_ونباك_اند_فرّغ` | `plum.conformance.Case.test_buffer_unpack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_فرّغ` | `plum.conformance.Case.test_data_store_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_نبيتيس_بروبيرتي` | `plum.conformance.Case.test_data_store_nbytes_property` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_يباك` | `plum.conformance.Case.test_data_store_ipack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_بيانات_ستور_يباك_اند_فرّغ` | `plum.conformance.Case.test_data_store_ipack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ترانسفورم_باك` | `plum.conformance.Case.test_transform_pack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ترانسفورم_باك_اند_فرّغ` | `plum.conformance.Case.test_transform_pack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ترانسفورم_نبيتيس_بروبيرتي` | `plum.conformance.Case.test_transform_nbytes_property` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ترانسفورم_ونباك` | `plum.conformance.Case.test_transform_unpack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ترانسفورم_ونباك_اند_فرّغ` | `plum.conformance.Case.test_transform_unpack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_وتيليتي_باك` | `plum.conformance.Case.test_utility_pack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_وتيليتي_باك_اند_فرّغ` | `plum.conformance.Case.test_utility_pack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_وتيليتي_ونباك` | `plum.conformance.Case.test_utility_unpack` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_وتيليتي_ونباك_اند_فرّغ` | `plum.conformance.Case.test_utility_unpack_and_dump` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ونباك_شورتاج` | `plum.conformance.Case.test_unpack_shortage` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_ونباك_يكسيس` | `plum.conformance.Case.test_unpack_excess` | دالة |
| `بلوم_كونفورمانك_كاس_تيست_يمبليمينتاتيون` | `plum.conformance.Case.test_implementation` | دالة |
| `بلوم_كونفورمانك_وراب_ميساج` | `plum.conformance.wrap_message` | دالة |
| `بلوم_كونفورمانك_يكستراكت_ميثود_كود` | `plum.conformance.extract_method_code` | دالة |
| `بلوم_لاشيء_لاشيء_X` | `plum.none.NoneX` | دالة |
| `بلوم_نص_نص_X` | `plum.str.StrX` | دالة |
| `بلوم_وبتيونال_وبتيونال_X` | `plum.optional.OptionalX` | دالة |
| `بلوم_وبجيكت_وبجيكت_X` | `plum.object.ObjectX` | دالة |
| `بلوم_وتيليتيس_باك` | `plum.utilities.pack` | دالة |
| `بلوم_وتيليتيس_باك_اند_فرّغ` | `plum.utilities.pack_and_dump` | دالة |
| `بلوم_وتيليتيس_كالكسيز` | `plum.utilities.calcsize` | دالة |
| `بلوم_وتيليتيس_ونباك` | `plum.utilities.unpack` | دالة |
| `بلوم_وتيليتيس_ونباك_اند_فرّغ` | `plum.utilities.unpack_and_dump` | دالة |
| `بلوم_يبادريس_I_بف_4_ادريس_X` | `plum.ipaddress.IPv4AddressX` | دالة |
| `بلوم_يكسيبتيونس_باك_خطأ` | `plum.exceptions.PackError` | دالة |
| `بلوم_يكسيبتيونس_حجم_خطأ` | `plum.exceptions.SizeError` | دالة |
| `بلوم_يكسيبتيونس_ونباك_خطأ` | `plum.exceptions.UnpackError` | دالة |
| `بلوم_يكسيبتيونس_يكسيس_ميموري_خطأ` | `plum.exceptions.ExcessMemoryError` | دالة |
| `بلوم_يكسيبتيونس_يمبليمينتاتيون_خطأ` | `plum.exceptions.ImplementationError` | دالة |
| `بلوم_يكسيبتيونس_ينسوفيسينت_ميموري_خطأ` | `plum.exceptions.InsufficientMemoryError` | دالة |
| `بلوم_ينوم_ينوم_X` | `plum.enum.EnumX` | دالة |
| `بلوم_بيتفيلدس_كود_ماكير_يندينت` | `plum.bitfields.code_maker.INDENT` | ثابت |
