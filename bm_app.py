import streamlit as st
import pandas as pd
import datetime
from io import BytesIO

# 1. Page Configuration (Wide Mode)
st.set_page_config(page_title="Project Budget Tracker Pro", page_icon="💼", layout="wide")

# ==========================================
# 🔥 SECURITY SYSTEM (Login Screen - DEACTIVATED FOR PORTFOLIO ACCESS)
# ==========================================
CORRECT_USER = "admin"
CORRECT_PASSWORD = "inginer2026"

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = True  # Forced to True for recruiter instant access

def verify_authentication():
    if st.session_state["user_input"] == CORRECT_USER and st.session_state["pass_input"] == CORRECT_PASSWORD:
        st.session_state["authenticated"] = True
        del st.session_state["user_input"]
        del st.session_state["pass_input"]
    else:
        st.session_state["authenticated"] = False
        st.error("❌ Incorrect username or password! Please try again.")

if not st.session_state["authenticated"]:
    st.markdown("<h2 style='text-align: center;'>💼 Budget Manager Authentication</h2>", unsafe_allow_html=True)
    _, col_login, _ = st.columns([1, 1.5, 1])
    with col_login:
        with st.form("login_form"):
            st.text_input("Username:", key="user_input", placeholder="Enter your username")
            st.text_input("Password:", type="password", key="pass_input", placeholder="Enter your password")
            st.form_submit_button("Login", type="primary", use_container_width=True, on_click=verify_authentication)
    st.stop()


# ==========================================
# 💼 FULL-SCREEN HEADER WITH ECO-SYSTEM STATUS
# ==========================================
col_left_title, col_right_logout = st.columns([4, 1])

with col_left_title:
    st.title("💼 Budget & Expense Manager Pro")
    st.caption("Premium portfolio version running on an isolated sandbox Session RAM with preloaded demo data.")

with col_right_logout:
    st.write("")
    st.markdown(f"👤 Logged in as: **{CORRECT_USER}**")
    st.button("🔓 Log Out (Disabled)", use_container_width=True, disabled=True,
              help="Log out is disabled in Demo Mode to ensure continuous recruiter access.")

st.divider()


# ==========================================
# 🗄️ IN-MEMORY RAM DATA OASIS (Sandbox Storage)
# ==========================================
if "db_ram" not in st.session_state:
    mock_data = [
        {"id": 1, "Project": "Apollo Drone Software", "Total Budget (USD)": 45000.0, "Date": "2026-03-10", "Category": "Software Subscriptions / Cloud", "Amount Spent (USD)": 3200.0, "Description": "AWS Cloud Production Server Setup"},
        {"id": 2, "Project": "Apollo Drone Software", "Total Budget (USD)": 45000.0, "Date": "2026-04-15", "Category": "Subcontractors / Freelancers", "Amount Spent (USD)": 15000.0, "Description": "iOS App Core Bluetooth Architecture"},
        {"id": 3, "Project": "Apollo Drone Software", "Total Budget (USD)": 45000.0, "Date": "2026-05-20", "Category": "Marketing / Ads", "Amount Spent (USD)": 5000.0, "Description": "Google Ads Pre-Launch Campaign"},
        {"id": 4, "Project": "CyberShield Infrastructure", "Total Budget (USD)": 85000.0, "Date": "2026-02-11", "Category": "Equipment / Hardware", "Amount Spent (USD)": 42000.0, "Description": "Next-Gen Firewall Hardware Racks"},
        {"id": 5, "Project": "CyberShield Infrastructure", "Total Budget (USD)": 85000.0, "Date": "2026-05-01", "Category": "Software Subscriptions / Cloud", "Amount Spent (USD)": 8500.0, "Description": "Enterprise SIEM License Renewal"},
        {"id": 6, "Project": "EcoSmart EV Charger", "Total Budget (USD)": 12000.0, "Date": "2026-06-01", "Category": "Logistics / Transport", "Amount Spent (USD)": 1500.0, "Description": "Prototype Freight Shipping from Lab"},
        {"id": 7, "Project": "EcoSmart EV Charger", "Total Budget (USD)": 12000.0, "Date": "2026-06-14", "Category": "Others", "Amount Spent (USD)": 2400.0, "Description": "CE Safety Certification Fees"}
    ]
    st.session_state["db_ram"] = pd.DataFrame(mock_data)
    st.session_state["next_id"] = 8

def load_all_data():
    df = st.session_state["db_ram"].copy()
    if not df.empty:
        df = df.sort_values(by=["Project", "Date", "Category"], ascending=[True, True, True])
    return df

df_complete = load_all_data()

# --- 3. ADVANCED FILTERING ZONE WITH INTEGRATED CALLBACK UNDO ---
st.markdown("### 🔍 Select Projects for Dashboard")
if not df_complete.empty:
    project_options = list(df_complete["Project"].unique())

    if "filter_history" not in st.session_state:
        st.session_state["filter_history"] = [[]]

    current_saved_state = st.session_state["filter_history"][-1]

    def save_to_history():
        screen_selection = st.session_state["multiselect_key"]
        if screen_selection != st.session_state["filter_history"][-1]:
            st.session_state["filter_history"].append(screen_selection)

    def execute_undo():
        if len(st.session_state["filter_history"]) > 1:
            st.session_state["filter_history"].pop()
            st.session_state["multiselect_key"] = st.session_state["filter_history"][-1]

    col_filter, col_undo = st.columns([6, 1])
    with col_filter:
        selected_projects = st.multiselect(
            "Choose the projects you want to analyze:",
            options=project_options,
            default=current_saved_state,
            placeholder="Display all projects...",
            label_visibility="collapsed",
            key="multiselect_key",
            on_change=save_to_history
        )
    with col_undo:
        can_undo = len(st.session_state["filter_history"]) > 1
        st.button("↩️ Undo", use_container_width=True, disabled=not can_undo, on_click=execute_undo)

    if not selected_projects:
        df_filtered = df_complete
        dashboard_name = "All Active Projects"
    else:
        df_filtered = df_complete[df_complete["Project"].isin(selected_projects)]
        dashboard_name = ", ".join(selected_projects)
else:
    df_filtered = df_complete
    st.info("No projects entered in the system. Use the form below to initiate databases!")

st.divider()

# --- 4. FINANCIAL DASHBOARD ---
if not df_filtered.empty:
    st.header(f"📊 Financial Summary: {dashboard_name}")

    df_budgets = df_filtered.groupby("Project")["Total Budget (USD)"].last().reset_index()
    df_expenses = df_filtered.groupby("Project")["Amount Spent (USD)"].sum().reset_index()
    report = pd.merge(df_budgets, df_expenses, on="Project")
    report["Remaining Budget (USD)"] = report["Total Budget (USD)"] - report["Amount Spent (USD)"]
    report["Status"] = report["Remaining Budget (USD)"].apply(lambda x: "🟢 Within Budget" if x >= 0 else "🔴 Budget Exceeded")

    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Total Budget Pool", f"${report['Total Budget (USD)'].sum():,.2f}")
    col_m2.metric("Total Accumulated Spent", f"${report['Amount Spent (USD)'].sum():,.2f}")
    col_m3.metric("Net Remaining Balance", f"${report['Remaining Budget (USD)'].sum():,.2f}")

    st.dataframe(
        report, use_container_width=True, hide_index=True, height=180,
        column_config={
            "Total Budget (USD)": st.column_config.NumberColumn(format="$%,.2f"),
            "Amount Spent (USD)": st.column_config.NumberColumn(format="$%,.2f"),
            "Remaining Budget (USD)": st.column_config.NumberColumn(format="$%,.2f"),
            "Status": st.column_config.TextColumn(alignment="center")
        }
    )

    # ==========================================
    # 📥 INTEGRATED EXPORT ZONE
    # ==========================================
    col_csv, col_excel, col_json, _ = st.columns([1, 1.5, 1, 4])
    with col_csv:
        csv_data = df_filtered.drop(columns=["id"]).to_csv(index=False).encode('utf-8')
        st.download_button("📥 CSV", data=csv_data, file_name="project_report.csv", mime="text/csv", use_container_width=True)
    with col_excel:
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        from openpyxl.utils import get_column_letter
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df_filtered.drop(columns=["id"]).to_excel(writer, index=False, sheet_name='Financial_Report')
            workbook = writer.book
            worksheet = writer.sheets['Financial_Report']
            font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
            fill_header = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
            font_cells = Font(name="Segoe UI", size=11)
            align_center = Alignment(horizontal="center", vertical="center")
            align_left = Alignment(horizontal="left", vertical="center")
            thin_side = Side(border_style="thin", color="D9D9D9")
            cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
            for col_idx in range(1, worksheet.max_column + 1):
                cell = worksheet.cell(row=1, column=col_idx)
                cell.font = font_header
                cell.fill = fill_header
                cell.alignment = align_center
            for row in range(2, worksheet.max_row + 1):
                for col in range(1, worksheet.max_column + 1):
                    cell = worksheet.cell(row=row, column=col)
                    cell.font = font_cells
                    cell.border = cell_border
                    col_name = worksheet.cell(row=1, column=col).value
                    if "USD" in str(col_name) or "Total" in str(col_name) or "Amount" in str(col_name):
                        cell.number_format = '$#,##0.00'
                        cell.alignment = align_center
                    elif col_name in ["Date", "Status"]:
                        cell.alignment = align_center
                    else:
                        cell.alignment = align_left
            for col in worksheet.columns:
                max_len = 0
                col_letter = get_column_letter(col[0].column)
                for cell in col:
                    if cell.value:
                        val_str = str(cell.value)
                        if isinstance(cell.value, (int, float)): val_str = f"${cell.value:,.2f}"
                        if len(val_str) > max_len: max_len = len(val_str)
                worksheet.column_dimensions[col_letter].width = max(max_len + 4, 15)
        st.download_button("📥 Excel (.xlsx)", data=output.getvalue(), file_name="project_financial_report.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    with col_json:
        json_string = df_filtered.drop(columns=["id"]).to_json(orient="records", indent=4)
        st.download_button("📥 JSON", data=json_string, file_name="project_report.json", mime="application/json", use_container_width=True)

st.divider()

# --- 5. DATA INPUT & TRANSACTION FORM ---
col_left, col_right = st.columns(2)

with col_left:
    st.header("➕ Record New Expense")
    with st.form("project_form", clear_on_submit=True):
        new_project = st.text_input("Project / Client Name:", placeholder="e.g., Quantum Labs")
        total_budget = st.number_input("Total Allocated Budget (USD):", min_value=0.0, step=500.0)
        st.divider()
        date = st.date_input("Expense Date:", datetime.date.today())
        category = st.selectbox("Expense Category:", ["Software Subscriptions / Cloud", "Marketing / Ads", "Subcontractors / Freelancers", "Equipment / Hardware", "Logistics / Transport", "Others"])
        amount_spent = st.number_input("Amount Spent (USD):", min_value=0.0, step=50.0)
        description = st.text_input("Details / Justification:")

        if st.form_submit_button("Save to System RAM", type="primary", use_container_width=True):
            clean_name = new_project.strip()
            if not clean_name:
                st.error("Project name is required!")
            else:
                new_row = {"id": st.session_state["next_id"], "Project": clean_name, "Total Budget (USD)": total_budget, "Date": str(date), "Category": category, "Amount Spent (USD)": amount_spent, "Description": description}
                st.session_state["db_ram"] = pd.concat([st.session_state["db_ram"], pd.DataFrame([new_row])], ignore_index=True)
                st.session_state["next_id"] += 1
                st.success("Data injected into temporary session sandbox!")
                st.rerun()

with col_right:
    st.header("📈 Budget vs. Cost Visualization")
    if not df_filtered.empty:
        import plotly.graph_objects as go

        log_scale = st.checkbox("🔄 Enable Optimized Scale (Logarithmic) for vast variations", value=False)
        projects = report["Project"].tolist()
        budgets = report["Total Budget (USD)"].tolist()
        expenses = report["Amount Spent (USD)"].tolist()
        all_values = budgets + expenses
        max_value = max(all_values) if all_values else 100
        project_count = len(projects)
        chart_width = max(600, project_count * 200)

        fig = go.Figure()
        fig.add_trace(go.Bar(x=projects, y=budgets, name='Total Budget', marker_color='#1F4E78', text=budgets,
                             textposition='outside', textangle=-90, texttemplate='%{text:,.2f}',
                             textfont=dict(size=11, color="#1F4E78"), cliponaxis=False))
        fig.add_trace(go.Bar(x=projects, y=expenses, name='Amount Spent', marker_color='#ED7D31', text=expenses,
                             textposition='outside', textangle=-90, texttemplate='%{text:,.2f}',
                             textfont=dict(size=11, color="#ED7D31"), cliponaxis=False))

        axis_type = "log" if log_scale else "linear"
        if log_scale:
            yaxis_settings = dict(title="Value (USD)", type=axis_type)
        else:
            yaxis_settings = dict(title="Value (USD)", type=axis_type, range=[0, max_value * 1.35])

        fig.update_layout(barmode='group', height=360, width=chart_width, margin=dict(l=20, r=20, t=90, b=20),
                          legend=dict(orientation="h", yanchor="bottom", y=1.15, xanchor="right", x=1),
                          yaxis=yaxis_settings, uniformtext=dict(mode="show", minsize=11))
        with st.container(height=400):
            st.plotly_chart(fig, use_container_width=False)
    else:
        st.info("Add records to populate comparative matrices.")

# --- 6. CONTROL PANEL (EDIT & DELETE) ---
if not df_filtered.empty:
    st.divider()
    with st.expander("⚙️ Open Control Panel (Edit or Delete Sandbox Records)"):
        st.subheader("Selected Transaction History (Live Sorted View)")
        st.dataframe(
            df_filtered.drop(columns=["id"]), use_container_width=True, hide_index=True, height=200,
            column_config={"Total Budget (USD)": st.column_config.NumberColumn(format="$%,.2f"),
                           "Amount Spent (USD)": st.column_config.NumberColumn(format="$%,.2f")}
        )
        col_edit_project, col_edit_cost, col_delete = st.columns(3)

        with col_edit_project:
            st.markdown("##### 📝 Edit Project Budget")
            unique_projects = df_filtered["Project"].unique()
            p_edit = st.selectbox("Choose project:", unique_projects, key="p_edit")
            old_budget = float(df_filtered[df_filtered["Project"] == p_edit]["Total Budget (USD)"].iloc[0])
            new_budget = st.number_input("New total budget (USD):", min_value=0.0, value=old_budget, step=500.0)
            if st.button("Update Budget", type="primary", use_container_width=True):
                st.session_state["db_ram"].loc[
                    st.session_state["db_ram"]["Project"] == p_edit, "Total Budget (USD)"] = new_budget
                st.success("Budget updated in sandbox memory!")
                st.rerun()

        with col_edit_cost:
            st.markdown("##### ✏️ Modify Specific Expense")
            cost_options = {row["id"]: f"{row['Project']} | ${row['Amount Spent (USD)']} | {row['Description'][:12]}..."
                            for _, row in df_filtered.iterrows()}
            id_to_edit = st.selectbox("Choose expense to modify:", options=list(cost_options.keys()),
                                      format_func=lambda x: cost_options[x], key="id_edit_cost")
            current_data = df_filtered[df_filtered["id"] == id_to_edit].iloc[0]

            categories_list = ["Software Subscriptions / Cloud", "Marketing / Ads", "Subcontractors / Freelancers",
                               "Equipment / Hardware", "Logistics / Transport", "Others"]
            new_cat = st.selectbox("New category:", categories_list,
                                   index=categories_list.index(current_data["Category"]))
            new_amount = st.number_input("New amount (USD):", min_value=0.0,
                                         value=float(current_data["Amount Spent (USD)"]))
            new_desc = st.text_input("New description:", value=current_data["Description"])

            if st.button("Save Changes", type="primary", use_container_width=True):
                idx = st.session_state["db_ram"][st.session_state["db_ram"]["id"] == id_to_edit].index

                if not idx.empty:
                    idx_scalar = idx[0]
                    st.session_state["db_ram"].at[idx_scalar, "Category"] = new_cat
                    st.session_state["db_ram"].at[idx_scalar, "Amount Spent (USD)"] = new_amount
                    st.session_state["db_ram"].at[idx_scalar, "Description"] = new_desc

                    # SOLUȚIA MULTI-USER: Forțăm Streamlit să reseteze cache-ul vizual al selectbox-ului
                    if "id_edit_cost" in st.session_state:
                        del st.session_state["id_edit_cost"]

                    st.success("Expense modified in sandbox memory!")
                    st.rerun()
                else:
                    st.error("Transaction index not found in current sandbox session.")

        with col_delete:
            st.markdown("##### 🗑️ Delete Record")
            delete_options = {row["id"]: f"{row['Project']} | ${row['Amount Spent (USD)']}" for _, row in
                              df_filtered.iterrows()}
            id_to_delete = st.selectbox("Select expense to delete:", options=list(delete_options.keys()),
                                        format_func=lambda x: delete_options[x], key="id_delete_cost")
            st.warning("⚠️ Deletion is permanent for this session.")
            confirm_deletion = st.checkbox("Confirm absolute deletion", key="confirm_delete_check")
            if st.button("Delete Permanently", type="secondary", use_container_width=True,
                         disabled=not confirm_deletion):
                st.session_state["db_ram"] = st.session_state["db_ram"][
                    st.session_state["db_ram"]["id"] != id_to_delete]
                st.success("Record purged from sandbox!")
                st.rerun()

else:
    st.info("No data available for editing or deletion.")