# Task 02: Build chronological baseline

ML Engineer Internship, Curriculum V2. This is a simulated demand forecasting project. **All data is synthetic practice data.**

**Main deliverable:** [`baseline_notebook.ipynb`](baseline_notebook.ipynb)

## 1. Problem statement

Before building a complex forecasting model, we need a simple score for it to beat. This task compares two simple forecasts of daily units for each product (SKU):

- **Last value:** the units on the day before.
- **Moving average:** the mean units over the 7 days before.

They are compared on a **chronological holdout**: the most recent days are set aside and used only for testing. The data is never shuffled, because a forecast must not learn from days that come after the ones it predicts.

## 2. Result

The holdout is the last 14 dates, 2026-02-10 to 2026-02-23, with 40 rows. MAE is the average size of a miss in units, so lower is better.

| Test | Last value MAE | Moving average MAE | Better |
|---|---|---|---|
| **Next-day forecast, updated daily (main test)** | 4.40 | **3.76** | Moving average |
| Frozen forecast, made once on 9 February | **3.75** | 4.06 | Last value |

With daily updates, the moving average is better overall and for each of the three SKUs. Without updates, the last value is slightly better, because units kept rising and it started from a higher recent level.

**Baseline to beat in later tasks:** 7-day moving average with daily updates, MAE 3.76 units.

## 3. Requirements and where each is met

| Requirement | Where |
|---|---|
| Compare last-value and moving-average baselines | Notebook sections 4 to 6 |
| Use a chronological holdout | Notebook section 3 |
| Baseline notebook | `baseline_notebook.ipynb` |
| Begin from the preceding task output | `data/task01_output/clean_series.csv`, checked against `practice-data.csv` |
| Keep the original and use a working copy | `data/original/`, `data/working/` |
| Do not silently replace missing values | Blanks stay blank, tests T02 and T05 |
| Normal, missing and constraint-violation tests | T01, T02 and T03 |
| Expected result, observed result and evidence | `validation/` |
| Assumptions, setup and limitations | Sections 4, 6 and 8 |

## 4. Setup and how to run

You need Python 3.12 or newer, and internet for the first run. It was tested with Python 3.12 on Windows 10.

**On Windows:** double-click `RUN_PROJECT.bat`. It will:

1. Install the packages in `requirements.txt` into `.venvs\task02-baseline` in your user folder. You can delete that folder later.
2. Run the notebook from top to bottom and save the results in it.
3. Open `output/baseline_notebook.html`, a copy of the notebook that any browser can show.

**From a terminal in this folder, on any system:**

```
python -m pip install -r requirements.txt
python run_notebook.py
```

`run_notebook.py` only executes the notebook. All of the analysis is in the notebook itself. You can also open and run the notebook in Jupyter or VS Code, which need their own extra packages.

## 5. Workflow from original to output

1. `data/original/practice-data.csv` is the supplied input. It is never changed.
2. Task 01 sorted it into `data/task01_output/clean_series.csv`. The notebook checks that both hold the same 160 records.
3. The notebook copies the Task 01 file to `data/working/` and checks every row against the constraints.
4. Rows before 2026-02-10 are training data (120 rows). The rest are the holdout (40 rows).
5. Both baselines are calculated and scored on the same holdout rows.
6. The results are saved in `output/`, and the tests in `validation/`.

| Output file | Contents |
|---|---|
| `output/holdout_forecasts.csv` | Every holdout forecast and its error (forecast minus actual) |
| `output/baseline_metrics.csv` | MAE, RMSE, WAPE and bias, overall and by SKU |
| `output/holdout_forecasts.png` | Chart of forecasts against actual units |
| `output/baseline_notebook.html` | The notebook as a web page |

## 6. Assumptions and decisions

| Field | Meaning | Rule |
|---|---|---|
| `date` | Day of the record | Real date, `YYYY-MM-DD` |
| `sku` | Synthetic product identifier, kept as text | Required |
| `units` | Units, a fictional practice value | Whole number, 0 or more. Blank stays blank |
| `promotion` | Promotion, a fictional practice value | `0` or `1`. Blank stays blank |

- **One record per SKU per date.** A file that breaks any rule stops the notebook with a clear message.
- **Holdout of 14 days:** two full weeks, with the same start date for every SKU.
- **Window of 7 days:** one full week. It was fixed before scoring and not tuned on the holdout.
- **MAE is the main measure,** because it is easy to explain in units.
- **Missing days are not filled.** If a day needed for a forecast is missing, that forecast is blank. Only rows with both forecasts are scored, so the comparison is fair.
- **`promotion` is kept but not used,** because neither baseline can use it.

**Changes to the data:** none. No supplied value was edited, filled or removed.

## 7. Validation

| Test | What it checks | Result |
|---|---|---|
| T01 | Normal input: split sizes, dates and a forecast checked by hand | Pass |
| T02 | Blank units stay blank, and the affected forecast is not made | Pass |
| T03 | Constraint violation: negative units stop the notebook | Pass |
| T04 | A completely empty file stops with a clear message | Pass |
| T05 | A missing calendar day is not replaced by an older day | Pass |
| T06 | Changing future units to 999 never changes a forecast | Pass |
| T07 | Both MAE scores match a separate calculation without pandas | Pass |

T01 to T03 are the cases in the supplied template. T04 to T07 are extra.

- `validation/validation_results.csv`: the completed template
- `validation/validation_log.txt`: a readable test log
- `validation/evidence/`: evidence for each test
- `data/synthetic/`: test inputs created for this project and labelled `SYNTHETIC`

## 8. Limitations

- The holdout is short (14 days, 40 rows) and only one period was tested, so small differences could be chance.
- The better baseline depends on whether forecasts are updated daily.
- Neither baseline knows about promotions, so both miss promotion-day jumps.
- The moving average reacts slowly when demand rises. Both baselines were too low on average.
- SKU-02 and SKU-03 have no record on 2026-02-23, so they have 13 holdout days and SKU-01 has 14.

## 9. Submission checklist

- [x] Baseline notebook is present
- [x] Input and output files open and are identifiable
- [x] README covers tools, steps, assumptions and limitations
- [x] Last-value and moving-average baselines are compared on a chronological holdout
- [x] At least three validation cases with expected, observed and evidence
- [x] No passwords, keys, personal or confidential data
- [x] Test logs are readable and sample data is labelled synthetic
- [x] Repository or shared link works (do this when submitting)
