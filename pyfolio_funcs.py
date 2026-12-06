"""مولّد تلقائياً — مكتبة pyfolio لـ APL.

مكتبة pyfolio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfolio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFOLIO_FUNCS = {
    "بيفوليو_بلوتينج_اكسيس_ستيل": "pyfolio.plotting.axes_style",
    "بيفوليو_بلوتينج_بلوت_أقصى_وسيط_بوسيتيون_كونسينتراتيون": "pyfolio.plotting.plot_max_median_position_concentration",
    "بيفوليو_بلوتينج_بلوت_انوال_ريتورنس": "pyfolio.plotting.plot_annual_returns",
    "بيفوليو_بلوتينج_بلوت_بروب_بروفيت_تراد": "pyfolio.plotting.plot_prob_profit_trade",
    "بيفوليو_بلوتينج_بلوت_بيرف_إحصاءات": "pyfolio.plotting.plot_perf_stats",
    "بيفوليو_بلوتينج_بلوت_تكسن_وقت_هيست": "pyfolio.plotting.plot_txn_time_hist",
    "بيفوليو_بلوتينج_بلوت_تورنوفير": "pyfolio.plotting.plot_turnover",
    "بيفوليو_بلوتينج_بلوت_جروس_ليفيراج": "pyfolio.plotting.plot_gross_leverage",
    "بيفوليو_بلوتينج_بلوت_دراودون_بيريودس": "pyfolio.plotting.plot_drawdown_periods",
    "بيفوليو_بلوتينج_بلوت_دراودون_ونديرواتير": "pyfolio.plotting.plot_drawdown_underwater",
    "بيفوليو_بلوتينج_بلوت_ديلي_تورنوفير_هيست": "pyfolio.plotting.plot_daily_turnover_hist",
    "بيفوليو_بلوتينج_بلوت_ديلي_فولوم": "pyfolio.plotting.plot_daily_volume",
    "بيفوليو_بلوتينج_بلوت_راوند_تريب_ليفيتيميس": "pyfolio.plotting.plot_round_trip_lifetimes",
    "بيفوليو_بلوتينج_بلوت_رولينج_بيتا": "pyfolio.plotting.plot_rolling_beta",
    "بيفوليو_بلوتينج_بلوت_رولينج_ريتورنس": "pyfolio.plotting.plot_rolling_returns",
    "بيفوليو_بلوتينج_بلوت_رولينج_شارب": "pyfolio.plotting.plot_rolling_sharpe",
    "بيفوليو_بلوتينج_بلوت_رولينج_فولاتيليتي": "pyfolio.plotting.plot_rolling_volatility",
    "بيفوليو_بلوتينج_بلوت_ريتورن_كوانتيليس": "pyfolio.plotting.plot_return_quantiles",
    "بيفوليو_بلوتينج_بلوت_ريتورنس": "pyfolio.plotting.plot_returns",
    "بيفوليو_بلوتينج_بلوت_سليباج_سويب": "pyfolio.plotting.plot_slippage_sweep",
    "بيفوليو_بلوتينج_بلوت_سليباج_سينسيتيفيتي": "pyfolio.plotting.plot_slippage_sensitivity",
    "بيفوليو_بلوتينج_بلوت_سيكتور_الوكاتيونس": "pyfolio.plotting.plot_sector_allocations",
    "بيفوليو_بلوتينج_بلوت_كاباسيتي_سويب": "pyfolio.plotting.plot_capacity_sweep",
    "بيفوليو_بلوتينج_بلوت_كونيس": "pyfolio.plotting.plot_cones",
    "بيفوليو_بلوتينج_بلوت_لونج_شورت_هولدينجس": "pyfolio.plotting.plot_long_short_holdings",
    "بيفوليو_بلوتينج_بلوت_مونثلي_ريتورنس_تيميسيريس": "pyfolio.plotting.plot_monthly_returns_timeseries",
    "بيفوليو_بلوتينج_بلوت_مونثلي_ريتورنس_ديست": "pyfolio.plotting.plot_monthly_returns_dist",
    "بيفوليو_بلوتينج_بلوت_مونثلي_ريتورنس_هيتماب": "pyfolio.plotting.plot_monthly_returns_heatmap",
    "بيفوليو_بلوتينج_بلوت_هولدينجس": "pyfolio.plotting.plot_holdings",
    "بيفوليو_بلوتينج_بلوت_يكسبوسوريس": "pyfolio.plotting.plot_exposures",
    "بيفوليو_بلوتينج_بلوتينج_كونتيكست": "pyfolio.plotting.plotting_context",
    "بيفوليو_بلوتينج_شو_اند_بلوت_توب_بوسيتيونس": "pyfolio.plotting.show_and_plot_top_positions",
    "بيفوليو_بلوتينج_شو_بروفيت_اتريبوتيون": "pyfolio.plotting.show_profit_attribution",
    "بيفوليو_بلوتينج_شو_بيرف_إحصاءات": "pyfolio.plotting.show_perf_stats",
    "بيفوليو_بلوتينج_شو_ورست_دراودون_بيريودس": "pyfolio.plotting.show_worst_drawdown_periods",
    "بيفوليو_بلوتينج_كوستوميز": "pyfolio.plotting.customize",
    "بيفوليو_بوس_جلب_أقصى_وسيط_بوسيتيون_كونسينتراتيون": "pyfolio.pos.get_max_median_position_concentration",
    "بيفوليو_بوس_جلب_بيرسينت_الوك": "pyfolio.pos.get_percent_alloc",
    "بيفوليو_بوس_جلب_توب_لونج_شورت_ابس": "pyfolio.pos.get_top_long_short_abs",
    "بيفوليو_بوس_جلب_سيكتور_يكسبوسوريس": "pyfolio.pos.get_sector_exposures",
    "بيفوليو_بوس_جلب_لونج_شورت_بوس": "pyfolio.pos.get_long_short_pos",
    "بيفوليو_بوس_يكستراكت_بوس": "pyfolio.pos.extract_pos",
    "بيفوليو_بيرف_اتريب_إنشاء_بيرف_اتريب_إحصاءات": "pyfolio.perf_attrib.create_perf_attrib_stats",
    "بيفوليو_بيرف_اتريب_بلوت_الفا_ريتورنس": "pyfolio.perf_attrib.plot_alpha_returns",
    "بيفوليو_بيرف_اتريب_بلوت_ريتورنس": "pyfolio.perf_attrib.plot_returns",
    "بيفوليو_بيرف_اتريب_بلوت_ريسك_يكسبوسوريس": "pyfolio.perf_attrib.plot_risk_exposures",
    "بيفوليو_بيرف_اتريب_بلوت_عامل_كونتريبوتيون_إلى_بيرف": "pyfolio.perf_attrib.plot_factor_contribution_to_perf",
    "بيفوليو_بيرف_اتريب_بيرف_اتريب": "pyfolio.perf_attrib.perf_attrib",
    "بيفوليو_بيرف_اتريب_شو_بيرف_اتريب_إحصاءات": "pyfolio.perf_attrib.show_perf_attrib_stats",
    "بيفوليو_بيرف_اتريب_كومبوت_يكسبوسوريس": "pyfolio.perf_attrib.compute_exposures",
    "بيفوليو_تكسن_ادجوست_ريتورنس_فور_سليباج": "pyfolio.txn.adjust_returns_for_slippage",
    "بيفوليو_تكسن_جلب_تكسن_فول": "pyfolio.txn.get_txn_vol",
    "بيفوليو_تكسن_جلب_تورنوفير": "pyfolio.txn.get_turnover",
    "بيفوليو_تكسن_طبّق_ترانساكتيون": "pyfolio.txn.map_transaction",
    "بيفوليو_تكسن_ماك_ترانساكتيون_فرام": "pyfolio.txn.make_transaction_frame",
    "بيفوليو_تيرس_إنشاء_بوسيتيون_تير_شيت": "pyfolio.tears.create_position_tear_sheet",
    "بيفوليو_تيرس_إنشاء_بيرف_اتريب_تير_شيت": "pyfolio.tears.create_perf_attrib_tear_sheet",
    "بيفوليو_تيرس_إنشاء_بيسيان_تير_شيت": "pyfolio.tears.create_bayesian_tear_sheet",
    "بيفوليو_تيرس_إنشاء_تكسن_تير_شيت": "pyfolio.tears.create_txn_tear_sheet",
    "بيفوليو_تيرس_إنشاء_راوند_تريب_تير_شيت": "pyfolio.tears.create_round_trip_tear_sheet",
    "بيفوليو_تيرس_إنشاء_ريتورنس_تير_شيت": "pyfolio.tears.create_returns_tear_sheet",
    "بيفوليو_تيرس_إنشاء_ريسك_تير_شيت": "pyfolio.tears.create_risk_tear_sheet",
    "بيفوليو_تيرس_إنشاء_سيمبل_تير_شيت": "pyfolio.tears.create_simple_tear_sheet",
    "بيفوليو_تيرس_إنشاء_فول_تير_شيت": "pyfolio.tears.create_full_tear_sheet",
    "بيفوليو_تيرس_إنشاء_كاباسيتي_تير_شيت": "pyfolio.tears.create_capacity_tear_sheet",
    "بيفوليو_تيرس_إنشاء_ينتيريستينج_تيميس_تير_شيت": "pyfolio.tears.create_interesting_times_tear_sheet",
    "بيفوليو_تيرس_تيمير": "pyfolio.tears.timer",
    "بيفوليو_تيميسيريس_أقصى_دراودون": "pyfolio.timeseries.max_drawdown",
    "بيفوليو_تيميسيريس_اجريجات_ريتورنس": "pyfolio.timeseries.aggregate_returns",
    "بيفوليو_تيميسيريس_الفا": "pyfolio.timeseries.alpha",
    "بيفوليو_تيميسيريس_الفا_بيتا": "pyfolio.timeseries.alpha_beta",
    "بيفوليو_تيميسيريس_انوال_ريتورن": "pyfolio.timeseries.annual_return",
    "بيفوليو_تيميسيريس_انوال_فولاتيليتي": "pyfolio.timeseries.annual_volatility",
    "بيفوليو_تيميسيريس_بيتا": "pyfolio.timeseries.beta",
    "بيفوليو_تيميسيريس_بيرف_إحصاءات": "pyfolio.timeseries.perf_stats",
    "بيفوليو_تيميسيريس_بيرف_إحصاءات_بوتستراب": "pyfolio.timeseries.perf_stats_bootstrap",
    "بيفوليو_تيميسيريس_جروس_ليف": "pyfolio.timeseries.gross_lev",
    "بيفوليو_تيميسيريس_جلب_أقصى_دراودون": "pyfolio.timeseries.get_max_drawdown",
    "بيفوليو_تيميسيريس_جلب_أقصى_دراودون_ونديرواتير": "pyfolio.timeseries.get_max_drawdown_underwater",
    "بيفوليو_تيميسيريس_جلب_توب_دراودونس": "pyfolio.timeseries.get_top_drawdowns",
    "بيفوليو_تيميسيريس_جين_دراودون_تابل": "pyfolio.timeseries.gen_drawdown_table",
    "بيفوليو_تيميسيريس_دونسيد_ريسك": "pyfolio.timeseries.downside_risk",
    "بيفوليو_تيميسيريس_ذيل_راتيو": "pyfolio.timeseries.tail_ratio",
    "بيفوليو_تيميسيريس_رولينج_بيتا": "pyfolio.timeseries.rolling_beta",
    "بيفوليو_تيميسيريس_رولينج_ريجريسيون": "pyfolio.timeseries.rolling_regression",
    "بيفوليو_تيميسيريس_رولينج_شارب": "pyfolio.timeseries.rolling_sharpe",
    "بيفوليو_تيميسيريس_رولينج_فولاتيليتي": "pyfolio.timeseries.rolling_volatility",
    "بيفوليو_تيميسيريس_ستابيليتي_من_تيميسيريس": "pyfolio.timeseries.stability_of_timeseries",
    "بيفوليو_تيميسيريس_سورتينو_راتيو": "pyfolio.timeseries.sortino_ratio",
    "بيفوليو_تيميسيريس_سوماريز_باثس": "pyfolio.timeseries.summarize_paths",
    "بيفوليو_تيميسيريس_سيمولات_باثس": "pyfolio.timeseries.simulate_paths",
    "بيفوليو_تيميسيريس_شارب_راتيو": "pyfolio.timeseries.sharpe_ratio",
    "بيفوليو_تيميسيريس_فار_كوف_فار_نورمال": "pyfolio.timeseries.var_cov_var_normal",
    "بيفوليو_تيميسيريس_فوريكاست_كون_بوتستراب": "pyfolio.timeseries.forecast_cone_bootstrap",
    "بيفوليو_تيميسيريس_قيمة_عند_ريسك": "pyfolio.timeseries.value_at_risk",
    "بيفوليو_تيميسيريس_كالك_بوتستراب": "pyfolio.timeseries.calc_bootstrap",
    "بيفوليو_تيميسيريس_كالك_ديستريبوتيون_إحصاءات": "pyfolio.timeseries.calc_distribution_stats",
    "بيفوليو_تيميسيريس_كالمار_راتيو": "pyfolio.timeseries.calmar_ratio",
    "بيفوليو_تيميسيريس_كوم_ريتورنس": "pyfolio.timeseries.cum_returns",
    "بيفوليو_تيميسيريس_كومون_سينس_راتيو": "pyfolio.timeseries.common_sense_ratio",
    "بيفوليو_تيميسيريس_نورماليز": "pyfolio.timeseries.normalize",
    "بيفوليو_تيميسيريس_وميجا_راتيو": "pyfolio.timeseries.omega_ratio",
    "بيفوليو_تيميسيريس_يكستراكت_ينتيريستينج_تاريخ_رانجيس": "pyfolio.timeseries.extract_interesting_date_ranges",
    "بيفوليو_ديبريكات_ديبريكاتيد": "pyfolio.deprecate.deprecated",
    "بيفوليو_راوند_تريبس_أضف_كلوسينج_ترانساكتيونس": "pyfolio.round_trips.add_closing_transactions",
    "بيفوليو_راوند_تريبس_ابلي_سيكتور_مابينجس_إلى_راوند_تريبس": "pyfolio.round_trips.apply_sector_mappings_to_round_trips",
    "بيفوليو_راوند_تريبس_اج_كل_لونج_شورت": "pyfolio.round_trips.agg_all_long_short",
    "بيفوليو_راوند_تريبس_برينت_راوند_تريب_إحصاءات": "pyfolio.round_trips.print_round_trip_stats",
    "بيفوليو_راوند_تريبس_جين_راوند_تريب_إحصاءات": "pyfolio.round_trips.gen_round_trip_stats",
    "بيفوليو_راوند_تريبس_يكستراكت_راوند_تريبس": "pyfolio.round_trips.extract_round_trips",
    "بيفوليو_ريسك_بلوت_ستيل_عامل_يكسبوسوريس": "pyfolio.risk.plot_style_factor_exposures",
    "بيفوليو_ريسك_بلوت_سيكتور_يكسبوسوريس_جروس": "pyfolio.risk.plot_sector_exposures_gross",
    "بيفوليو_ريسك_بلوت_سيكتور_يكسبوسوريس_لونجشورت": "pyfolio.risk.plot_sector_exposures_longshort",
    "بيفوليو_ريسك_بلوت_سيكتور_يكسبوسوريس_نيت": "pyfolio.risk.plot_sector_exposures_net",
    "بيفوليو_ريسك_بلوت_فولوم_يكسبوسوريس_جروس": "pyfolio.risk.plot_volume_exposures_gross",
    "بيفوليو_ريسك_بلوت_فولوم_يكسبوسوريس_لونجشورت": "pyfolio.risk.plot_volume_exposures_longshort",
    "بيفوليو_ريسك_بلوت_كاب_يكسبوسوريس_جروس": "pyfolio.risk.plot_cap_exposures_gross",
    "بيفوليو_ريسك_بلوت_كاب_يكسبوسوريس_لونجشورت": "pyfolio.risk.plot_cap_exposures_longshort",
    "بيفوليو_ريسك_بلوت_كاب_يكسبوسوريس_نيت": "pyfolio.risk.plot_cap_exposures_net",
    "بيفوليو_ريسك_كومبوت_ستيل_عامل_يكسبوسوريس": "pyfolio.risk.compute_style_factor_exposures",
    "بيفوليو_ريسك_كومبوت_سيكتور_يكسبوسوريس": "pyfolio.risk.compute_sector_exposures",
    "بيفوليو_ريسك_كومبوت_فولوم_يكسبوسوريس": "pyfolio.risk.compute_volume_exposures",
    "بيفوليو_ريسك_كومبوت_كاب_يكسبوسوريس": "pyfolio.risk.compute_cap_exposures",
    "بيفوليو_كاباسيتي_أيام_إلى_ليكويدات_بوسيتيونس": "pyfolio.capacity.days_to_liquidate_positions",
    "بيفوليو_كاباسيتي_ابلي_سليباج_بينالتي": "pyfolio.capacity.apply_slippage_penalty",
    "بيفوليو_كاباسيتي_جلب_أقصى_أيام_إلى_ليكويدات_حسب_تيكير": "pyfolio.capacity.get_max_days_to_liquidate_by_ticker",
    "بيفوليو_كاباسيتي_جلب_لو_ليكويديتي_ترانساكتيونس": "pyfolio.capacity.get_low_liquidity_transactions",
    "بيفوليو_كاباسيتي_ديلي_تكسنس_ويث_بار_بيانات": "pyfolio.capacity.daily_txns_with_bar_data",
    "بيفوليو_وتيلس_إلى_سيريس": "pyfolio.utils.to_series",
    "بيفوليو_وتيلس_إلى_وتك": "pyfolio.utils.to_utc",
    "بيفوليو_وتيلس_برينت_تابل": "pyfolio.utils.print_table",
    "بيفوليو_وتيلس_بيرسينتاج": "pyfolio.utils.percentage",
    "بيفوليو_وتيلس_تشيك_ينترادي": "pyfolio.utils.check_intraday",
    "بيفوليو_وتيلس_تو_ديك_بلاسيس": "pyfolio.utils.two_dec_places",
    "بيفوليو_وتيلس_جلب_سيمبول_ريتس": "pyfolio.utils.get_symbol_rets",
    "بيفوليو_وتيلس_ديتيكت_ينترادي": "pyfolio.utils.detect_intraday",
    "بيفوليو_وتيلس_ريجيستير_ريتورن_فونك": "pyfolio.utils.register_return_func",
    "بيفوليو_وتيلس_ستاندارديز_بيانات": "pyfolio.utils.standardize_data",
    "بيفوليو_وتيلس_عينة_كولورماب": "pyfolio.utils.sample_colormap",
    "بيفوليو_وتيلس_فورمات_اسيت": "pyfolio.utils.format_asset",
    "بيفوليو_وتيلس_فيكتوريز": "pyfolio.utils.vectorize",
    "بيفوليو_وتيلس_كليب_ريتورنس_إلى_بينتشمارك": "pyfolio.utils.clip_returns_to_benchmark",
    "بيفوليو_وتيلس_كونفيجور_ليجيند": "pyfolio.utils.configure_legend",
    "بيفوليو_وتيلس_واحد_ديك_بلاسيس": "pyfolio.utils.one_dec_places",
    "بيفوليو_وتيلس_يستيمات_ينترادي": "pyfolio.utils.estimate_intraday",
    "بيفوليو_وتيلس_يكستراكت_ريتس_بوس_تكسن_فروم_زيبلين": "pyfolio.utils.extract_rets_pos_txn_from_zipline",
}

PYFOLIO_CONSTS = {
    "بيفوليو_MM_ديسبلي_UNIT": "pyfolio.MM_DISPLAY_UNIT",
    "بيفوليو_ابروكس_BDAYS_PER_MONTH": "pyfolio.APPROX_BDAYS_PER_MONTH",
    "بيفوليو_بلوتينج_MM_ديسبلي_UNIT": "pyfolio.plotting.MM_DISPLAY_UNIT",
    "بيفوليو_بلوتينج_ابروكس_BDAYS_PER_MONTH": "pyfolio.plotting.APPROX_BDAYS_PER_MONTH",
    "بيفوليو_بوس_زيبلين": "pyfolio.pos.ZIPLINE",
    "بيفوليو_بيرف_اتريب_PERF_اتريب_تورنوفير_ثريشولد": "pyfolio.perf_attrib.PERF_ATTRIB_TURNOVER_THRESHOLD",
    "بيفوليو_تيميسيريس_DAILY": "pyfolio.timeseries.DAILY",
    "بيفوليو_تيميسيريس_ابروكس_BDAYS_PER_MONTH": "pyfolio.timeseries.APPROX_BDAYS_PER_MONTH",
    "بيفوليو_تيميسيريس_ابروكس_BDAYS_PER_YEAR": "pyfolio.timeseries.APPROX_BDAYS_PER_YEAR",
    "بيفوليو_تيميسيريس_ديبريكاتيون_وارنينج": "pyfolio.timeseries.DEPRECATION_WARNING",
    "بيفوليو_وتيلس_DAILY": "pyfolio.utils.DAILY",
    "بيفوليو_وتيلس_MM_ديسبلي_UNIT": "pyfolio.utils.MM_DISPLAY_UNIT",
    "بيفوليو_وتيلس_WEEKS_PER_YEAR": "pyfolio.utils.WEEKS_PER_YEAR",
    "بيفوليو_وتيلس_ابروكس_BDAYS_PER_MONTH": "pyfolio.utils.APPROX_BDAYS_PER_MONTH",
    "بيفوليو_وتيلس_ابروكس_BDAYS_PER_YEAR": "pyfolio.utils.APPROX_BDAYS_PER_YEAR",
    "بيفوليو_وتيلس_كولورماب": "pyfolio.utils.COLORMAP",
    "بيفوليو_وتيلس_مونثس_PER_YEAR": "pyfolio.utils.MONTHS_PER_YEAR",
    "بيفوليو_وتيلس_مونثلي": "pyfolio.utils.MONTHLY",
    "بيفوليو_وتيلس_ويكلي": "pyfolio.utils.WEEKLY",
    "بيفوليو_وتيلس_يرلي": "pyfolio.utils.YEARLY",
    "بيفوليو_يبيكومبات_IPY3": "pyfolio.ipycompat.IPY3",
    "بيفوليو_يبيكومبات_IPY_MAJOR": "pyfolio.ipycompat.IPY_MAJOR",
}

IMPORT_MODULES = ['pyfolio', 'pyfolio.capacity', 'pyfolio.deprecate', 'pyfolio.ipycompat', 'pyfolio.perf_attrib', 'pyfolio.plotting', 'pyfolio.pos', 'pyfolio.risk', 'pyfolio.round_trips', 'pyfolio.tears', 'pyfolio.timeseries', 'pyfolio.txn', 'pyfolio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyfolio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFOLIO_HELP = [
    "# pyfolio - مكتبة pyfolio للغة APL",
]

_PYFOLIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfolio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFOLIO_CONSTS:
        return PYFOLIO_CONSTS[word]
    if word in PYFOLIO_FUNCS:
        return PYFOLIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFOLIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFOLIO_TOKEN.sub(_pyfolio_replace, text)
