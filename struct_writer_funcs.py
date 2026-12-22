"""مولّد تلقائياً — مكتبة struct_writer لـ APL.

مكتبة struct_writer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية struct_writer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRUCT_WRITER_FUNCS = {
    "باي_موجة_ثالثة_افتراضي_تيمبلات_روست_افتراضي_تيمبلات": "struct_writer.default_template_rust.default_template",
    "باي_موجة_ثالثة_افتراضي_تيمبلات_سكالا_افتراضي_تيمبلات": "struct_writer.default_template_scala.default_template",
    "باي_موجة_ثالثة_افتراضي_تيمبلات_ك_افتراضي_تيمبلات": "struct_writer.default_template_c.default_template",
    "باي_موجة_ثالثة_تيمبلاتينج_تيمبلات": "struct_writer.templating.Template",
    "باي_موجة_ثالثة_تيمبلاتينج_تيمبلات_ريندير": "struct_writer.templating.Template.render",
    "باي_موجة_ثالثة_تيمبلاتينج_تيمبلات_ساف_ريندير": "struct_writer.templating.Template.safe_render",
    "باي_موجة_ثالثة_تيمبلاتينج_ميرج": "struct_writer.templating.merge",
    "باي_موجة_ثالثة_تيمبلاتينج_ناميد_صف_فروم_قاموس": "struct_writer.templating.named_tuple_from_dict",
    "باي_موجة_ثالثة_جينيرات_ستروكتوريد_كود_حمّل_ماركوب_ملف": "struct_writer.generate_structured_code.load_markup_file",
    "باي_موجة_ثالثة_ديفينيتيونس_بارس_فيليد": "struct_writer.definitions.ParseFailed",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد": "struct_writer.definitions.BitField",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_إلى_قاموس": "struct_writer.definitions.BitField.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_اس_بيت_فيلد": "struct_writer.definitions.BitField.as_bit_field",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_فروم_ناميد_قاموس": "struct_writer.definitions.BitField.from_named_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_ميمبير": "struct_writer.definitions.BitFieldMember",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_ميمبير_إلى_قاموس": "struct_writer.definitions.BitFieldMember.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_ميمبير_ريسيرفيد": "struct_writer.definitions.BitFieldMember.reserved",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_ميمبير_فروم_بارتيال_قاموس": "struct_writer.definitions.BitFieldMember.from_partial_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_بيت_فيلد_ميمبير_فروم_قاموس": "struct_writer.definitions.BitFieldMember.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع": "struct_writer.definitions.Group",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع_إلى_قاموس": "struct_writer.definitions.Group.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع_اس_جمّع": "struct_writer.definitions.Group.as_group",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع_فروم_ديفينيتيونس": "struct_writer.definitions.Group.from_definitions",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع_ميمبير": "struct_writer.definitions.GroupMember",
    "باي_موجة_ثالثة_ديفينيتيونس_جمّع_ميمبير_فروم_ناميد_قاموس": "struct_writer.definitions.GroupMember.from_named_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_حجم_ميسماتش": "struct_writer.definitions.SizeMismatch",
    "باي_موجة_ثالثة_ديفينيتيونس_ديفينيد_نوع": "struct_writer.definitions.DefinedType",
    "باي_موجة_ثالثة_ديفينيتيونس_ديفينيد_نوع_إلى_قاموس": "struct_writer.definitions.DefinedType.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ديفينيد_نوع_اس_بيت_فيلد": "struct_writer.definitions.DefinedType.as_bit_field",
    "باي_موجة_ثالثة_ديفينيتيونس_ديفينيد_نوع_اس_جمّع": "struct_writer.definitions.DefinedType.as_group",
    "باي_موجة_ثالثة_ديفينيتيونس_ديفينيد_نوع_اس_ستروكتور": "struct_writer.definitions.DefinedType.as_structure",
    "باي_موجة_ثالثة_ديفينيتيونس_ريكويريد_فيلد_ميسينج": "struct_writer.definitions.RequiredFieldMissing",
    "باي_موجة_ثالثة_ديفينيتيونس_ريكويريد_فيلد_ميسينج_فروم_مفتاح_خطأ": "struct_writer.definitions.RequiredFieldMissing.from_key_error",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور": "struct_writer.definitions.Structure",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_إلى_قاموس": "struct_writer.definitions.Structure.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_اس_ستروكتور": "struct_writer.definitions.Structure.as_structure",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_فروم_قاموس": "struct_writer.definitions.Structure.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_فروم_ناميد_قاموس": "struct_writer.definitions.Structure.from_named_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_ميمبير": "struct_writer.definitions.StructureMember",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_ميمبير_إلى_قاموس": "struct_writer.definitions.StructureMember.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ستروكتور_ميمبير_فروم_قاموس": "struct_writer.definitions.StructureMember.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ملف_ديسكريبتيون": "struct_writer.definitions.FileDescription",
    "باي_موجة_ثالثة_ديفينيتيونس_ملف_ديسكريبتيون_فروم_قاموس": "struct_writer.definitions.FileDescription.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ملف_ديسكريبتيون_يمبتي": "struct_writer.definitions.FileDescription.empty",
    "باي_موجة_ثالثة_ديفينيتيونس_نوع_ديفينيتيونس": "struct_writer.definitions.TypeDefinitions",
    "باي_موجة_ثالثة_ديفينيتيونس_نوع_ديفينيتيونس_فروم_قاموس": "struct_writer.definitions.TypeDefinitions.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينفاليد_نوع": "struct_writer.definitions.InvalidType",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوم_قيمة": "struct_writer.definitions.EnumValue",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوم_قيمة_إلى_قاموس": "struct_writer.definitions.EnumValue.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوم_قيمة_فروم_بارتيال_قاموس": "struct_writer.definitions.EnumValue.from_partial_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوم_قيمة_فروم_قاموس": "struct_writer.definitions.EnumValue.from_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوميراتيون": "struct_writer.definitions.Enumeration",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوميراتيون_إلى_قاموس": "struct_writer.definitions.Enumeration.to_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوميراتيون_فروم_ناميد_قاموس": "struct_writer.definitions.Enumeration.from_named_dict",
    "باي_موجة_ثالثة_ديفينيتيونس_ينوميراتيون_ينوم_بيتس": "struct_writer.definitions.Enumeration.enum_bits",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_بيت_فيلد": "struct_writer.render_rust.render_bit_field",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_بيت_فيلد_ديسيرياليزاتيون": "struct_writer.render_rust.render_bit_field_deserialization",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_بيت_فيلد_سيرياليزاتيون": "struct_writer.render_rust.render_bit_field_serialization",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_بيت_فيلد_ميمبير": "struct_writer.render_rust.render_bit_field_member",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_بيت_فيلد_ميمبيرس": "struct_writer.render_rust.render_bit_field_members",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_جمّع": "struct_writer.render_rust.render_group",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ديفينيتيون": "struct_writer.render_rust.render_definition",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ديفينيتيونس": "struct_writer.render_rust.render_definitions",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ستروكتور": "struct_writer.render_rust.render_structure",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ستروكتور_ديسيرياليزاتيون": "struct_writer.render_rust.render_structure_deserialization",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ستروكتور_سيرياليزاتيون": "struct_writer.render_rust.render_structure_serialization",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ستروكتور_ميمبير": "struct_writer.render_rust.render_structure_member",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ستروكتور_ميمبيرس": "struct_writer.render_rust.render_structure_members",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ملف": "struct_writer.render_rust.render_file",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ينوم": "struct_writer.render_rust.render_enum",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ينوم_قيم": "struct_writer.render_rust.render_enum_values",
    "باي_موجة_ثالثة_ريندير_روست_ريندير_ينوم_قيمة": "struct_writer.render_rust.render_enum_value",
    "باي_موجة_ثالثة_ريندير_روست_ينوم_ريبر_نوع": "struct_writer.render_rust.enum_repr_type",
    "باي_موجة_ثالثة_ريندير_روست_ينوم_مطابقات": "struct_writer.render_rust.enum_matches",
    "باي_موجة_ثالثة_ريندير_روست_ينوم_هل_سيجنيد": "struct_writer.render_rust.enum_is_signed",
    "باي_موجة_ثالثة_ريندير_سكالا_جد_كومون_فيلدس": "struct_writer.render_scala.find_common_fields",
    "باي_موجة_ثالثة_ريندير_سكالا_ديكود_استدعاء_فور_ميمبير": "struct_writer.render_scala.decode_call_for_member",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_بيت_فيلد": "struct_writer.render_scala.render_bit_field",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_جمّع": "struct_writer.render_scala.render_group",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ديفينيتيون": "struct_writer.render_scala.render_definition",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ديفينيتيونس": "struct_writer.render_scala.render_definitions",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ستروكتور": "struct_writer.render_scala.render_structure",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ستروكتور_ويث_جمّع": "struct_writer.render_scala.render_structure_with_group",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ملف": "struct_writer.render_scala.render_file",
    "باي_موجة_ثالثة_ريندير_سكالا_ريندير_ينوم": "struct_writer.render_scala.render_enum",
    "باي_موجة_ثالثة_ريندير_سكالا_سكالا_نوع_فور_ميمبير": "struct_writer.render_scala.scala_type_for_member",
    "باي_موجة_ثالثة_ريندير_سكالا_فورمات_لارج_صحيح": "struct_writer.render_scala.format_large_int",
    "باي_موجة_ثالثة_ريندير_سكالا_يسكاب_سكالا_كيورد": "struct_writer.render_scala.escape_scala_keyword",
    "باي_موجة_ثالثة_ريندير_سكالا_يكستراكت_باكاج_فروم_مسار": "struct_writer.render_scala.extract_package_from_path",
    "باي_موجة_ثالثة_ريندير_سكالا_ينكود_استدعاء_فور_ميمبير": "struct_writer.render_scala.encode_call_for_member",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_بيت_فيلد": "struct_writer.render_c.render_bit_field",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_بيت_فيلد_ريسيرف": "struct_writer.render_c.render_bit_field_reserve",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_بيت_فيلد_ميمبير": "struct_writer.render_c.render_bit_field_member",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_بيت_فيلد_ميمبيرس": "struct_writer.render_c.render_bit_field_members",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_جمّع": "struct_writer.render_c.render_group",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ديفينيتيون": "struct_writer.render_c.render_definition",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ديفينيتيونس": "struct_writer.render_c.render_definitions",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ستروكتور": "struct_writer.render_c.render_structure",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ستروكتور_اتحاد": "struct_writer.render_c.render_structure_union",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ستروكتور_ميمبير": "struct_writer.render_c.render_structure_member",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ستروكتور_ميمبيرس": "struct_writer.render_c.render_structure_members",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ملف": "struct_writer.render_c.render_file",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ينوم": "struct_writer.render_c.render_enum",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ينوم_قيم": "struct_writer.render_c.render_enum_values",
    "باي_موجة_ثالثة_ريندير_ك_ريندير_ينوم_قيمة": "struct_writer.render_c.render_enum_value",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_بايتات": "struct_writer.struct_parse.struct_parse.parse_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_بريميتيف": "struct_writer.struct_parse.struct_parse.parse_primitive",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_بيت_فيلد": "struct_writer.struct_parse.struct_parse.parse_bit_field",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_جمّع": "struct_writer.struct_parse.struct_parse.parse_group",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_ستروكت": "struct_writer.struct_parse.struct_parse.parse_struct",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بارس_ينوم": "struct_writer.struct_parse.struct_parse.parse_enum",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بايتات_إلى_نص": "struct_writer.struct_parse.struct_parse.bytes_to_str",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بريميتيف_إلى_بايتات": "struct_writer.struct_parse.struct_parse.primitive_to_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_بيت_فيلد_ينتو_بايتات": "struct_writer.struct_parse.struct_parse.bit_field_into_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_جمّع_ينتو_بايتات": "struct_writer.struct_parse.struct_parse.group_into_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_ستروكتور_ينتو_بايتات": "struct_writer.struct_parse.struct_parse.structure_into_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_كومبليت_بيت_فيلد_ميمبير": "struct_writer.struct_parse.struct_parse.complete_bit_field_member",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_كومبليت_ينومس": "struct_writer.struct_parse.struct_parse.complete_enums",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_وارن_ديبريكاتيد_وفسيت": "struct_writer.struct_parse.struct_parse.warn_deprecated_offset",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_يليمينت_ينتو_بايتات": "struct_writer.struct_parse.struct_parse.element_into_bytes",
    "باي_موجة_ثالثة_ستروكت_بارس_ستروكت_بارس_ينوم_ينتو_بايتات": "struct_writer.struct_parse.struct_parse.enum_into_bytes",
}

STRUCT_WRITER_CONSTS = {
    "باي_موجة_ثالثة_ريندير_سكالا_BITS_16": "struct_writer.render_scala.BITS_16",
    "باي_موجة_ثالثة_ريندير_سكالا_BITS_32": "struct_writer.render_scala.BITS_32",
    "باي_موجة_ثالثة_ريندير_سكالا_BITS_64": "struct_writer.render_scala.BITS_64",
    "باي_موجة_ثالثة_ريندير_سكالا_BITS_8": "struct_writer.render_scala.BITS_8",
    "باي_موجة_ثالثة_ريندير_سكالا_BYTES_1": "struct_writer.render_scala.BYTES_1",
    "باي_موجة_ثالثة_ريندير_سكالا_BYTES_2": "struct_writer.render_scala.BYTES_2",
    "باي_موجة_ثالثة_ريندير_سكالا_BYTES_4": "struct_writer.render_scala.BYTES_4",
    "باي_موجة_ثالثة_ريندير_سكالا_INT_MAX_VALUE": "struct_writer.render_scala.INT_MAX_VALUE",
    "باي_موجة_ثالثة_ريندير_سكالا_INT_MIN_VALUE": "struct_writer.render_scala.INT_MIN_VALUE",
    "باي_موجة_ثالثة_ريندير_سكالا_SRC_MAIN_SCALA_LEN": "struct_writer.render_scala.SRC_MAIN_SCALA_LEN",
    "باي_موجة_ثالثة_ريندير_سكالا_وينت32_MAX": "struct_writer.render_scala.UINT32_MAX",
    "باي_موجة_ثالثة_ريندير_سكالا_وينت32_وفيرفلو": "struct_writer.render_scala.UINT32_OVERFLOW",
}

IMPORT_MODULES = ['struct_writer', 'struct_writer.default_template_c', 'struct_writer.default_template_rust', 'struct_writer.default_template_scala', 'struct_writer.definitions', 'struct_writer.generate_structured_code', 'struct_writer.render_c', 'struct_writer.render_rust', 'struct_writer.render_scala', 'struct_writer.struct_parse.struct_parse', 'struct_writer.templating']
IMPORT_CHECK = r"(?<![\w.])(?:struct_writer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRUCT_WRITER_HELP = [
    "# struct_writer - مكتبة struct_writer للغة APL",
]

_STRUCT_WRITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _struct_writer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRUCT_WRITER_CONSTS:
        return STRUCT_WRITER_CONSTS[word]
    if word in STRUCT_WRITER_FUNCS:
        return STRUCT_WRITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRUCT_WRITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRUCT_WRITER_TOKEN.sub(_struct_writer_replace, text)
