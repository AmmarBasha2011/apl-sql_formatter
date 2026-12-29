Last updated: 2026-12-04

# مكتبة sql_formatter للغة APL

مكتبة sql_formatter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sql_formatter`.

## التثبيت

```
عمار مكتبة تحميل sql_formatter
```

أو من داخل مشروعك:

```apl
استورد sql_formatter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sql_formatter`، فلازم تكون متسطبة:

```
pip install sql-formatter
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 55، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقل_فورماتير_فاليداتيون_فاليدات_بالانسيد_بارينثيسيس` | `sql_formatter.validation.validate_balanced_parenthesis` | دالة |
| `سقل_فورماتير_فاليداتيون_فاليدات_سيميكولون` | `sql_formatter.validation.validate_semicolon` | دالة |
| `سقل_فورماتير_فاليداتيون_فاليدات_كاس_وهين` | `sql_formatter.validation.validate_case_when` | دالة |
| `سقل_فورماتير_فورمات_ملف_فورمات_سقل_فيليس` | `sql_formatter.format_file.format_sql_files` | دالة |
| `سقل_فورماتير_فورمات_ملف_فورمات_سقل_فيليس_كلي` | `sql_formatter.format_file.format_sql_files_cli` | دالة |
| `سقل_فورماتير_فورمات_ملف_فورمات_سقل_كوماندس` | `sql_formatter.format_file.format_sql_commands` | دالة |
| `سقل_فورماتير_فورمات_ملف_فورمات_سقل_ملف` | `sql_formatter.format_file.format_sql_file` | دالة |
| `سقل_فورماتير_كور_أضف_سيميكولون` | `sql_formatter.core.add_semicolon` | دالة |
| `سقل_فورماتير_كور_أضف_وهيتيسباسيس_كويري` | `sql_formatter.core.add_whitespaces_query` | دالة |
| `سقل_فورماتير_كور_احذف_ورونج_نهاية_فاصلة` | `sql_formatter.core.remove_wrong_end_comma` | دالة |
| `سقل_فورماتير_كور_بريفورمات_ستاتيمينتس` | `sql_formatter.core.preformat_statements` | دالة |
| `سقل_فورماتير_كور_ريفورمات_تو_لونج_سطر` | `sql_formatter.core.reformat_too_long_line` | دالة |
| `سقل_فورماتير_كور_فورمات_اربط` | `sql_formatter.core.format_join` | دالة |
| `سقل_فورماتير_كور_فورمات_ستاتيمينت_سطر` | `sql_formatter.core.format_statement_line` | دالة |
| `سقل_فورماتير_كور_فورمات_ستاتيمينتس` | `sql_formatter.core.format_statements` | دالة |
| `سقل_فورماتير_كور_فورمات_سقل` | `sql_formatter.core.format_sql` | دالة |
| `سقل_فورماتير_كور_فورمات_سيليكت` | `sql_formatter.core.format_select` | دالة |
| `سقل_فورماتير_كور_فورمات_سيمبل_سقل` | `sql_formatter.core.format_simple_sql` | دالة |
| `سقل_فورماتير_كور_فورمات_عند` | `sql_formatter.core.format_on` | دالة |
| `سقل_فورماتير_كور_فورمات_فروم` | `sql_formatter.core.format_from` | دالة |
| `سقل_فورماتير_كور_فورمات_قسّم_حسب` | `sql_formatter.core.format_partition_by` | دالة |
| `سقل_فورماتير_كور_فورمات_كاس_وهين` | `sql_formatter.core.format_case_when` | دالة |
| `سقل_فورماتير_كور_فورمات_مولتيلين_كومينتس` | `sql_formatter.core.format_multiline_comments` | دالة |
| `سقل_فورماتير_كور_فورمات_وهير` | `sql_formatter.core.format_where` | دالة |
| `سقل_فورماتير_كور_كلين_كويري` | `sql_formatter.core.clean_query` | دالة |
| `سقل_فورماتير_كور_لويركاس_كويري` | `sql_formatter.core.lowercase_query` | دالة |
| `سقل_فورماتير_وتيلس_أضف_نيولين_يندينتاتيون` | `sql_formatter.utils.add_newline_indentation` | دالة |
| `سقل_فورماتير_وتيلس_أضف_وهيتيسباسيس_بعد_فاصلة` | `sql_formatter.utils.add_whitespaces_after_comma` | دالة |
| `سقل_فورماتير_وتيلس_أضف_وهيتيسباسيس_بيتوين_سيمبولس` | `sql_formatter.utils.add_whitespaces_between_symbols` | دالة |
| `سقل_فورماتير_وتيلس_احذف_ريدوندانت_وهيتيسباسيس` | `sql_formatter.utils.remove_redundant_whitespaces` | دالة |
| `سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_بارينثيسيس` | `sql_formatter.utils.remove_whitespaces_parenthesis` | دالة |
| `سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_كومينتس` | `sql_formatter.utils.remove_whitespaces_comments` | دالة |
| `سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_نيولين` | `sql_formatter.utils.remove_whitespaces_newline` | دالة |
| `سقل_فورماتير_وتيلس_اسيجن_كومينت` | `sql_formatter.utils.assign_comment` | دالة |
| `سقل_فورماتير_وتيلس_اسيرت_اند_برينت` | `sql_formatter.utils.assert_and_print` | دالة |
| `سقل_فورماتير_وتيلس_تشيك_سقل_كويري` | `sql_formatter.utils.check_sql_query` | دالة |
| `سقل_فورماتير_وتيلس_تشيك_سكيب_ماركير` | `sql_formatter.utils.check_skip_marker` | دالة |
| `سقل_فورماتير_وتيلس_جد_سطر_رقم` | `sql_formatter.utils.find_line_number` | دالة |
| `سقل_فورماتير_وتيلس_ديسيميلاريتي` | `sql_formatter.utils.disimilarity` | دالة |
| `سقل_فورماتير_وتيلس_ريبلاك_نيولين_تشارس` | `sql_formatter.utils.replace_newline_chars` | دالة |
| `سقل_فورماتير_وتيلس_سوب_ين_سقل` | `sql_formatter.utils.sub_in_sql` | دالة |
| `سقل_فورماتير_وتيلس_عدد_أسطر` | `sql_formatter.utils.count_lines` | دالة |
| `سقل_فورماتير_وتيلس_فورمات_سوبكويري` | `sql_formatter.utils.format_subquery` | دالة |
| `سقل_فورماتير_وتيلس_قسّم_ابلي_كونكات` | `sql_formatter.utils.split_apply_concat` | دالة |
| `سقل_فورماتير_وتيلس_قسّم_حسب_سيميكولون` | `sql_formatter.utils.split_by_semicolon` | دالة |
| `سقل_فورماتير_وتيلس_قسّم_كومينت` | `sql_formatter.utils.split_comment` | دالة |
| `سقل_فورماتير_وتيلس_قسّم_كومينت_كوت` | `sql_formatter.utils.split_comment_quote` | دالة |
| `سقل_فورماتير_وتيلس_قسّم_كويري` | `sql_formatter.utils.split_query` | دالة |
| `سقل_فورماتير_وتيلس_كومبريس_ديكتس` | `sql_formatter.utils.compress_dicts` | دالة |
| `سقل_فورماتير_وتيلس_مارك_سي_كومينتس` | `sql_formatter.utils.mark_ci_comments` | دالة |
| `سقل_فورماتير_وتيلس_مارك_كومينتس` | `sql_formatter.utils.mark_comments` | دالة |
| `سقل_فورماتير_وتيلس_يدينتيفي_إنشاء_تابل_عرض` | `sql_formatter.utils.identify_create_table_view` | دالة |
| `سقل_فورماتير_وتيلس_يدينتيفي_نهاية_من_فيلدس` | `sql_formatter.utils.identify_end_of_fields` | دالة |
| `سقل_فورماتير_وتيلس_يدينتيفي_ين_سقل` | `sql_formatter.utils.identify_in_sql` | دالة |
| `سقل_فورماتير_وتيلس_يكستراكت_اوتير_سوبكويري` | `sql_formatter.utils.extract_outer_subquery` | دالة |
