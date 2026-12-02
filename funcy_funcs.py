"""مولّد تلقائياً — مكتبة funcy لـ APL.

أدوات وظيفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية funcy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUNCY_FUNCS = {
    "فانسي_أنواع_يسا": "funcy.types.isa",
    "فانسي_بريميتيفيس_ديك": "funcy.primitives.dec",
    "فانسي_بريميتيفيس_نوتنون": "funcy.primitives.notnone",
    "فانسي_بريميتيفيس_ود": "funcy.primitives.odd",
    "فانسي_بريميتيفيس_يسنون": "funcy.primitives.isnone",
    "فانسي_بريميتيفيس_يفين": "funcy.primitives.even",
    "فانسي_بريميتيفيس_يمبتي_نوع": "funcy.primitives.EmptyType",
    "فانسي_بريميتيفيس_ينك": "funcy.primitives.inc",
    "فانسي_تري_تري_ليفيس": "funcy.tree.tree_leaves",
    "فانسي_تري_تري_نوديس": "funcy.tree.tree_nodes",
    "فانسي_تري_لتري_ليفيس": "funcy.tree.ltree_leaves",
    "فانسي_تري_لتري_نوديس": "funcy.tree.ltree_nodes",
    "فانسي_ديبوج_برينت_تكرار_دوراتيونس": "funcy.debug.print_iter_durations",
    "فانسي_ديبوج_برينت_كالس": "funcy.debug.print_calls",
    "فانسي_ديبوج_برينت_يكسيتس": "funcy.debug.print_exits",
    "فانسي_ديبوج_برينت_ينتيرس": "funcy.debug.print_enters",
    "فانسي_ديبوج_تاب": "funcy.debug.tap",
    "فانسي_ديبوج_سجل_تكرار_دوراتيونس": "funcy.debug.log_iter_durations",
    "فانسي_ديبوج_سجل_دوراتيونس": "funcy.debug.log_durations",
    "فانسي_ديبوج_سجل_كالس": "funcy.debug.log_calls",
    "فانسي_ديبوج_سجل_يرورس": "funcy.debug.log_errors",
    "فانسي_ديبوج_سجل_يكسيتس": "funcy.debug.log_exits",
    "فانسي_ديبوج_سجل_ينتيرس": "funcy.debug.log_enters",
    "فانسي_ديبوج_سمارت_ريبر": "funcy.debug.smart_repr",
    "فانسي_ديبوج_سيجناتور_ريبر": "funcy.debug.signature_repr",
    "فانسي_ديبوج_فورمات_وقت": "funcy.debug.format_time",
    "فانسي_ديبوج_لابيليد_كونتيكست_مزخرف": "funcy.debug.LabeledContextDecorator",
    "فانسي_ديبوج_لابيليد_كونتيكست_مزخرف_مزخرف": "funcy.debug.LabeledContextDecorator.decorator",
    "فانسي_ديكوراتورس_ارجيتير": "funcy.decorators.arggetter",
    "فانسي_ديكوراتورس_استدعاء": "funcy.decorators.Call",
    "فانسي_ديكوراتورس_جلب_ارجناميس": "funcy.decorators.get_argnames",
    "فانسي_ديكوراتورس_حدّث_غلاف": "funcy.decorators.update_wrapper",
    "فانسي_ديكوراتورس_ماك_مزخرف": "funcy.decorators.make_decorator",
    "فانسي_ديكوراتورس_مزخرف": "funcy.decorators.decorator",
    "فانسي_ديكوراتورس_يغلف": "funcy.decorators.wraps",
    "فانسي_ديكوراتورس_يملك_1_بوس_اند_كونلي": "funcy.decorators.has_1pos_and_kwonly",
    "فانسي_ديكوراتورس_يملك_سينجل_ارج": "funcy.decorators.has_single_arg",
    "فانسي_سترينجس_ري_تكرار": "funcy.strings.re_iter",
    "فانسي_سترينجس_ري_تيست": "funcy.strings.re_test",
    "فانسي_سترينجس_ري_تيستير": "funcy.strings.re_tester",
    "فانسي_سترينجس_ري_جد": "funcy.strings.re_find",
    "فانسي_سترينجس_ري_فيندير": "funcy.strings.re_finder",
    "فانسي_سترينجس_ري_كل": "funcy.strings.re_all",
    "فانسي_سترينجس_كوت_بريفيكس": "funcy.strings.cut_prefix",
    "فانسي_سترينجس_كوت_سوفيكس": "funcy.strings.cut_suffix",
    "فانسي_سترينجس_نص_اربط": "funcy.strings.str_join",
    "فانسي_سيقس_آخر": "funcy.seqs.last",
    "فانسي_سيقس_أسقط": "funcy.seqs.drop",
    "فانسي_سيقس_أسقط_طالما": "funcy.seqs.dropwhile",
    "فانسي_سيقس_أول": "funcy.seqs.first",
    "فانسي_سيقس_احذف": "funcy.seqs.remove",
    "فانسي_سيقس_الترتيب": "funcy.seqs.nth",
    "فانسي_سيقس_بوتلاست": "funcy.seqs.butlast",
    "فانسي_سيقس_بيرويس": "funcy.seqs.pairwise",
    "فانسي_سيقس_تشابك": "funcy.seqs.interleave",
    "فانسي_سيقس_تشونكس": "funcy.seqs.chunks",
    "فانسي_سيقس_ثانية": "funcy.seqs.second",
    "فانسي_سيقس_جمّع_حسب": "funcy.seqs.group_by",
    "فانسي_سيقس_جمّع_حسب_مفاتيح": "funcy.seqs.group_by_keys",
    "فانسي_سيقس_جمّع_قيم": "funcy.seqs.group_values",
    "فانسي_سيقس_خذ": "funcy.seqs.take",
    "فانسي_سيقس_خذ_طالما": "funcy.seqs.takewhile",
    "فانسي_سيقس_ريبيتيدلي": "funcy.seqs.repeatedly",
    "فانسي_سيقس_ريدوكتيونس": "funcy.seqs.reductions",
    "فانسي_سيقس_ريست": "funcy.seqs.rest",
    "فانسي_سيقس_سطّح": "funcy.seqs.flatten",
    "فانسي_سيقس_سومس": "funcy.seqs.sums",
    "فانسي_سيقس_صفّي": "funcy.seqs.filter",
    "فانسي_سيقس_طبّق": "funcy.seqs.map",
    "فانسي_سيقس_طول_تكرار": "funcy.seqs.ilen",
    "فانسي_سيقس_عدد_حسب": "funcy.seqs.count_by",
    "فانسي_سيقس_عدد_ريبس": "funcy.seqs.count_reps",
    "فانسي_سيقس_قسّم": "funcy.seqs.partition",
    "فانسي_سيقس_قسّم_2": "funcy.seqs.split",
    "فانسي_سيقس_قسّم_حسب": "funcy.seqs.partition_by",
    "فانسي_سيقس_قسّم_حسب_2": "funcy.seqs.split_by",
    "فانسي_سيقس_قسّم_عند": "funcy.seqs.split_at",
    "فانسي_سيقس_كرر": "funcy.seqs.iterate",
    "فانسي_سيقس_كيب": "funcy.seqs.keep",
    "فانسي_سيقس_لبارتيتيون": "funcy.seqs.lpartition",
    "فانسي_سيقس_لبارتيتيون_حسب": "funcy.seqs.lpartition_by",
    "فانسي_سيقس_لتشونكس": "funcy.seqs.lchunks",
    "فانسي_سيقس_لديستينكت": "funcy.seqs.ldistinct",
    "فانسي_سيقس_لريدوكتيونس": "funcy.seqs.lreductions",
    "فانسي_سيقس_لريموف": "funcy.seqs.lremove",
    "فانسي_سيقس_لزيب": "funcy.seqs.lzip",
    "فانسي_سيقس_لسبليت": "funcy.seqs.lsplit",
    "فانسي_سيقس_لسبليت_حسب": "funcy.seqs.lsplit_by",
    "فانسي_سيقس_لسبليت_عند": "funcy.seqs.lsplit_at",
    "فانسي_سيقس_لسومس": "funcy.seqs.lsums",
    "فانسي_سيقس_لفلاتين": "funcy.seqs.lflatten",
    "فانسي_سيقس_لفيلتير": "funcy.seqs.lfilter",
    "فانسي_سيقس_لكات": "funcy.seqs.lcat",
    "فانسي_سيقس_لكونكات": "funcy.seqs.lconcat",
    "فانسي_سيقس_لكيب": "funcy.seqs.lkeep",
    "فانسي_سيقس_لماب": "funcy.seqs.lmap",
    "فانسي_سيقس_لمابكات": "funcy.seqs.lmapcat",
    "فانسي_سيقس_لويثاوت": "funcy.seqs.lwithout",
    "فانسي_سيقس_مابكات": "funcy.seqs.mapcat",
    "فانسي_سيقس_مميز": "funcy.seqs.distinct",
    "فانسي_سيقس_ويث_التالي": "funcy.seqs.with_next",
    "فانسي_سيقس_ويث_بريف": "funcy.seqs.with_prev",
    "فانسي_سيقس_ويثاوت": "funcy.seqs.without",
    "فانسي_سيقس_ينتيربوس": "funcy.seqs.interpose",
    "فانسي_فلو_إعادة_محاولة": "funcy.flow.retry",
    "فانسي_فلو_بوست_بروسيسينج": "funcy.flow.post_processing",
    "فانسي_فلو_ثروتل": "funcy.flow.throttle",
    "فانسي_فلو_جوينينج": "funcy.flow.joining",
    "فانسي_فلو_حد_خطأ_معدل": "funcy.flow.limit_error_rate",
    "فانسي_فلو_خطأ_معدل_يكسيديد": "funcy.flow.ErrorRateExceeded",
    "فانسي_فلو_ريريس": "funcy.flow.reraise",
    "فانسي_فلو_ريسير": "funcy.flow.raiser",
    "فانسي_فلو_سيلينت": "funcy.flow.silent",
    "فانسي_فلو_فالباك": "funcy.flow.fallback",
    "فانسي_فلو_وراب_ويث": "funcy.flow.wrap_with",
    "فانسي_فلو_ونك_بير": "funcy.flow.once_per",
    "فانسي_فلو_ونك_بير_ارجس": "funcy.flow.once_per_args",
    "فانسي_فلو_يجنور": "funcy.flow.ignore",
    "فانسي_فونكس_اوتوكوري": "funcy.funcs.autocurry",
    "فانسي_فونكس_جوكست": "funcy.funcs.juxt",
    "فانسي_فونكس_ربارتيال": "funcy.funcs.rpartial",
    "فانسي_فونكس_ركوري": "funcy.funcs.rcurry",
    "فانسي_فونكس_ركومبوس": "funcy.funcs.rcompose",
    "فانسي_فونكس_فونك_بارتيال": "funcy.funcs.func_partial",
    "فانسي_فونكس_كالير": "funcy.funcs.caller",
    "فانسي_فونكس_كوري": "funcy.funcs.curry",
    "فانسي_فونكس_كومبليمينت": "funcy.funcs.complement",
    "فانسي_فونكس_كومبوس": "funcy.funcs.compose",
    "فانسي_فونكس_كونستانتلي": "funcy.funcs.constantly",
    "فانسي_فونكس_لجوكست": "funcy.funcs.ljuxt",
    "فانسي_فونكس_يدينتيتي": "funcy.funcs.identity",
    "فانسي_فونكس_يفي": "funcy.funcs.iffy",
    "فانسي_فونكماكيرس_ماك_بريد": "funcy.funcmakers.make_pred",
    "فانسي_فونكماكيرس_ماك_فونك": "funcy.funcmakers.make_func",
    "فانسي_فونكولس_أي_فن": "funcy.funcolls.any_fn",
    "فانسي_فونكولس_سوم_فن": "funcy.funcolls.some_fn",
    "فانسي_فونكولس_كل_فن": "funcy.funcolls.all_fn",
    "فانسي_فونكولس_لاشيء_فن": "funcy.funcolls.none_fn",
    "فانسي_فونكولس_واحد_فن": "funcy.funcolls.one_fn",
    "فانسي_كالك_ذاكرة_مؤقتة": "funcy.calc.cache",
    "فانسي_كالك_ذاكرة_مؤقتة_ميموري": "funcy.calc.CacheMemory",
    "فانسي_كالك_ذاكرة_مؤقتة_ميموري_امسح": "funcy.calc.CacheMemory.clear",
    "فانسي_كالك_ذاكرة_مؤقتة_ميموري_انتهاء": "funcy.calc.CacheMemory.expire",
    "فانسي_كالك_سكيب_ميموري": "funcy.calc.SkipMemory",
    "فانسي_كالك_ميمويز": "funcy.calc.memoize",
    "فانسي_كالك_يملك_ارج_أنواع": "funcy.calc.has_arg_types",
    "فانسي_كولس_أي": "funcy.colls.any",
    "فانسي_كولس_اربط": "funcy.colls.join",
    "فانسي_كولس_اربط_ويث": "funcy.colls.join_with",
    "فانسي_كولس_اضمم_ديكتس": "funcy.colls.zip_dicts",
    "فانسي_كولس_اضمم_قيم": "funcy.colls.zip_values",
    "فانسي_كولس_بروجيكت": "funcy.colls.project",
    "فانسي_كولس_بلوك": "funcy.colls.pluck",
    "فانسي_كولس_بلوك_اتر": "funcy.colls.pluck_attr",
    "فانسي_كولس_جلب_لاكس": "funcy.colls.get_lax",
    "فانسي_كولس_جلب_ين": "funcy.colls.get_in",
    "فانسي_كولس_حدّث_ين": "funcy.colls.update_in",
    "فانسي_كولس_ديل_ين": "funcy.colls.del_in",
    "فانسي_كولس_زيبديكت": "funcy.colls.zipdict",
    "فانسي_كولس_سوم": "funcy.colls.some",
    "فانسي_كولس_سيليكت": "funcy.colls.select",
    "فانسي_كولس_سيليكت_قيم": "funcy.colls.select_values",
    "فانسي_كولس_سيليكت_مفاتيح": "funcy.colls.select_keys",
    "فانسي_كولس_ضبط_ين": "funcy.colls.set_in",
    "فانسي_كولس_فليب": "funcy.colls.flip",
    "فانسي_كولس_قسّم_مفاتيح": "funcy.colls.split_keys",
    "فانسي_كولس_كل": "funcy.colls.all",
    "فانسي_كولس_كومباكت": "funcy.colls.compact",
    "فانسي_كولس_لاشيء": "funcy.colls.none",
    "فانسي_كولس_لبلوك": "funcy.colls.lpluck",
    "فانسي_كولس_لبلوك_اتر": "funcy.colls.lpluck_attr",
    "فانسي_كولس_لوهير": "funcy.colls.lwhere",
    "فانسي_كولس_لينفوك": "funcy.colls.linvoke",
    "فانسي_كولس_ميرج": "funcy.colls.merge",
    "فانسي_كولس_ميرج_ويث": "funcy.colls.merge_with",
    "فانسي_كولس_واحد": "funcy.colls.one",
    "فانسي_كولس_والك": "funcy.colls.walk",
    "فانسي_كولس_والك_قيم": "funcy.colls.walk_values",
    "فانسي_كولس_والك_مفاتيح": "funcy.colls.walk_keys",
    "فانسي_كولس_وميت": "funcy.colls.omit",
    "فانسي_كولس_وهير": "funcy.colls.where",
    "فانسي_كولس_يتيرفالويس": "funcy.colls.itervalues",
    "فانسي_كولس_يتيريتيمس": "funcy.colls.iteritems",
    "فانسي_كولس_يس_مميز": "funcy.colls.is_distinct",
    "فانسي_كولس_يمبتي": "funcy.colls.empty",
    "فانسي_كولس_يملك_مسار": "funcy.colls.has_path",
    "فانسي_كولس_ينفوك": "funcy.colls.invoke",
    "فانسي_وبجيكتس_كسول_وبجيكت": "funcy.objects.LazyObject",
    "فانسي_وبجيكتس_مخزّن_بروبيرتي": "funcy.objects.cached_property",
    "فانسي_وبجيكتس_مخزّن_ريدونلي": "funcy.objects.cached_readonly",
    "فانسي_وبجيكتس_مونكي": "funcy.objects.monkey",
    "فانسي_وبجيكتس_وراب_بروب": "funcy.objects.wrap_prop",
}

FUNCY_CONSTS = {
    "فانسي_ديبوج_REPR_LEN": "funcy.debug.REPR_LEN",
}

IMPORT_MODULES = ['funcy', 'funcy.calc', 'funcy.colls', 'funcy.debug', 'funcy.decorators', 'funcy.flow', 'funcy.funcmakers', 'funcy.funcolls', 'funcy.funcs', 'funcy.objects', 'funcy.primitives', 'funcy.seqs', 'funcy.strings', 'funcy.tree', 'funcy.types']
IMPORT_CHECK = r"(?<![\w.])(?:funcy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUNCY_HELP = [
    "# funcy - أدوات وظيفية",
]

_FUNCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _funcy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUNCY_CONSTS:
        return FUNCY_CONSTS[word]
    if word in FUNCY_FUNCS:
        return FUNCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUNCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUNCY_TOKEN.sub(_funcy_replace, text)
