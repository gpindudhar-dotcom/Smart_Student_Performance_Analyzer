import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import io

# -----------------------------
# Configuration
# -----------------------------
APP_TITLE = "Smart Student Performance Analyzer"
STUDENT_NAME = "Spoorthi B"
DEPARTMENT = "Computer Science and Engineering"
EXCEL_FILE = Path("students.xlsx")
REPORT_FOLDER = Path("reports")

USERNAME = "spoorthi b"
PASSWORD = "123456"

SUBJECTS = ["Python", "Java", "DBMS", "Computer Networks", "Mathematics"]
COLUMNS = [
    "Name", "Register Number", *SUBJECTS,
    "Total", "Average", "Grade", "Result"
]

REPORT_FOLDER.mkdir(exist_ok=True)

# -----------------------------
# Data helpers
# -----------------------------
def empty_dataframe():
    return pd.DataFrame(columns=COLUMNS)

def load_data():
    if not EXCEL_FILE.exists():
        return empty_dataframe()
    try:
        df = pd.read_excel(EXCEL_FILE)
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = np.nan
        return df[COLUMNS]
    except Exception:
        return empty_dataframe()

def save_data(df):
    df.to_excel(EXCEL_FILE, index=False)

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    if avg >= 80:
        return "A"
    if avg >= 70:
        return "B"
    if avg >= 60:
        return "C"
    if avg >= 50:
        return "D"
    return "F"

def calculate_result(marks):
    return "PASS" if all(float(m) >= 35 for m in marks) else "FAIL"

def make_report(df):
    avg = pd.to_numeric(df["Average"], errors="coerce")
    highest_idx = avg.idxmax()
    lowest_idx = avg.idxmin()

    lines = [
        "=" * 70,
        "SMART STUDENT PERFORMANCE ANALYZER",
        "=" * 70,
        f"Prepared By : {STUDENT_NAME}",
        f"Department  : {DEPARTMENT}",
        f"Generated   : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
        "",
        "STUDENT PERFORMANCE DETAILS",
        "=" * 70,
    ]

    for _, r in df.iterrows():
        lines += [
            "",
            f"Student Name      : {r['Name']}",
            f"Register Number   : {r['Register Number']}",
            f"Python            : {r['Python']}",
            f"Java              : {r['Java']}",
            f"DBMS              : {r['DBMS']}",
            f"Computer Networks : {r['Computer Networks']}",
            f"Mathematics       : {r['Mathematics']}",
            f"Total             : {r['Total']}",
            f"Average           : {r['Average']}",
            f"Grade             : {r['Grade']}",
            f"Result            : {r['Result']}",
            "-" * 70,
        ]

    passed = int((df["Result"] == "PASS").sum())
    failed = int((df["Result"] == "FAIL").sum())

    lines += [
        "",
        "OVERALL PERFORMANCE",
        "=" * 70,
        f"Total Students    : {len(df)}",
        f"Overall Average   : {avg.mean():.2f}",
        f"Highest Performer : {df.loc[highest_idx, 'Name']}",
        f"Highest Average   : {avg.max():.2f}",
        f"Lowest Performer  : {df.loc[lowest_idx, 'Name']}",
        f"Lowest Average    : {avg.min():.2f}",
        f"Passed Students   : {passed}",
        f"Failed Students   : {failed}",
        "=" * 70,
        "END OF REPORT",
        "=" * 70,
    ]
    return "\n".join(lines)

# -----------------------------
# Page configuration and CSS
# -----------------------------
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .stApp {
        background: #f4f8fb;
    }
    .main-header {
        background: linear-gradient(135deg, #154360, #2874A6);
        color: white;
        padding: 28px 30px;
        border-radius: 16px;
        margin-bottom: 22px;
        box-shadow: 0 8px 24px rgba(21,67,96,.16);
    }
    .main-header h1 {
        margin: 0;
        font-size: 2rem;
    }
    .main-header p {
        margin: 6px 0 0;
        opacity: .9;
    }
    .metric-card {
        background: white;
        border: 1px solid #dbeaf3;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 4px 16px rgba(21,67,96,.07);
    }
    .login-card {
        background: white;
        padding: 30px;
        border-radius: 18px;
        border: 1px solid #dbeaf3;
        box-shadow: 0 10px 35px rgba(21,67,96,.12);
    }
    div[data-testid="stSidebar"] {
        background: #154360;
    }
    div[data-testid="stSidebar"] * {
        color: white;
    }
    .small-note {
        color: #65747e;
        font-size: .9rem;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Session state / Login
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown('<div style="height:55px"></div>', unsafe_allow_html=True)
    left, center, right = st.columns([1, 2, 1])
    with center:
        st.markdown(f"""
        <div class="login-card">
            <h2 style="color:#154360;text-align:center;margin-bottom:4px;">COMPUTER SCIENCE AND ENGINEERING</h2>
            <h1 style="color:#154360;text-align:center;margin:4px 0;">SMART STUDENT</h1>
            <h3 style="color:#2874A6;text-align:center;">PERFORMANCE ANALYZER</h3>
            <p style="text-align:center;color:#65747e;">Secure project dashboard</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("🔐 LOGIN", use_container_width=True)

            if submitted:
                if username.strip() == USERNAME and password == PASSWORD:
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        st.info("Demo credentials are available in the original project README.")
        st.caption(f"Developed by {STUDENT_NAME} • {DEPARTMENT}")
    st.stop()

# -----------------------------
# Sidebar navigation
# -----------------------------
df = load_data()

with st.sidebar:
    st.markdown("## 🎓 Smart Student")
    st.caption(DEPARTMENT)
    st.divider()
    page = st.radio(
        "Navigation",
        ["Dashboard", "Add Student", "View Students", "Performance Analysis", "Generate Report"],
    )
    st.divider()
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

# -----------------------------
# Header
# -----------------------------
st.markdown(f"""
<div class="main-header">
    <h1>{APP_TITLE}</h1>
    <p>{STUDENT_NAME} &nbsp;|&nbsp; {DEPARTMENT}</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# Dashboard
# -----------------------------
if page == "Dashboard":
    total_students = len(df)
    passed = int((df["Result"] == "PASS").sum()) if not df.empty else 0
    failed = int((df["Result"] == "FAIL").sum()) if not df.empty else 0
    overall_avg = pd.to_numeric(df["Average"], errors="coerce").mean() if not df.empty else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("👨‍🎓 Students", total_students)
    c2.metric("📊 Overall Average", f"{overall_avg:.2f}")
    c3.metric("✅ Passed", passed)
    c4.metric("❌ Failed", failed)

    st.subheader("Welcome")
    st.write(
        "This web version converts the original desktop Tkinter application into a "
        "Streamlit application suitable for Streamlit Community Cloud deployment."
    )

    if df.empty:
        st.info("No student records are available yet. Use **Add Student** to create the first record.")
    else:
        st.subheader("Recent Student Records")
        st.dataframe(df.tail(10), use_container_width=True, hide_index=True)

# -----------------------------
# Add Student
# -----------------------------
elif page == "Add Student":
    st.subheader("➕ Student Data Entry")

    with st.form("student_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Student Name")
        with col2:
            reg = st.text_input("Register Number")

        mark_cols = st.columns(5)
        marks = []
        for col, subject in zip(mark_cols, SUBJECTS):
            with col:
                marks.append(st.number_input(subject, min_value=0.0, max_value=100.0, value=0.0, step=1.0))

        save = st.form_submit_button("💾 SAVE STUDENT", use_container_width=True)

    if save:
        if not name.strip() or not reg.strip():
            st.error("Enter student name and register number.")
        else:
            total = float(np.sum(marks))
            average = float(np.mean(marks))
            student = {
                "Name": name.strip(),
                "Register Number": reg.strip(),
                **dict(zip(SUBJECTS, marks)),
                "Total": total,
                "Average": round(average, 2),
                "Grade": calculate_grade(average),
                "Result": calculate_result(marks),
            }

            # Prevent duplicate register numbers.
            if not df.empty and reg.strip() in df["Register Number"].astype(str).values:
                st.error("A student with this register number already exists.")
            else:
                df = pd.concat([df, pd.DataFrame([student])], ignore_index=True)
                save_data(df)
                st.success(
                    f"Student added successfully! Total: {total:.0f} | "
                    f"Average: {average:.2f} | Grade: {student['Grade']} | "
                    f"Result: {student['Result']}"
                )

# -----------------------------
# View Students
# -----------------------------
elif page == "View Students":
    st.subheader("👥 Student Records")

    if df.empty:
        st.info("No student records available.")
    else:
        search = st.text_input("🔎 Search by name or register number")
        filtered = df.copy()
        if search.strip():
            q = search.strip().lower()
            filtered = filtered[
                filtered["Name"].astype(str).str.lower().str.contains(q, na=False)
                | filtered["Register Number"].astype(str).str.lower().str.contains(q, na=False)
            ]

        st.dataframe(filtered, use_container_width=True, hide_index=True)

        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
            filtered.to_excel(writer, index=False, sheet_name="Students")
        st.download_button(
            "⬇️ Download Excel",
            data=excel_buffer.getvalue(),
            file_name="students.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

# -----------------------------
# Performance Analysis
# -----------------------------
elif page == "Performance Analysis":
    st.subheader("📈 Performance Analysis")

    if df.empty:
        st.info("Add student data first.")
    else:
        avg = pd.to_numeric(df["Average"], errors="coerce")
        passed = int((df["Result"] == "PASS").sum())
        failed = int((df["Result"] == "FAIL").sum())

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Students", len(df))
        c2.metric("Overall Average", f"{avg.mean():.2f}")
        c3.metric("Highest Average", f"{avg.max():.2f}")
        c4.metric("Pass Percentage", f"{passed / len(df) * 100:.2f}%")

        highest = df.loc[avg.idxmax()]
        lowest = df.loc[avg.idxmin()]

        st.success(f"🏆 Highest Performer: {highest['Name']} — {highest['Average']:.2f}")
        st.warning(f"📉 Lowest Performer: {lowest['Name']} — {lowest['Average']:.2f}")

        st.subheader("Subject-wise Average")
        subject_avg = df[SUBJECTS].apply(pd.to_numeric, errors="coerce").mean().sort_values(ascending=False)
        st.bar_chart(subject_avg)

        st.subheader("Student Average Comparison")
        chart_df = df[["Name", "Average"]].copy().set_index("Name")
        st.bar_chart(chart_df)

        st.subheader("Result Distribution")
        result_counts = df["Result"].value_counts()
        st.dataframe(result_counts.rename("Students"), use_container_width=True)

# -----------------------------
# Generate Report
# -----------------------------
elif page == "Generate Report":
    st.subheader("📄 Generate Performance Report")

    if df.empty:
        st.info("Add student data first.")
    else:
        report = make_report(df)
        st.text_area("Report Preview", report, height=500)

        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"performance_report_{stamp}.txt"

        st.download_button(
            "⬇️ Download Report",
            data=report,
            file_name=filename,
            mime="text/plain",
            use_container_width=True,
        )

        st.success("Report is ready to download.")

st.caption("Smart Student Performance Analyzer • Streamlit deployment version")
