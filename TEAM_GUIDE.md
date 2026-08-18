# 🚀 EDA Promo — Team Task Division Guide (5-Person Team)

This guide divides the EDA Promo project into clear roles, build phases, Git workflow, and a sprint schedule so all 5 team members can work in parallel with minimal conflicts.

---

## 🧩 Architecture → Team Mapping

```
                    ┌─────────────────────────────┐
                    │  app.py (Streamlit UI)      │  ← Person 1 integrates all
                    └──────┬──────┬──────┬────────┘
                           │      │      │
        ┌──────────────────┘      │      └──────────────────┐
        │                         │                         │
┌───────▼────────┐    ┌───────────▼──────┐    ┌─────────────▼──────┐
│ Data Layer     │    │ Analytics Layer  │    │ Output Layer       │
│ data_loader.py │    │ preprocessing.py │    │ insights.py        │
│ utils.py       │    │ visualization.py │    │ report_generator.py│
│ config.py      │    │                  │    │                    │
└────────────────┘    └──────────────────┘    └────────────────────┘
```

---

## 👥 Role Assignments

| # | Role | Owner | Files Owned | Responsibilities |
|---|------|-------|-------------|------------------|
| 1 | 👑 Integrator / Lead | Person 1 | `app.py`, `requirements.txt`, `README.md` | App structure, session state, sidebar routing, CSS theme, wiring all 7 UI sections, final integration, merge conflict resolution |
| 2 | 📥 Data Engineer | Person 2 | `modules/config.py`, `modules/data_loader.py`, `modules/utils.py` | File upload/parsing (CSV/XLSX/XLS), column-type detection engine, statistics, sampling, download helpers, all config constants |
| 3 | 🧹 Cleaning Specialist | Person 3 | `modules/preprocessing.py` + **Data Cleaning** UI section | Dedup, missing-value imputation, column drop/rename, type conversion, label/one-hot encoding, min-max/standard/robust scaling |
| 4 | 📊 Visualization Dev | Person 4 | `modules/visualization.py` + **Auto/Custom Viz** UI sections | All 16+ Plotly chart builders, custom chart builder dispatch, themes, chart exports (PNG/HTML) |
| 5 | 🧠 Insights & Reporting | Person 5 | `modules/insights.py`, `modules/report_generator.py` + **AI Insights** & **Downloads** UI sections | Statistical insight engine (13 analysis categories), self-contained HTML report generation |

---

## 🏗️ Build Phases

### Phase 0 — Foundation (Person 2 first, ~½ day)
Person 2 builds `config.py` + `utils.py` first — everyone else depends on these constants (colors, thresholds, type names) and helpers (`apply_chart_style()`, `detect_column_types()`, `get_basic_statistics()`).

### Phase 1 — Parallel Module Development (Days 1–3)
Everyone works simultaneously on their own module:
- **Person 2:** `data_loader.py` + upload validation
- **Person 3:** `preprocessing.py` (pure functional operations — easy to test independently)
- **Person 4:** `visualization.py` (builds on `utils.apply_chart_style`)
- **Person 5:** `insights.py` (builds on `utils.detect_column_types` + `config` thresholds)

### Phase 2 — App Shell (Days 2–3)
Person 1 builds the shell regardless of module status: page config, CSS theme, session state, sidebar, routing, and the **Upload Data** section using Person 2's module.

### Phase 3 — Section Build-Out (Days 3–5)
Once modules are stable, each person writes their UI section function inside `app.py`:

| UI Section | Files | Owner |
|---|---|---|
| Upload Data | `app.py` | Person 1 |
| Dataset Summary | `app.py` | Person 1 or 2 |
| Data Cleaning | `app.py` | Person 3 |
| Auto Visualization | `app.py` | Person 4 |
| Custom Visualization | `app.py` | Person 4 |
| AI Insights | `app.py` | Person 5 |
| Downloads | `app.py` | Person 5 |

---

## 🔀 Git Strategy — Branch per Feature

```
main
├── feature/data-loader        (Person 2)
├── feature/preprocessing      (Person 3)
├── feature/visualization      (Person 4)
├── feature/insights-report    (Person 5)
└── feature/app-shell          (Person 1, integrates)
```

**Rules:**
1. Person 1 is the **merge owner** — resolves conflicts in `app.py`
2. Each module lives on its own branch → minimal merge conflicts
3. Only `app.py` is shared; members contribute section functions via **Pull Requests** to Person 1
4. Weekly 15-min standup: each person reports *done / doing / blocked*

---

## 📅 5-Day Sprint Schedule

| Day | Person 1 (Lead) | Person 2 (Data) | Person 3 (Cleaning) | Person 4 (Viz) | Person 5 (Insights) |
|---|---|---|---|---|---|
| **1** | App shell + CSS + routing | `config.py` + `utils.py` + `data_loader.py` | `preprocessing.py` core ops | `visualization.py` core charts | `insights.py` core engine |
| **2** | Upload UI section | Excel sheets + validation polish | Fill / drop / rename ops | Correlation, pair, matrix charts | Correlations, outliers, skewness |
| **3** | Summary + Cleaning UI | Data preview + stats tables | Encoding + scaling | Custom chart builder | Missing-value recs + datetime |
| **4** | Auto-Viz UI section | Type badges + download helpers | Cleaning history + reset | Chart exports (PNG/HTML) | `report_generator.py` |
| **5** | Downloads UI + final integration | Smoke-test fixes | Bug fixes | Bug fixes | HTML report polish |

---

## ⚠️ Dependencies (Who Waits on Whom)

| Person | Depends On |
|---|---|
| 1 (Lead) | All — but can build the shell immediately |
| 2 (Data) | **No one** — starts first |
| 3 (Cleaning) | Person 2's `utils.detect_column_types`, `config` |
| 4 (Visualization) | Person 2's `utils.apply_chart_style`, `config` |
| 5 (Insights) | Person 2's `utils` + `config` constants |

---

## 🧪 Testing Checklist

1. **Generate sample data:**
   ```bash
   python scripts/generate_sample_data.py
   ```
2. **Run the smoke test** (verifies all 23 module behaviors):
   ```bash
   python scripts/smoke_test.py
   ```
3. **Manual UI check:**
   ```bash
   streamlit run app.py
   ```
   - Upload `sample_data/sample_sales_data.csv`
   - Verify all 7 sidebar sections render without errors
   - Test Downloads: CSV, Excel, PNG chart, HTML chart, full HTML report

---

## ✅ Definition of Done (per member)

- [ ] Owned module has complete docstrings + type hints
- [ ] `python scripts/smoke_test.py` passes with NO failures
- [ ] Owned UI section works with the sample dataset
- [ ] Changes pushed to feature branch, PR opened to `main`
- [ ] No `print()` debug statements left in modules
- [ ] Person 1 has merged and smoke-tested the integrated app