# Macro time series: a response or a forecast?

First ask what the index measures (stock, flow, rate, log level, growth rate or cumulative change), its frequency and seasonal adjustments, when it was released and which revision would have been available. Record missing intervals, aggregation and structural breaks. A well-predicted series need not respond to an intervention as predicted by a fitted association.

## Shock responses

1. Define a shock, its sign, size, date, conditioning information, anticipation window and response at each horizon. Separate a surprise from an announced path or a policy response to news. Give one alternative disturbance the measure could capture and the observable implication that separates it. Align flow versus end-of-period measures and state whether the response is a level, difference or cumulative response. Do not sum responses already expressed as cumulative changes.
2. For a reduced-form VAR, document variables, deterministic terms, lag order, transformations and sample. Check residual dynamics, stability as relevant, integration and cointegration before choosing levels, differences or an error-correction representation. Differencing can change the long-run question. A residual innovation is not a structural shock by default. For an SVAR explain each timing, exclusion, sign or long-run restriction in economic terms. Keep the admissible set when sign restrictions leave multiple responses. With an external proxy, assess relevance, orthogonality to other disturbances and the shock normalization; address weak-proxy uncertainty.
3. For local projections, write each horizon outcome on the shock and appropriate pre-shock information (or instrument the endogenous variation). Report the lag set, controls, dates and support by horizon. Do not condition on future responses to isolate a total effect. Account for serial dependence and overlapping horizons using inference justified for the design. Pointwise intervals do not provide simultaneous coverage. For many horizons state the joint question and procedure.
4. To compare LP and VAR paths, match the shock identification, normalization, information set, calendar, units and horizon definition. Recheck common dates, lags, trends, breaks and finite-sample sensitivity. Different regularization and restrictions can alter bias and variance. For BVARs, vary shrinkage and lag-decay priors while holding the identifying scheme fixed, then vary identification separately. Use `econ-structural-research` for posterior checks. Do not pick identification to match a preferred path or infer welfare from impulse responses alone.

## Forecast comparison

- Choose the use date, target vintage (first release or later revision), horizon, loss, feasible baseline and origin calendar before scoring. Reconstruct data available on each decision date, including release lags, embargoes and ragged edges. If historical vintages are missing, call the exercise revised-data or pseudo-out-of-sample as appropriate. A one-period lag alone does not exclude revisions.
- Reproduce the operational schedule at each origin. Use only available releases for transformations, seasonal adjustment, imputation, scaling, variable selection, tuning and fitting. Log state updates separately from parameter refits: even with coefficients frozen, using the realized value at t+1 to predict t+2 produces a new forecast, not the two-step forecast issued at t. Perturb only that later release and hold simulation draws fixed. A change in the original forecast reveals leakage; an unchanged value in one trial does not rule it out.
- Keep a final evaluation period out of model choice. Record the latest release used by any stage. Track failed forecasts by model and date. A common-origin comparison can still select away difficult periods; report coverage and, where meaningful, performance of an operational fallback.
- Compare paired errors on identical series, horizon, origin and outcome vintage. Inference should use the loss differential and account for overlap, serial dependence, estimation, nested models and model search as applicable. A lower sample MSE does not identify an impulse response.

### Optional paired-score check

From this bundle use `python3 scripts/forecast_compare.py forecasts.json --models baseline challenger` with `terminal`. The [checker](../scripts/forecast_compare.py) reads a nonempty JSON array. Each record has exactly these fields:

```json
{"series":"level-of-Y","model":"baseline","origin":10,"h":1,"available":9,"prediction":3.1,"actual":3.3,"vintage":"first"}
```

Use consecutive integer periods, not YYYYMM arithmetic. `available` is the latest information period actually used, including tuning, not the vintage of the scored outcome. The realized period is origin plus positive h. Use a separate series ID for each transformation, unit and population. Supply only realized, scored rows. Missing forecasts are absent; reconcile **all** planned origins with the output separately because dates missing for every model are invisible. Inconsistent realizations, duplicates and declared future information fail. The tool returns the intersection, missing origins and paired-sample MAE/MSE by series, h and vintage, not a fitted model, release-date audit or significance test. Null scores mean no overlap.

Method checks: [LP and VAR estimands and finite-sample trade-offs, sections 2–4](https://www.nber.org/system/files/working_papers/w33871/w33871.pdf) and [rolling-origin evaluation, section 5.10](https://otexts.com/fpptr/tscv.html).
