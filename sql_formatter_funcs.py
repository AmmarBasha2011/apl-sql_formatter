"""مولّد تلقائياً — مكتبة sql_formatter لـ APL.

مكتبة sql_formatter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sql_formatter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQL_FORMATTER_FUNCS = {
    "سقل_فورماتير_فاليداتيون_فاليدات_بالانسيد_بارينثيسيس": "sql_formatter.validation.validate_balanced_parenthesis",
    "سقل_فورماتير_فاليداتيون_فاليدات_سيميكولون": "sql_formatter.validation.validate_semicolon",
    "سقل_فورماتير_فاليداتيون_فاليدات_كاس_وهين": "sql_formatter.validation.validate_case_when",
    "سقل_فورماتير_فورمات_ملف_فورمات_سقل_فيليس": "sql_formatter.format_file.format_sql_files",
    "سقل_فورماتير_فورمات_ملف_فورمات_سقل_فيليس_كلي": "sql_formatter.format_file.format_sql_files_cli",
    "سقل_فورماتير_فورمات_ملف_فورمات_سقل_كوماندس": "sql_formatter.format_file.format_sql_commands",
    "سقل_فورماتير_فورمات_ملف_فورمات_سقل_ملف": "sql_formatter.format_file.format_sql_file",
    "سقل_فورماتير_كور_أضف_سيميكولون": "sql_formatter.core.add_semicolon",
    "سقل_فورماتير_كور_أضف_وهيتيسباسيس_كويري": "sql_formatter.core.add_whitespaces_query",
    "سقل_فورماتير_كور_احذف_ورونج_نهاية_فاصلة": "sql_formatter.core.remove_wrong_end_comma",
    "سقل_فورماتير_كور_بريفورمات_ستاتيمينتس": "sql_formatter.core.preformat_statements",
    "سقل_فورماتير_كور_ريفورمات_تو_لونج_سطر": "sql_formatter.core.reformat_too_long_line",
    "سقل_فورماتير_كور_فورمات_اربط": "sql_formatter.core.format_join",
    "سقل_فورماتير_كور_فورمات_ستاتيمينت_سطر": "sql_formatter.core.format_statement_line",
    "سقل_فورماتير_كور_فورمات_ستاتيمينتس": "sql_formatter.core.format_statements",
    "سقل_فورماتير_كور_فورمات_سقل": "sql_formatter.core.format_sql",
    "سقل_فورماتير_كور_فورمات_سيليكت": "sql_formatter.core.format_select",
    "سقل_فورماتير_كور_فورمات_سيمبل_سقل": "sql_formatter.core.format_simple_sql",
    "سقل_فورماتير_كور_فورمات_عند": "sql_formatter.core.format_on",
    "سقل_فورماتير_كور_فورمات_فروم": "sql_formatter.core.format_from",
    "سقل_فورماتير_كور_فورمات_قسّم_حسب": "sql_formatter.core.format_partition_by",
    "سقل_فورماتير_كور_فورمات_كاس_وهين": "sql_formatter.core.format_case_when",
    "سقل_فورماتير_كور_فورمات_مولتيلين_كومينتس": "sql_formatter.core.format_multiline_comments",
    "سقل_فورماتير_كور_فورمات_وهير": "sql_formatter.core.format_where",
    "سقل_فورماتير_كور_كلين_كويري": "sql_formatter.core.clean_query",
    "سقل_فورماتير_كور_لويركاس_كويري": "sql_formatter.core.lowercase_query",
    "سقل_فورماتير_وتيلس_أضف_نيولين_يندينتاتيون": "sql_formatter.utils.add_newline_indentation",
    "سقل_فورماتير_وتيلس_أضف_وهيتيسباسيس_بعد_فاصلة": "sql_formatter.utils.add_whitespaces_after_comma",
    "سقل_فورماتير_وتيلس_أضف_وهيتيسباسيس_بيتوين_سيمبولس": "sql_formatter.utils.add_whitespaces_between_symbols",
    "سقل_فورماتير_وتيلس_احذف_ريدوندانت_وهيتيسباسيس": "sql_formatter.utils.remove_redundant_whitespaces",
    "سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_بارينثيسيس": "sql_formatter.utils.remove_whitespaces_parenthesis",
    "سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_كومينتس": "sql_formatter.utils.remove_whitespaces_comments",
    "سقل_فورماتير_وتيلس_احذف_وهيتيسباسيس_نيولين": "sql_formatter.utils.remove_whitespaces_newline",
    "سقل_فورماتير_وتيلس_اسيجن_كومينت": "sql_formatter.utils.assign_comment",
    "سقل_فورماتير_وتيلس_اسيرت_اند_برينت": "sql_formatter.utils.assert_and_print",
    "سقل_فورماتير_وتيلس_تشيك_سقل_كويري": "sql_formatter.utils.check_sql_query",
    "سقل_فورماتير_وتيلس_تشيك_سكيب_ماركير": "sql_formatter.utils.check_skip_marker",
    "سقل_فورماتير_وتيلس_جد_سطر_رقم": "sql_formatter.utils.find_line_number",
    "سقل_فورماتير_وتيلس_ديسيميلاريتي": "sql_formatter.utils.disimilarity",
    "سقل_فورماتير_وتيلس_ريبلاك_نيولين_تشارس": "sql_formatter.utils.replace_newline_chars",
    "سقل_فورماتير_وتيلس_سوب_ين_سقل": "sql_formatter.utils.sub_in_sql",
    "سقل_فورماتير_وتيلس_عدد_أسطر": "sql_formatter.utils.count_lines",
    "سقل_فورماتير_وتيلس_فورمات_سوبكويري": "sql_formatter.utils.format_subquery",
    "سقل_فورماتير_وتيلس_قسّم_ابلي_كونكات": "sql_formatter.utils.split_apply_concat",
    "سقل_فورماتير_وتيلس_قسّم_حسب_سيميكولون": "sql_formatter.utils.split_by_semicolon",
    "سقل_فورماتير_وتيلس_قسّم_كومينت": "sql_formatter.utils.split_comment",
    "سقل_فورماتير_وتيلس_قسّم_كومينت_كوت": "sql_formatter.utils.split_comment_quote",
    "سقل_فورماتير_وتيلس_قسّم_كويري": "sql_formatter.utils.split_query",
    "سقل_فورماتير_وتيلس_كومبريس_ديكتس": "sql_formatter.utils.compress_dicts",
    "سقل_فورماتير_وتيلس_مارك_سي_كومينتس": "sql_formatter.utils.mark_ci_comments",
    "سقل_فورماتير_وتيلس_مارك_كومينتس": "sql_formatter.utils.mark_comments",
    "سقل_فورماتير_وتيلس_يدينتيفي_إنشاء_تابل_عرض": "sql_formatter.utils.identify_create_table_view",
    "سقل_فورماتير_وتيلس_يدينتيفي_نهاية_من_فيلدس": "sql_formatter.utils.identify_end_of_fields",
    "سقل_فورماتير_وتيلس_يدينتيفي_ين_سقل": "sql_formatter.utils.identify_in_sql",
    "سقل_فورماتير_وتيلس_يكستراكت_اوتير_سوبكويري": "sql_formatter.utils.extract_outer_subquery",
}

SQL_FORMATTER_CONSTS = {
}

IMPORT_MODULES = ['sql_formatter', 'sql_formatter.core', 'sql_formatter.format_file', 'sql_formatter.utils', 'sql_formatter.validation']
IMPORT_CHECK = r"(?<![\w.])(?:sql_formatter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQL_FORMATTER_HELP = [
    "# sql_formatter - مكتبة sql_formatter للغة APL",
]

_SQL_FORMATTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sql_formatter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQL_FORMATTER_CONSTS:
        return SQL_FORMATTER_CONSTS[word]
    if word in SQL_FORMATTER_FUNCS:
        return SQL_FORMATTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQL_FORMATTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQL_FORMATTER_TOKEN.sub(_sql_formatter_replace, text)
