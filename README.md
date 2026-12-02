# مكتبة funcy للغة APL

أدوات وظيفية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `funcy`.

## التثبيت

```
عمار مكتبة تحميل funcy
```

أو من داخل مشروعك:

```apl
استورد funcy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `funcy`، فلازم تكون متسطبة:

```
pip install funcy
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 192، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فانسي_أنواع_يسا` | `funcy.types.isa` | دالة |
| `فانسي_بريميتيفيس_ديك` | `funcy.primitives.dec` | دالة |
| `فانسي_بريميتيفيس_نوتنون` | `funcy.primitives.notnone` | دالة |
| `فانسي_بريميتيفيس_ود` | `funcy.primitives.odd` | دالة |
| `فانسي_بريميتيفيس_يسنون` | `funcy.primitives.isnone` | دالة |
| `فانسي_بريميتيفيس_يفين` | `funcy.primitives.even` | دالة |
| `فانسي_بريميتيفيس_يمبتي_نوع` | `funcy.primitives.EmptyType` | دالة |
| `فانسي_بريميتيفيس_ينك` | `funcy.primitives.inc` | دالة |
| `فانسي_تري_تري_ليفيس` | `funcy.tree.tree_leaves` | دالة |
| `فانسي_تري_تري_نوديس` | `funcy.tree.tree_nodes` | دالة |
| `فانسي_تري_لتري_ليفيس` | `funcy.tree.ltree_leaves` | دالة |
| `فانسي_تري_لتري_نوديس` | `funcy.tree.ltree_nodes` | دالة |
| `فانسي_ديبوج_برينت_تكرار_دوراتيونس` | `funcy.debug.print_iter_durations` | دالة |
| `فانسي_ديبوج_برينت_كالس` | `funcy.debug.print_calls` | دالة |
| `فانسي_ديبوج_برينت_يكسيتس` | `funcy.debug.print_exits` | دالة |
| `فانسي_ديبوج_برينت_ينتيرس` | `funcy.debug.print_enters` | دالة |
| `فانسي_ديبوج_تاب` | `funcy.debug.tap` | دالة |
| `فانسي_ديبوج_سجل_تكرار_دوراتيونس` | `funcy.debug.log_iter_durations` | دالة |
| `فانسي_ديبوج_سجل_دوراتيونس` | `funcy.debug.log_durations` | دالة |
| `فانسي_ديبوج_سجل_كالس` | `funcy.debug.log_calls` | دالة |
| `فانسي_ديبوج_سجل_يرورس` | `funcy.debug.log_errors` | دالة |
| `فانسي_ديبوج_سجل_يكسيتس` | `funcy.debug.log_exits` | دالة |
| `فانسي_ديبوج_سجل_ينتيرس` | `funcy.debug.log_enters` | دالة |
| `فانسي_ديبوج_سمارت_ريبر` | `funcy.debug.smart_repr` | دالة |
| `فانسي_ديبوج_سيجناتور_ريبر` | `funcy.debug.signature_repr` | دالة |
| `فانسي_ديبوج_فورمات_وقت` | `funcy.debug.format_time` | دالة |
| `فانسي_ديبوج_لابيليد_كونتيكست_مزخرف` | `funcy.debug.LabeledContextDecorator` | دالة |
| `فانسي_ديبوج_لابيليد_كونتيكست_مزخرف_مزخرف` | `funcy.debug.LabeledContextDecorator.decorator` | دالة |
| `فانسي_ديكوراتورس_ارجيتير` | `funcy.decorators.arggetter` | دالة |
| `فانسي_ديكوراتورس_استدعاء` | `funcy.decorators.Call` | دالة |
| `فانسي_ديكوراتورس_جلب_ارجناميس` | `funcy.decorators.get_argnames` | دالة |
| `فانسي_ديكوراتورس_حدّث_غلاف` | `funcy.decorators.update_wrapper` | دالة |
| `فانسي_ديكوراتورس_ماك_مزخرف` | `funcy.decorators.make_decorator` | دالة |
| `فانسي_ديكوراتورس_مزخرف` | `funcy.decorators.decorator` | دالة |
| `فانسي_ديكوراتورس_يغلف` | `funcy.decorators.wraps` | دالة |
| `فانسي_ديكوراتورس_يملك_1_بوس_اند_كونلي` | `funcy.decorators.has_1pos_and_kwonly` | دالة |
| `فانسي_ديكوراتورس_يملك_سينجل_ارج` | `funcy.decorators.has_single_arg` | دالة |
| `فانسي_سترينجس_ري_تكرار` | `funcy.strings.re_iter` | دالة |
| `فانسي_سترينجس_ري_تيست` | `funcy.strings.re_test` | دالة |
| `فانسي_سترينجس_ري_تيستير` | `funcy.strings.re_tester` | دالة |
| `فانسي_سترينجس_ري_جد` | `funcy.strings.re_find` | دالة |
| `فانسي_سترينجس_ري_فيندير` | `funcy.strings.re_finder` | دالة |
| `فانسي_سترينجس_ري_كل` | `funcy.strings.re_all` | دالة |
| `فانسي_سترينجس_كوت_بريفيكس` | `funcy.strings.cut_prefix` | دالة |
| `فانسي_سترينجس_كوت_سوفيكس` | `funcy.strings.cut_suffix` | دالة |
| `فانسي_سترينجس_نص_اربط` | `funcy.strings.str_join` | دالة |
| `فانسي_سيقس_آخر` | `funcy.seqs.last` | دالة |
| `فانسي_سيقس_أسقط` | `funcy.seqs.drop` | دالة |
| `فانسي_سيقس_أسقط_طالما` | `funcy.seqs.dropwhile` | دالة |
| `فانسي_سيقس_أول` | `funcy.seqs.first` | دالة |
| `فانسي_سيقس_احذف` | `funcy.seqs.remove` | دالة |
| `فانسي_سيقس_الترتيب` | `funcy.seqs.nth` | دالة |
| `فانسي_سيقس_بوتلاست` | `funcy.seqs.butlast` | دالة |
| `فانسي_سيقس_بيرويس` | `funcy.seqs.pairwise` | دالة |
| `فانسي_سيقس_تشابك` | `funcy.seqs.interleave` | دالة |
| `فانسي_سيقس_تشونكس` | `funcy.seqs.chunks` | دالة |
| `فانسي_سيقس_ثانية` | `funcy.seqs.second` | دالة |
| `فانسي_سيقس_جمّع_حسب` | `funcy.seqs.group_by` | دالة |
| `فانسي_سيقس_جمّع_حسب_مفاتيح` | `funcy.seqs.group_by_keys` | دالة |
| `فانسي_سيقس_جمّع_قيم` | `funcy.seqs.group_values` | دالة |
| `فانسي_سيقس_خذ` | `funcy.seqs.take` | دالة |
| `فانسي_سيقس_خذ_طالما` | `funcy.seqs.takewhile` | دالة |
| `فانسي_سيقس_ريبيتيدلي` | `funcy.seqs.repeatedly` | دالة |
| `فانسي_سيقس_ريدوكتيونس` | `funcy.seqs.reductions` | دالة |
| `فانسي_سيقس_ريست` | `funcy.seqs.rest` | دالة |
| `فانسي_سيقس_سطّح` | `funcy.seqs.flatten` | دالة |
| `فانسي_سيقس_سومس` | `funcy.seqs.sums` | دالة |
| `فانسي_سيقس_صفّي` | `funcy.seqs.filter` | دالة |
| `فانسي_سيقس_طبّق` | `funcy.seqs.map` | دالة |
| `فانسي_سيقس_طول_تكرار` | `funcy.seqs.ilen` | دالة |
| `فانسي_سيقس_عدد_حسب` | `funcy.seqs.count_by` | دالة |
| `فانسي_سيقس_عدد_ريبس` | `funcy.seqs.count_reps` | دالة |
| `فانسي_سيقس_قسّم` | `funcy.seqs.partition` | دالة |
| `فانسي_سيقس_قسّم_2` | `funcy.seqs.split` | دالة |
| `فانسي_سيقس_قسّم_حسب` | `funcy.seqs.partition_by` | دالة |
| `فانسي_سيقس_قسّم_حسب_2` | `funcy.seqs.split_by` | دالة |
| `فانسي_سيقس_قسّم_عند` | `funcy.seqs.split_at` | دالة |
| `فانسي_سيقس_كرر` | `funcy.seqs.iterate` | دالة |
| `فانسي_سيقس_كيب` | `funcy.seqs.keep` | دالة |
| `فانسي_سيقس_لبارتيتيون` | `funcy.seqs.lpartition` | دالة |
| `فانسي_سيقس_لبارتيتيون_حسب` | `funcy.seqs.lpartition_by` | دالة |
| `فانسي_سيقس_لتشونكس` | `funcy.seqs.lchunks` | دالة |
| `فانسي_سيقس_لديستينكت` | `funcy.seqs.ldistinct` | دالة |
| `فانسي_سيقس_لريدوكتيونس` | `funcy.seqs.lreductions` | دالة |
| `فانسي_سيقس_لريموف` | `funcy.seqs.lremove` | دالة |
| `فانسي_سيقس_لزيب` | `funcy.seqs.lzip` | دالة |
| `فانسي_سيقس_لسبليت` | `funcy.seqs.lsplit` | دالة |
| `فانسي_سيقس_لسبليت_حسب` | `funcy.seqs.lsplit_by` | دالة |
| `فانسي_سيقس_لسبليت_عند` | `funcy.seqs.lsplit_at` | دالة |
| `فانسي_سيقس_لسومس` | `funcy.seqs.lsums` | دالة |
| `فانسي_سيقس_لفلاتين` | `funcy.seqs.lflatten` | دالة |
| `فانسي_سيقس_لفيلتير` | `funcy.seqs.lfilter` | دالة |
| `فانسي_سيقس_لكات` | `funcy.seqs.lcat` | دالة |
| `فانسي_سيقس_لكونكات` | `funcy.seqs.lconcat` | دالة |
| `فانسي_سيقس_لكيب` | `funcy.seqs.lkeep` | دالة |
| `فانسي_سيقس_لماب` | `funcy.seqs.lmap` | دالة |
| `فانسي_سيقس_لمابكات` | `funcy.seqs.lmapcat` | دالة |
| `فانسي_سيقس_لويثاوت` | `funcy.seqs.lwithout` | دالة |
| `فانسي_سيقس_مابكات` | `funcy.seqs.mapcat` | دالة |
| `فانسي_سيقس_مميز` | `funcy.seqs.distinct` | دالة |
| `فانسي_سيقس_ويث_التالي` | `funcy.seqs.with_next` | دالة |
| `فانسي_سيقس_ويث_بريف` | `funcy.seqs.with_prev` | دالة |
| `فانسي_سيقس_ويثاوت` | `funcy.seqs.without` | دالة |
| `فانسي_سيقس_ينتيربوس` | `funcy.seqs.interpose` | دالة |
| `فانسي_فلو_إعادة_محاولة` | `funcy.flow.retry` | دالة |
| `فانسي_فلو_بوست_بروسيسينج` | `funcy.flow.post_processing` | دالة |
| `فانسي_فلو_ثروتل` | `funcy.flow.throttle` | دالة |
| `فانسي_فلو_جوينينج` | `funcy.flow.joining` | دالة |
| `فانسي_فلو_حد_خطأ_معدل` | `funcy.flow.limit_error_rate` | دالة |
| `فانسي_فلو_خطأ_معدل_يكسيديد` | `funcy.flow.ErrorRateExceeded` | دالة |
| `فانسي_فلو_ريريس` | `funcy.flow.reraise` | دالة |
| `فانسي_فلو_ريسير` | `funcy.flow.raiser` | دالة |
| `فانسي_فلو_سيلينت` | `funcy.flow.silent` | دالة |
| `فانسي_فلو_فالباك` | `funcy.flow.fallback` | دالة |
| `فانسي_فلو_وراب_ويث` | `funcy.flow.wrap_with` | دالة |
| `فانسي_فلو_ونك_بير` | `funcy.flow.once_per` | دالة |
| `فانسي_فلو_ونك_بير_ارجس` | `funcy.flow.once_per_args` | دالة |
| `فانسي_فلو_يجنور` | `funcy.flow.ignore` | دالة |
| `فانسي_فونكس_اوتوكوري` | `funcy.funcs.autocurry` | دالة |
| `فانسي_فونكس_جوكست` | `funcy.funcs.juxt` | دالة |
| `فانسي_فونكس_ربارتيال` | `funcy.funcs.rpartial` | دالة |
| `فانسي_فونكس_ركوري` | `funcy.funcs.rcurry` | دالة |
| `فانسي_فونكس_ركومبوس` | `funcy.funcs.rcompose` | دالة |
| `فانسي_فونكس_فونك_بارتيال` | `funcy.funcs.func_partial` | دالة |
| `فانسي_فونكس_كالير` | `funcy.funcs.caller` | دالة |
| `فانسي_فونكس_كوري` | `funcy.funcs.curry` | دالة |
| `فانسي_فونكس_كومبليمينت` | `funcy.funcs.complement` | دالة |
| `فانسي_فونكس_كومبوس` | `funcy.funcs.compose` | دالة |
| `فانسي_فونكس_كونستانتلي` | `funcy.funcs.constantly` | دالة |
| `فانسي_فونكس_لجوكست` | `funcy.funcs.ljuxt` | دالة |
| `فانسي_فونكس_يدينتيتي` | `funcy.funcs.identity` | دالة |
| `فانسي_فونكس_يفي` | `funcy.funcs.iffy` | دالة |
| `فانسي_فونكماكيرس_ماك_بريد` | `funcy.funcmakers.make_pred` | دالة |
| `فانسي_فونكماكيرس_ماك_فونك` | `funcy.funcmakers.make_func` | دالة |
| `فانسي_فونكولس_أي_فن` | `funcy.funcolls.any_fn` | دالة |
| `فانسي_فونكولس_سوم_فن` | `funcy.funcolls.some_fn` | دالة |
| `فانسي_فونكولس_كل_فن` | `funcy.funcolls.all_fn` | دالة |
| `فانسي_فونكولس_لاشيء_فن` | `funcy.funcolls.none_fn` | دالة |
| `فانسي_فونكولس_واحد_فن` | `funcy.funcolls.one_fn` | دالة |
| `فانسي_كالك_ذاكرة_مؤقتة` | `funcy.calc.cache` | دالة |
| `فانسي_كالك_ذاكرة_مؤقتة_ميموري` | `funcy.calc.CacheMemory` | دالة |
| `فانسي_كالك_ذاكرة_مؤقتة_ميموري_امسح` | `funcy.calc.CacheMemory.clear` | دالة |
| `فانسي_كالك_ذاكرة_مؤقتة_ميموري_انتهاء` | `funcy.calc.CacheMemory.expire` | دالة |
| `فانسي_كالك_سكيب_ميموري` | `funcy.calc.SkipMemory` | دالة |
| `فانسي_كالك_ميمويز` | `funcy.calc.memoize` | دالة |
| `فانسي_كالك_يملك_ارج_أنواع` | `funcy.calc.has_arg_types` | دالة |
| `فانسي_كولس_أي` | `funcy.colls.any` | دالة |
| `فانسي_كولس_اربط` | `funcy.colls.join` | دالة |
| `فانسي_كولس_اربط_ويث` | `funcy.colls.join_with` | دالة |
| `فانسي_كولس_اضمم_ديكتس` | `funcy.colls.zip_dicts` | دالة |
| `فانسي_كولس_اضمم_قيم` | `funcy.colls.zip_values` | دالة |
| `فانسي_كولس_بروجيكت` | `funcy.colls.project` | دالة |
| `فانسي_كولس_بلوك` | `funcy.colls.pluck` | دالة |
| `فانسي_كولس_بلوك_اتر` | `funcy.colls.pluck_attr` | دالة |
| `فانسي_كولس_جلب_لاكس` | `funcy.colls.get_lax` | دالة |
| `فانسي_كولس_جلب_ين` | `funcy.colls.get_in` | دالة |
| `فانسي_كولس_حدّث_ين` | `funcy.colls.update_in` | دالة |
| `فانسي_كولس_ديل_ين` | `funcy.colls.del_in` | دالة |
| `فانسي_كولس_زيبديكت` | `funcy.colls.zipdict` | دالة |
| `فانسي_كولس_سوم` | `funcy.colls.some` | دالة |
| `فانسي_كولس_سيليكت` | `funcy.colls.select` | دالة |
| `فانسي_كولس_سيليكت_قيم` | `funcy.colls.select_values` | دالة |
| `فانسي_كولس_سيليكت_مفاتيح` | `funcy.colls.select_keys` | دالة |
| `فانسي_كولس_ضبط_ين` | `funcy.colls.set_in` | دالة |
| `فانسي_كولس_فليب` | `funcy.colls.flip` | دالة |
| `فانسي_كولس_قسّم_مفاتيح` | `funcy.colls.split_keys` | دالة |
| `فانسي_كولس_كل` | `funcy.colls.all` | دالة |
| `فانسي_كولس_كومباكت` | `funcy.colls.compact` | دالة |
| `فانسي_كولس_لاشيء` | `funcy.colls.none` | دالة |
| `فانسي_كولس_لبلوك` | `funcy.colls.lpluck` | دالة |
| `فانسي_كولس_لبلوك_اتر` | `funcy.colls.lpluck_attr` | دالة |
| `فانسي_كولس_لوهير` | `funcy.colls.lwhere` | دالة |
| `فانسي_كولس_لينفوك` | `funcy.colls.linvoke` | دالة |
| `فانسي_كولس_ميرج` | `funcy.colls.merge` | دالة |
| `فانسي_كولس_ميرج_ويث` | `funcy.colls.merge_with` | دالة |
| `فانسي_كولس_واحد` | `funcy.colls.one` | دالة |
| `فانسي_كولس_والك` | `funcy.colls.walk` | دالة |
| `فانسي_كولس_والك_قيم` | `funcy.colls.walk_values` | دالة |
| `فانسي_كولس_والك_مفاتيح` | `funcy.colls.walk_keys` | دالة |
| `فانسي_كولس_وميت` | `funcy.colls.omit` | دالة |
| `فانسي_كولس_وهير` | `funcy.colls.where` | دالة |
| `فانسي_كولس_يتيرفالويس` | `funcy.colls.itervalues` | دالة |
| `فانسي_كولس_يتيريتيمس` | `funcy.colls.iteritems` | دالة |
| `فانسي_كولس_يس_مميز` | `funcy.colls.is_distinct` | دالة |
| `فانسي_كولس_يمبتي` | `funcy.colls.empty` | دالة |
| `فانسي_كولس_يملك_مسار` | `funcy.colls.has_path` | دالة |
| `فانسي_كولس_ينفوك` | `funcy.colls.invoke` | دالة |
| `فانسي_وبجيكتس_كسول_وبجيكت` | `funcy.objects.LazyObject` | دالة |
| `فانسي_وبجيكتس_مخزّن_بروبيرتي` | `funcy.objects.cached_property` | دالة |
| `فانسي_وبجيكتس_مخزّن_ريدونلي` | `funcy.objects.cached_readonly` | دالة |
| `فانسي_وبجيكتس_مونكي` | `funcy.objects.monkey` | دالة |
| `فانسي_وبجيكتس_وراب_بروب` | `funcy.objects.wrap_prop` | دالة |
| `فانسي_ديبوج_REPR_LEN` | `funcy.debug.REPR_LEN` | ثابت |
