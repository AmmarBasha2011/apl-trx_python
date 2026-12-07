# مكتبة trx_python للغة APL

مكتبة trx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trx`.

## التثبيت

```
عمار مكتبة تحميل trx_python
```

أو من داخل مشروعك:

```apl
استورد trx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trx`، فلازم تكون متسطبة:

```
pip install trx-python
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 65، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تركس_تركس_ملف_ميماب_اضمم_فروم_فولدير` | `trx.trx_file_memmap.zip_from_folder` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف` | `trx.trx_file_memmap.TrxFile` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_أغلق` | `trx.trx_file_memmap.TrxFile.close` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_ألحق` | `trx.trx_file_memmap.TrxFile.append` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_إلى_تراكتوجرام` | `trx.trx_file_memmap.TrxFile.to_tractogram` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_إلى_سفت` | `trx.trx_file_memmap.TrxFile.to_sft` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_إلى_ميموري` | `trx.trx_file_memmap.TrxFile.to_memory` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_جلب_جمّع` | `trx.trx_file_memmap.TrxFile.get_group` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_جلب_دتيب_قاموس` | `trx.trx_file_memmap.TrxFile.get_dtype_dict` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_ديبكوبي` | `trx.trx_file_memmap.TrxFile.deepcopy` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_ريسيز` | `trx.trx_file_memmap.TrxFile.resize` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_سيليكت` | `trx.trx_file_memmap.TrxFile.select` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_فروم_تراكتوجرام` | `trx.trx_file_memmap.TrxFile.from_tractogram` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_فروم_سفت` | `trx.trx_file_memmap.TrxFile.from_sft` | دالة |
| `تركس_تركس_ملف_ميماب_تركس_ملف_فروم_كسول_تراكتوجرام` | `trx.trx_file_memmap.TrxFile.from_lazy_tractogram` | دالة |
| `تركس_تركس_ملف_ميماب_حمّل` | `trx.trx_file_memmap.load` | دالة |
| `تركس_تركس_ملف_ميماب_حمّل_فروم_اضمم` | `trx.trx_file_memmap.load_from_zip` | دالة |
| `تركس_تركس_ملف_ميماب_حمّل_فروم_ديريكتوري` | `trx.trx_file_memmap.load_from_directory` | دالة |
| `تركس_تركس_ملف_ميماب_ساف` | `trx.trx_file_memmap.save` | دالة |
| `تركس_تركس_ملف_ميماب_كونكاتينات` | `trx.trx_file_memmap.concatenate` | دالة |
| `تركس_ستريملينيس_وبس_اتحاد` | `trx.streamlines_ops.union` | دالة |
| `تركس_ستريملينيس_وبس_بيرفورم_ستريملينيس_وبيراتيون` | `trx.streamlines_ops.perform_streamlines_operation` | دالة |
| `تركس_ستريملينيس_وبس_تقاطع` | `trx.streamlines_ops.intersection` | دالة |
| `تركس_ستريملينيس_وبس_جلب_ستريملين_مفتاح` | `trx.streamlines_ops.get_streamline_key` | دالة |
| `تركس_ستريملينيس_وبس_فرق` | `trx.streamlines_ops.difference` | دالة |
| `تركس_ستريملينيس_وبس_هاش_ستريملينيس` | `trx.streamlines_ops.hash_streamlines` | دالة |
| `تركس_فيتشير_جلب_تيستينج_فيليس_قاموس` | `trx.fetcher.get_testing_files_dict` | دالة |
| `تركس_فيتشير_جلب_هوم` | `trx.fetcher.get_home` | دالة |
| `تركس_فيتشير_شا_256_مجموع` | `trx.fetcher.sha256sum` | دالة |
| `تركس_فيتشير_فيتش_بيانات` | `trx.fetcher.fetch_data` | دالة |
| `تركس_فيتشير_مد_5_مجموع` | `trx.fetcher.md5sum` | دالة |
| `تركس_كلي_جينيرات` | `trx.cli.generate` | دالة |
| `تركس_كلي_فاليدات` | `trx.cli.validate` | دالة |
| `تركس_كلي_فيريفي_هيدير` | `trx.cli.verify_header` | دالة |
| `تركس_كلي_كومبار` | `trx.cli.compare` | دالة |
| `تركس_كلي_كونفيرت` | `trx.cli.convert` | دالة |
| `تركس_كلي_كونفيرت_دسي` | `trx.cli.convert_dsi` | دالة |
| `تركس_كلي_كونكاتينات_تراكتوجرامس` | `trx.cli.concatenate_tractograms` | دالة |
| `تركس_كلي_مانيبولات_دتيب` | `trx.cli.manipulate_dtype` | دالة |
| `تركس_كلي_معلومات` | `trx.cli.info` | دالة |
| `تركس_كلي_مين` | `trx.cli.main` | دالة |
| `تركس_وتيلس_أغلق_ور_احذف_ماب` | `trx.utils.close_or_delete_mmap` | دالة |
| `تركس_وتيلس_ألحق_جينيراتور_إلى_قاموس` | `trx.utils.append_generator_to_dict` | دالة |
| `تركس_وتيلس_جلب_اعكس_ينوم` | `trx.utils.get_reverse_enum` | دالة |
| `تركس_وتيلس_جلب_اكسيس_شيفت_فيكتور` | `trx.utils.get_axis_shift_vector` | دالة |
| `تركس_وتيلس_جلب_اكسيس_فليب_فيكتور` | `trx.utils.get_axis_flip_vector` | دالة |
| `تركس_وتيلس_جلب_ريفيرينك_معلومات_غلاف` | `trx.utils.get_reference_info_wrapper` | دالة |
| `تركس_وتيلس_جلب_شيفت_فيكتور` | `trx.utils.get_shift_vector` | دالة |
| `تركس_وتيلس_حمّل_ماتريكس_ين_أي_فورمات` | `trx.utils.load_matrix_in_any_format` | دالة |
| `تركس_وتيلس_فليب_سفت` | `trx.utils.flip_sft` | دالة |
| `تركس_وتيلس_فيريفي_تركس_دتيب` | `trx.utils.verify_trx_dtype` | دالة |
| `تركس_وتيلس_قسّم_اسم_ويث_جز` | `trx.utils.split_name_with_gz` | دالة |
| `تركس_وتيلس_كونفيرت_بيانات_قاموس_إلى_تراكتوجرام` | `trx.utils.convert_data_dict_to_tractogram` | دالة |
| `تركس_وتيلس_هل_هيدير_كومباتيبل` | `trx.utils.is_header_compatible` | دالة |
| `تركس_وركفلوس_تراكتوجرام_سيمبل_كومبار` | `trx.workflows.tractogram_simple_compare` | دالة |
| `تركس_وركفلوس_جينيرات_تركس_فروم_سكراتش` | `trx.workflows.generate_trx_from_scratch` | دالة |
| `تركس_وركفلوس_فاليدات_تراكتوجرام` | `trx.workflows.validate_tractogram` | دالة |
| `تركس_وركفلوس_فيريفي_هيدير_كومباتيبيليتي` | `trx.workflows.verify_header_compatibility` | دالة |
| `تركس_وركفلوس_كونفيرت_تراكتوجرام` | `trx.workflows.convert_tractogram` | دالة |
| `تركس_وركفلوس_كونفيرت_دسي_ستوديو` | `trx.workflows.convert_dsi_studio` | دالة |
| `تركس_وركفلوس_مانيبولات_تركس_داتاتيب` | `trx.workflows.manipulate_trx_datatype` | دالة |
| `تركس_يو_جلب_تركس_تمب_دير` | `trx.io.get_trx_tmp_dir` | دالة |
| `تركس_يو_حمّل` | `trx.io.load` | دالة |
| `تركس_يو_حمّل_سفت_ويث_ريفيرينك` | `trx.io.load_sft_with_reference` | دالة |
| `تركس_يو_ساف` | `trx.io.save` | دالة |
| `تركس_ستريملينيس_وبس_MIN_NB_بوينتس` | `trx.streamlines_ops.MIN_NB_POINTS` | ثابت |
| `تركس_فيتشير_TEST_DATA_API_URL` | `trx.fetcher.TEST_DATA_API_URL` | ثابت |
| `تركس_فيتشير_TEST_DATA_BASE_URL` | `trx.fetcher.TEST_DATA_BASE_URL` | ثابت |
| `تركس_فيتشير_TEST_DATA_REPO` | `trx.fetcher.TEST_DATA_REPO` | ثابت |
| `تركس_فيتشير_TEST_DATA_TAG` | `trx.fetcher.TEST_DATA_TAG` | ثابت |
