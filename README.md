# 💼 Project Budget & Expense Manager Pro

A high-utility, interactive financial dashboard built with **Python 3.14+**, **Streamlit**, and **Pandas**. This application is engineered for project managers and independent engineers to control allocation thresholds, track live expenditures, and execute dynamic multi-format exporting.

---

## 🛠️ Tech Stack & Key Architectures

*   **Core Engine:** Python 3.14+ & Pandas (Leveraging the latest runtime optimizations, structural ergonomics, and modern evaluation workflows).
*   **UI/UX Framework:** Streamlit (Wide-screen responsive interface, stateful UI rendering).
*   **Data Visualization:** Plotly Graph Objects (Interactive grouped bar charts with native toggles for Linear/Logarithmic scaling).
*   **Report Engineering:** OpenPyXL (Advanced custom Excel compilation featuring strict auto-fitted dimensions, cell borders, custom hex palettes, and context-aware numerical masks).

---

## 🔒 Portfolio Architecture Decision: The Demo Sandbox Mode

### 🌍 The Problem in Public Deployments:
In enterprise production environments, this application connects directly to centralized SQL databases or cloud storage engines (such as Google Sheets API) coupled with active authentication filters. However, deploying a public portfolio linked to a shared storage engine introduces major vulnerabilities: data clashing between concurrent global recruiters, malicious spam, and structural corruption of the demonstration charts.

### 💡 The Solution Implemented:
To showcase full functionality without sacrificing security or concurrent user experience, this version utilizes an **Isolated Stateful RAM Sandbox Strategy**:
1. **Preloaded Analytical Data:** Upon opening, the system instantiates a structured collection of mock engineering projects (`Apollo Drone Software`, `CyberShield Infrastructure`) so the analytics engine and Plotly charts are fully populated instantly.
2. **True State Isolation:** Every button clicked, transaction edited, or project deleted is written directly into that specific browser's `st.session_state`. 
3. **Global Immunity:** Recruiters worldwide can simultaneously stress-test the validation forms and CRUD control panels independently without seeing or altering each other's data footprints.

*Note: The structural authentication code for `verify_authentication()` and its user credentials layer are fully retained in the repository source code to prove production readiness, but the barrier is bypassed by default to grant instant portfolio validation.*

---

## 📥 Advanced Multi-Format Export Module

The application includes an injection layout for instant downloads, compiling formatted sheets on-the-fly:
*   **CSV & JSON:** Clean raw programmatic structures ready for external analytical environments.
*   **Styli-Formatted Excel (.xlsx):** Engineered with professional formatting matrices (`Segoe UI`, custom `1F497D` corporate headers, zebra-border parameters, and automated conditional formatting that applies absolute numerical padding `$#,##0.00` strictly to asset metrics).

---

## 🚀 How to Run Locally

1. Clone or download this repository subfolder.
2. Ensure you have Python 3.14+ installed, then install production dependencies:
   ```bash
   pip install streamlit pandas plotly openpyxl
   ```
3. Navigate to the project directory in your terminal:
   ```bash
   cd web-budget-manager
   ```
4. Boot up the local server engine using Streamlit:
   ```bash
   streamlit run bm_app.py
   ```