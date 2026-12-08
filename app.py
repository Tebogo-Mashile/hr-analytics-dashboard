from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="HR Analytics Dashboard", page_icon="📊", layout="wide")
st.title("HR Analytics Dashboard")
st.caption("Portfolio demonstration • fictional employee data")

DATA_PATH = Path(__file__).parent / "data" / "employees.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    required = {"employee_id","department","age","gender","tenure_years","job_level",
                "monthly_salary","attrition","performance_rating","work_arrangement"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset missing columns: {', '.join(sorted(missing))}")
    return df

try:
    data = load_data()
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error(f"Could not load employee data: {exc}")
    st.stop()

with st.sidebar:
    st.header("Dashboard filters")
    departments = st.multiselect("Department", sorted(data.department.unique()),
                                 default=sorted(data.department.unique()))
    statuses = st.multiselect("Attrition status", sorted(data.attrition.unique()),
                              default=sorted(data.attrition.unique()))

filtered = data[data.department.isin(departments) & data.attrition.isin(statuses)].copy()
total = len(filtered)
leavers = int((filtered.attrition == "Yes").sum())
retained = total - leavers
rate = (leavers / total * 100) if total else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Employees in selection", total)
c2.metric("Attrition cases", leavers)
c3.metric("Attrition rate", f"{rate:.1f}%")
c4.metric("Average tenure", f"{filtered.tenure_years.mean():.1f} years" if total else "N/A")

st.subheader("Workforce overview")
left, right = st.columns(2)
with left:
    st.write("**Employees by department**")
    if total:
        st.bar_chart(filtered.groupby("department").size().sort_values(ascending=False))
    else:
        st.info("No records match the selected filters.")
with right:
    st.write("**Attrition by department**")
    if total:
        pivot = filtered.assign(leaver=filtered.attrition.eq("Yes")).groupby("department").leaver.sum()
        st.bar_chart(pivot)
    else:
        st.info("No records match the selected filters.")

st.subheader("Employee profile")
p1, p2 = st.columns(2)
with p1:
    st.write("**Age distribution**")
    if total:
        st.bar_chart(filtered.set_index("employee_id")["age"])
with p2:
    st.write("**Average monthly salary by department**")
    if total:
        st.bar_chart(filtered.groupby("department").monthly_salary.mean().round(0))

st.subheader("Filtered employee records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("Download filtered data (CSV)",
                   filtered.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_employee_data.csv", mime="text/csv")

st.info("Interpretation note: this is synthetic sample data. Small samples and demographic breakdowns can be misleading; do not use this dashboard for individual employment decisions.")
