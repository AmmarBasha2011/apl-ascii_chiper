"""مولّد تلقائياً — مكتبة ascii_chiper لـ APL.

مكتبة ascii_chiper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ascii_chiper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASCII_CHIPER_FUNCS = {
    "اسي_تشيبير_تشيبير_تشيبير": "ascii_chiper.chiper.Chiper",
    "اسي_تشيبير_تشيبير_تشيبير_بينولتيمات_OF_KEY": "ascii_chiper.chiper.Chiper.PENULTIMATE_OF_KEY",
    "اسي_تشيبير_تشيبير_تشيبير_تشيك_ينبوتس_أنواع": "ascii_chiper.chiper.Chiper.check_inputs_types",
    "اسي_تشيبير_تشيبير_تشيبير_ديكريبت": "ascii_chiper.chiper.Chiper.decrypt",
    "اسي_تشيبير_تشيبير_تشيبير_فورمات_ستيب_بارامس": "ascii_chiper.chiper.Chiper.format_step_params",
    "اسي_تشيبير_تشيبير_تشيبير_ميدل_OF_KEY": "ascii_chiper.chiper.Chiper.MIDDLE_OF_KEY",
    "اسي_تشيبير_تشيبير_تشيبير_ينكريبت": "ascii_chiper.chiper.Chiper.encrypt",
    "اسي_تشيبير_تشيبير_تشيبير_ينكريبت_فروم_موديل": "ascii_chiper.chiper.Chiper.encrypt_from_model",
    "اسي_تشيبير_تشيبير_تشيبير_ينيتياليز": "ascii_chiper.chiper.Chiper.initialize",
    "اسي_تشيبير_مفتاح_جينيراتور_مفتاح_جينيراتور": "ascii_chiper.key_generator.KeyGenerator",
    "اسي_تشيبير_مفتاح_جينيراتور_مفتاح_جينيراتور_إنشاء_مفتاح": "ascii_chiper.key_generator.KeyGenerator.create_key",
    "اسي_تشيبير_مفتاح_جينيراتور_مفتاح_جينيراتور_جينيرات_سيد": "ascii_chiper.key_generator.KeyGenerator.generate_seed",
    "اسي_تشيبير_موديلس_ديكريبتيون_موديل": "ascii_chiper.models.DecryptionModel",
    "اسي_تشيبير_موديلس_ديكريبتيون_موديل_فروم_ينكريبتيون_موديل": "ascii_chiper.models.DecryptionModel.from_encryption_model",
    "اسي_تشيبير_موديلس_ينكريبتيون_موديل": "ascii_chiper.models.EncryptionModel",
    "اسي_تشيبير_موديلس_ينكريبتيون_موديل_فروم_ديكريبتيون_موديل": "ascii_chiper.models.EncryptionModel.from_decryption_model",
    "اسي_تشيبير_هيلبيرس_جينيراتور_هيلبير": "ascii_chiper.helpers.GeneratorHelper",
    "اسي_تشيبير_هيلبيرس_جينيراتور_هيلبير_جينيرات_سيد": "ascii_chiper.helpers.GeneratorHelper.generate_seed",
    "اسي_تشيبير_هيلبيرس_جينيراتور_هيلبير_صحيح_32": "ascii_chiper.helpers.GeneratorHelper.int32",
    "اسي_تشيبير_وتيلس_أساس_64_إلى_اسي": "ascii_chiper.utils.base64_to_ascii",
    "اسي_تشيبير_وتيلس_اسي_إلى_أساس_64": "ascii_chiper.utils.ascii_to_base64",
    "اسي_تشيبير_وتيلس_اسي_إلى_نص": "ascii_chiper.utils.ascii_to_string",
    "اسي_تشيبير_وتيلس_اعكس": "ascii_chiper.utils.reverse",
    "اسي_تشيبير_وتيلس_تشابك": "ascii_chiper.utils.interleave",
    "اسي_تشيبير_وتيلس_تشابك_مفتاح": "ascii_chiper.utils.interleave_key",
    "اسي_تشيبير_وتيلس_دوّر": "ascii_chiper.utils.rotate",
    "اسي_تشيبير_وتيلس_دينتيرليف": "ascii_chiper.utils.deinterleave",
    "اسي_تشيبير_وتيلس_دينتيرليف_مفتاح": "ascii_chiper.utils.deinterleave_key",
    "اسي_تشيبير_وتيلس_ريفيرت_كلين_ينبوت": "ascii_chiper.utils.revert_clean_input",
    "اسي_تشيبير_وتيلس_سواب": "ascii_chiper.utils.swap",
    "اسي_تشيبير_وتيلس_سواب_باك": "ascii_chiper.utils.swap_back",
    "اسي_تشيبير_وتيلس_سيركولار_شيفت": "ascii_chiper.utils.circular_shift",
    "اسي_تشيبير_وتيلس_كسور_أساس": "ascii_chiper.utils.xor_base",
    "اسي_تشيبير_وتيلس_كسور_أضف": "ascii_chiper.utils.xor_add",
    "اسي_تشيبير_وتيلس_كسور_شيفت": "ascii_chiper.utils.xor_shift",
    "اسي_تشيبير_وتيلس_كسور_وناد": "ascii_chiper.utils.xor_unadd",
    "اسي_تشيبير_وتيلس_كسور_ونشيفت": "ascii_chiper.utils.xor_unshift",
    "اسي_تشيبير_وتيلس_كلين_ينبوت": "ascii_chiper.utils.clean_input",
    "اسي_تشيبير_وتيلس_نص_إلى_اسي": "ascii_chiper.utils.string_to_ascii",
    "اسي_تشيبير_وتيلس_ونروتات": "ascii_chiper.utils.unrotate",
    "اسي_تشيبير_وتيلس_ونشيفت": "ascii_chiper.utils.unshift",
    "اسي_تشيبير_وتيلس_ونكسور_أساس": "ascii_chiper.utils.unxor_base",
    "اسي_تشيبير_يكسيبتيونس_اسي_تشيبير_استثناء": "ascii_chiper.exceptions.AsciiChiperException",
    "اسي_تشيبير_يكسيبتيونس_ديكريبتيون_استثناء": "ascii_chiper.exceptions.DecryptionException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_أساس_استثناء": "ascii_chiper.exceptions.InvalidBaseException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_بدء_فهرس_استثناء": "ascii_chiper.exceptions.InvalidStartIndexException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_سيد_ينبوت_استثناء": "ascii_chiper.exceptions.InvalidSeedInputException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_مفتاح_استثناء": "ascii_chiper.exceptions.InvalidKeyException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_مفتاح_طول_استثناء": "ascii_chiper.exceptions.InvalidKeyLengthException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_مفتاح_ينبوت_استثناء": "ascii_chiper.exceptions.InvalidKeyInputException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_موديل_استثناء": "ascii_chiper.exceptions.InvalidModelException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_نمط_استثناء": "ascii_chiper.exceptions.InvalidModeException",
    "اسي_تشيبير_يكسيبتيونس_ينفاليد_نهاية_فهرس_استثناء": "ascii_chiper.exceptions.InvalidEndIndexException",
    "اسي_تشيبير_يكسيبتيونس_ينكريبتيون_استثناء": "ascii_chiper.exceptions.EncryptionException",
}

ASCII_CHIPER_CONSTS = {
}

IMPORT_MODULES = ['ascii_chiper', 'ascii_chiper.chiper', 'ascii_chiper.exceptions', 'ascii_chiper.helpers', 'ascii_chiper.key_generator', 'ascii_chiper.models', 'ascii_chiper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ascii_chiper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASCII_CHIPER_HELP = [
    "# ascii_chiper - مكتبة ascii_chiper للغة APL",
]

_ASCII_CHIPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ascii_chiper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASCII_CHIPER_CONSTS:
        return ASCII_CHIPER_CONSTS[word]
    if word in ASCII_CHIPER_FUNCS:
        return ASCII_CHIPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASCII_CHIPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASCII_CHIPER_TOKEN.sub(_ascii_chiper_replace, text)
