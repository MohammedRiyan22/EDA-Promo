# 📊 EDA Promo — AI-Powered Automated EDA & Visualization

**EDA Promo** is a production-ready, no-code exploratory data analysis (EDA) and visualization web application built with **Streamlit**. Upload a dataset and instantly receive professional visualizations, AI-generated insights, and cleaned data — **no code required**.

Built for non-technical users, data analysts, and data scientists who want to move fast without writing boilerplate pandas/plotly code every time.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📤 **Upload Data** | CSV, XLSX, XLS with automatic type detection & Excel sheet selection |
| 🧬 **Auto Type Detection** | Classifies columns as Numerical, Categorical, Boolean, Datetime, or Text |
| 📋 **Dataset Summary** | Rows, columns, memory usage, missing values, duplicates, dtypes, stats & preview |
| 📊 **Auto Visualization** | 16+ chart types generated automatically (histograms, KDE, bar, pie, line, scatter, bubble, box, violin, strip, count, heatmaps, pair plots, distribution & missing matrices) |
| 🎨 **Custom Visualization** | Interactive chart builder with X/Y/Color/Size/Aggregation/Theme controls |
| 🧹 **Data Cleaning** | One-click dedup, drop/fill missing, drop/rename columns, type conversion, label/one-hot encoding, min-max/standard/robust scaling with **live previews** |
| 🧠 **AI Insights** | Plain-language findings: correlations, skewness, outliers, class imbalance, constant/high-cardinality columns, missing-value recommendations & data-quality issues |
| ⬇️ **Downloads** | Cleaned CSV, cleaned Excel, individual charts as PNG, interactive charts as HTML, and a full self-contained HTML report |
| 🛡️ **Error Handling** | Friendly messages for empty datasets, unsupported files, invalid columns, and plot failures |
| ⚡ **Performance** | Streamlit caching, sampling for large datasets, and safe-execution wrappers keep the UI fast |
| 🎨 **Modern UI** | Responsive dashboard with cards, badges, tabs, expanders, progress indicators & a polished indigo/cyan theme |

---

## 🗂️ Project Structure

```
EDA_PROMO/
│
├── app.py                        # Main Streamlit application
├── requirements.txt              # Python dependencies
├── README.md                     # You are here
│
├── assets/                       # Static assets (branding, images)
│   └── .gitkeep
│
├── downloads/                    # Generated download files
│   └── .gitkeep
│
├── temp/                         # Temporary working files
│   └── .gitkeep
│
├── modules/
│   ├── __init__.py               # Package marker
│   ├── config.py                 # Central configuration & constants
│   ├── data_loader.py            # File upload, parsing & validation
│   ├── preprocessing.py          # Data cleaning & transformations
│   ├── visualization.py          # 16+ Plotly chart generators
│   ├── insights.py               # AI insight engine
│   ├── report_generator.py       # Self-contained HTML report builder
│   └── utils.py                  # Shared helpers (type detection, styling)
│
├── sample_data/
│   └── sample_sales_data.csv     # Sample retail dataset (generated)
│
└── scripts/
    └── generate_sample_data.py   # Sample dataset generator
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.9+** (tested with 3.10/3.11)
- **pip**

### Step 1 — Clone / Download

```bash
git clone https://github.com/your-org/eda-promo.git
cd eda-promo
```

*(Or simply download and extract the project folder.)*

### Step 2 — Create a virtual environment (recommended)

**Windows (CMD / PowerShell):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> **Note:** `kaleido` is required for **PNG chart export**. It is included
> in `requirements.txt`. On some systems you may need to install it
> separately (`pip install kaleido`). If it fails, the app still works —
> only PNG downloads are disabled (HTML export & everything else works).

### Step 4 — Generate the sample dataset (optional)

```bash
python scripts/generate_sample_data.py
```

This creates `sample_data/sample_sales_data.csv` — a 2,000-row retail
dataset with realistic data-quality issues (missing values, duplicates,
outliers, a constant column, and a high-cardinality text column) perfect
for demonstrating every feature.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open your browser at:

```
http://localhost:8501
```

The app opens automatically. If not, copy the URL printed in the terminal.

---

## 🧭 How to Use

### 1. Upload Data
Drop a **CSV**, **XLSX**, or **XLS** file into the uploader. For multi-sheet
Excel files, pick the sheet to analyze. Or click **"Load Sample Dataset"**
to try the tool instantly.

### 2. Dataset Summary
View key metrics (rows, columns, memory, missing, duplicates), automatic
column-type detection, a missing-value table & heatmap, descriptive
statistics, a data preview, and unique-value counts.

### 3. Data Cleaning
Use the tabs to configure cleaning operations:

- ♻️ Remove duplicates / drop rows with missing values
- 🩹 Fill missing values (mean / median / mode / constant)
- 🗑️ Drop columns & rename columns
- 🔧 Convert column types (int / float / str / bool / datetime / category)
- 🤖 Label & one-hot encoding, Min-Max / Standard / Robust scaling

Every operation shows a **live preview**. Click **"Apply Cleaning"** to
commit, or **"Reset to Original"** to revert. A cleaning history is kept.

### 4. Auto Visualization
All charts are generated automatically — just pick a theme. Includes:
histograms, KDE plots, bar & pie charts, count plots, correlation heatmaps,
pair plots, box/violin/strip plots, distribution matrices, missing-value
heatmaps, category frequencies, time-series lines, scatter & bubble plots.

### 5. Custom Visualization
Choose a chart type, X/Y axes, color/size encoding, aggregation function,
theme, and height. The chart renders live and can be downloaded as PNG or
interactive HTML.

### 6. AI Insights
Readable cards explaining correlations, skewness, outliers, class
imbalance, constant/high-cardinality columns, missing-value
recommendations, common categories, value ranges, and more — grouped by
category and severity.

### 7. Downloads
- **Cleaned CSV** / **Cleaned Excel** — the current (cleaned) dataset
- **Full HTML Report** — a self-contained, shareable report with summary
  metrics, AI insights, embedded visualization images, and statistics
- **Chart Exports** — any chart as PNG (via kaleido) or interactive HTML

---

## 🧠 How the AI Insights Work

The insight engine performs fully-automatic statistical analysis:

| Analysis | Method |
|---|---|
| Correlations | Pearson correlation matrix (|r| ≥ 0.7 = strong) |
| Skewness | Per-column skewness (> ±1.0 = highly skewed) |
| Outliers | IQR method (1.5 × IQR) |
| Class imbalance | Majority-class percentage per categorical column |
| Constant columns | Unique-value ratio < 0.5% |
| High cardinality | > 50% unique with > 100 distinct values |
| Missing values | Per-column missing % + fill recommendations |
| Mixed types | Text columns partially coercible to numbers |

All insights are deterministic and computed locally — your data never
leaves your machine.

---

## 🛠️ Technical Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Streamlit UI (app.py)                │
├──────────────┬──────────────┬───────────────────────────┤
│ Upload/Save  │ Cleaning     │ Visualization             │
│ data_loader  │ preprocessing│ visualization             │
├──────────────┴──────────────┼───────────────────────────┤
│ Insights & Reporting         │ Shared Helpers            │
│ insights / report_generator │ utils / config            │
└─────────────────────────────┴───────────────────────────┘
```

- **Modular & object-oriented** — each module has a single responsibility.
- **Type-hinted & documented** — PEP 8 compliant, with docstrings and
  inline comments throughout.
- **Safe execution** — chart/analysis failures never crash the app.
- **Caching** — `st.cache_data` on file parsing avoids redundant IO.
- **Sampling** — large datasets are sampled for interactive plots.

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web framework |
| `pandas` / `numpy` | Data manipulation & analysis |
| `plotly` | Interactive charts |
| `matplotlib` / `seaborn` | Static chart support (seaborn distributions) |
| `scikit-learn` | Label/OHE encoding, scaling |
| `scipy` | Statistical utilities (KDE) |
| `openpyxl` / `xlrd` | Excel (XLSX / XLS) support |
| `kaleido` | Plotly → PNG export |

---

## 🧪 Testing & Verification

The app ships with a built-in smoke test you can run after installing
dependencies:

```bash
python -c "
import sys; sys.path.insert(0, '.')
from modules import config, utils, data_loader, preprocessing, visualization, insights
print('✅ All modules import successfully')
"
```

For a full end-to-end check:

```bash
streamlit run app.py
```

Then upload `sample_data/sample_sales_data.csv` and verify all 7 sidebar
sections render without errors.

---

## 📸 Screenshots

*(Optional — add screenshots here)*

| Landing Page | Auto Visualization | AI Insights |
|---|---|---|
| Upload screen with hero banner | Chart gallery | Insight cards |

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-idea`)
3. Commit your changes (`git commit -m 'Add amazing idea'`)
4. Push (`git push origin feature/amazing-idea`)
5. Open a Pull Request

---

## 📄 License

MIT License — see the `LICENSE` file for details.

---

## 🙏 Acknowledgements

Built with ❤️ using:

- **Streamlit** — the fastest way to build data apps
- **Plotly** — beautiful interactive visualizations
- **Pandas** — powerful data analysis
- **scikit-learn** — robust preprocessing utilities

---

*EDA Promo v1.0.0 — AI-Powered Automated Exploratory Data Analysis*