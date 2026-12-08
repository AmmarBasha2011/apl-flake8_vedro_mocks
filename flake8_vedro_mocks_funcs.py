"""مولّد تلقائياً — مكتبة flake8_vedro_mocks لـ APL.

مكتبة flake8_vedro_mocks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_vedro_mocks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_VEDRO_MOCKS_FUNCS = {
    "فلاك_8_فيدرو_موكس_إعداد_إعداد": "flake8_vedro_mocks.config.Config",
    "فلاك_8_فيدرو_موكس_إعداد_افتراضي_إعداد": "flake8_vedro_mocks.config.DefaultConfig",
    "فلاك_8_فيدرو_موكس_بلوجينس_بلوجين_ويث_فيلينام": "flake8_vedro_mocks.plugins.PluginWithFilename",
    "فلاك_8_فيدرو_موكس_بلوجينس_بلوجين_ويث_فيلينام_شغّل": "flake8_vedro_mocks.plugins.PluginWithFilename.run",
    "فلاك_8_فيدرو_موكس_بلوجينس_فيدرو_موكس_بلوجين": "flake8_vedro_mocks.plugins.VedroMocksPlugin",
    "فلاك_8_فيدرو_موكس_بلوجينس_فيدرو_موكس_بلوجين_أضف_خيارات": "flake8_vedro_mocks.plugins.VedroMocksPlugin.add_options",
    "فلاك_8_فيدرو_موكس_بلوجينس_فيدرو_موكس_بلوجين_بارس_خيارات_إلى_إعداد": "flake8_vedro_mocks.plugins.VedroMocksPlugin.parse_options_to_config",
    "فلاك_8_فيدرو_موكس_فيسيتورس_ستيبس_تشيكيرس_موك_اسيرت_تشيكير_موك_اسيرت_تشيكير": "flake8_vedro_mocks.visitors.steps_checkers.mock_assert_checker.MockAssertChecker",
    "فلاك_8_فيدرو_موكس_فيسيتورس_ستيبس_تشيكيرس_موك_اسيرت_تشيكير_موك_اسيرت_تشيكير_تشيك_ستيبس": "flake8_vedro_mocks.visitors.steps_checkers.mock_assert_checker.MockAssertChecker.check_steps",
    "فلاك_8_فيدرو_موكس_فيسيتورس_سيناريو_فيسيتور_سيناريو_فيسيتور": "flake8_vedro_mocks.visitors.scenario_visitor.ScenarioVisitor",
    "فلاك_8_فيدرو_موكس_فيسيتورس_سيناريو_فيسيتور_سيناريو_فيسيتور_ديريجيستير_كل": "flake8_vedro_mocks.visitors.scenario_visitor.ScenarioVisitor.deregister_all",
    "فلاك_8_فيدرو_موكس_فيسيتورس_سيناريو_فيسيتور_سيناريو_فيسيتور_ريجيستير_ستيبس_تشيكير": "flake8_vedro_mocks.visitors.scenario_visitor.ScenarioVisitor.register_steps_checker",
    "فلاك_8_فيدرو_موكس_فيسيتورس_سيناريو_فيسيتور_سيناريو_فيسيتور_فيسيت_كلاس_ديف": "flake8_vedro_mocks.visitors.scenario_visitor.ScenarioVisitor.visit_ClassDef",
    "فلاك_8_فيدرو_موكس_فيسيتورس_سيناريو_فيسيتور_كونتيكست": "flake8_vedro_mocks.visitors.scenario_visitor.Context",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_ستيب_تشيكير_ستيبس_تشيكير": "flake8_vedro_mocks.abstract_checkers.step_checker.StepsChecker",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_ستيب_تشيكير_ستيبس_تشيكير_تشيك_ستيبس": "flake8_vedro_mocks.abstract_checkers.step_checker.StepsChecker.check_steps",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_سيناريو_هيلبير_سيناريو_هيلبير": "flake8_vedro_mocks.abstract_checkers.scenario_helper.ScenarioHelper",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_سيناريو_هيلبير_سيناريو_هيلبير_جلب_اسيرتيون_ستيبس": "flake8_vedro_mocks.abstract_checkers.scenario_helper.ScenarioHelper.get_assertion_steps",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_سيناريو_هيلبير_سيناريو_هيلبير_جلب_كل_ستيبس": "flake8_vedro_mocks.abstract_checkers.scenario_helper.ScenarioHelper.get_all_steps",
    "فلاك_8_فيدرو_موكس_مجرد_تشيكيرس_سيناريو_هيلبير_سيناريو_هيلبير_جلب_وهين_ستيبس": "flake8_vedro_mocks.abstract_checkers.scenario_helper.ScenarioHelper.get_when_steps",
    "فلاك_8_فيدرو_موكس_هيلبيرس_جلب_نوديس_فروم_فونكتيونس_جلب_اسيرت_ستاتيمينتس_فروم_فونكتيونس": "flake8_vedro_mocks.helpers.get_nodes_from_functions.get_assert_statements_from_functions",
    "فلاك_8_فيدرو_موكس_هيلبيرس_جلب_نوديس_فروم_فونكتيونس_جلب_موك_كونتيكست_ماناجيرس_فروم_فونكتيون": "flake8_vedro_mocks.helpers.get_nodes_from_functions.get_mock_context_managers_from_function",
    "فلاك_8_فيدرو_موكس_هيلبيرس_جلب_نوديس_فروم_فونكتيونس_جلب_نوديس_فروم_فونكتيون_حسب_نوع": "flake8_vedro_mocks.helpers.get_nodes_from_functions.get_nodes_from_function_by_type",
    "فلاك_8_فيدرو_موكس_هيلبيرس_سيلف_اتريبوت_اسيرتيونس_هل_سيلف_اتريبوت": "flake8_vedro_mocks.helpers.self_attribute_assertions.is_self_attribute",
    "فلاك_8_فيدرو_موكس_هيلبيرس_سيلف_اتريبوت_اسيرتيونس_هل_سيلف_اتريبوت_اسيرتيد": "flake8_vedro_mocks.helpers.self_attribute_assertions.is_self_attribute_asserted",
    "فلاك_8_فيدرو_موكس_هيلبيرس_كونتيكست_ماناجير_ويث_بوسيتيون_كتكس_ماناجير_ويث_بوسيتيون": "flake8_vedro_mocks.helpers.context_manager_with_position.CtxManagerWithPosition",
    "فلاك_8_فيدرو_موكس_هيلبيرس_موك_اسيرتيونس_هل_موك_كونتيكست_ماناجير": "flake8_vedro_mocks.helpers.mock_assertions.is_mock_context_manager",
    "فلاك_8_فيدرو_موكس_يرورس_يرورس_موك_استدعاء_نتيجة_نوت_اسيرتيد": "flake8_vedro_mocks.errors.errors.MockCallResultNotAsserted",
    "فلاك_8_فيدرو_موكس_يرورس_يرورس_موك_استدعاء_نتيجة_نوت_سافيد_اس_سيلف_اتريبوت": "flake8_vedro_mocks.errors.errors.MockCallResultNotSavedAsSelfAttribute",
}

FLAKE8_VEDRO_MOCKS_CONSTS = {
}

IMPORT_MODULES = ['flake8_vedro_mocks', 'flake8_vedro_mocks.abstract_checkers.scenario_helper', 'flake8_vedro_mocks.abstract_checkers.step_checker', 'flake8_vedro_mocks.config', 'flake8_vedro_mocks.errors.errors', 'flake8_vedro_mocks.helpers.context_manager_with_position', 'flake8_vedro_mocks.helpers.get_nodes_from_functions', 'flake8_vedro_mocks.helpers.mock_assertions', 'flake8_vedro_mocks.helpers.self_attribute_assertions', 'flake8_vedro_mocks.plugins', 'flake8_vedro_mocks.visitors.scenario_visitor', 'flake8_vedro_mocks.visitors.steps_checkers.mock_assert_checker']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_vedro_mocks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_VEDRO_MOCKS_HELP = [
    "# flake8_vedro_mocks - مكتبة flake8_vedro_mocks للغة APL",
]

_FLAKE8_VEDRO_MOCKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_vedro_mocks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_VEDRO_MOCKS_CONSTS:
        return FLAKE8_VEDRO_MOCKS_CONSTS[word]
    if word in FLAKE8_VEDRO_MOCKS_FUNCS:
        return FLAKE8_VEDRO_MOCKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_VEDRO_MOCKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_VEDRO_MOCKS_TOKEN.sub(_flake8_vedro_mocks_replace, text)
