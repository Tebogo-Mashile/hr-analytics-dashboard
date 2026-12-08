# HR Analytics Dashboard

An interactive Streamlit dashboard for exploring a synthetic employee dataset and understanding workforce composition, attrition, and employee trends.

## Features
- Headcount, attrition count, and attrition rate KPIs
- Filters for department and employment status
- Department-level headcount and attrition summaries
- Age and tenure exploration
- Downloadable filtered employee data
- Synthetic, fictional sample data

## Run locally
Python 3.10+ is recommended.
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Streamlit opens the dashboard in your browser (normally at http://localhost:8501).

## Dataset
`data/employees.csv` contains fictional employee records. The dataset is for demonstration and must not be interpreted as real workforce research.

## Responsible use
HR analytics can affect people. Do not use demographic attributes to make individual employment decisions. Review data quality, investigate context, protect privacy, and assess fairness before any real-world use.
