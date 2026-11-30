"""Streamlit web application for AI Dataset & Model Training Management System (DBMS Project)."""

from __future__ import annotations

import datetime
import re

import pandas as pd
import streamlit as st

from db_connection import (
    execute_write,
    fetch_dataframe,
    initialize_database,
)
from ui_3d_assets import (
    clean_html,
    get_institutional_header_html,
    get_page_banner_html,
    get_portal_favicon,
    get_section_header_html,
    get_sidebar_brand_html,
    inject_academic_css,
    render_3d_system_topology,
)

# ---------------------------------------------------------------------------
# Page Configuration (must be the first Streamlit call; zero Unicode emojis)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Dataset & Model Training Management System | DBMS",
    page_icon=get_portal_favicon(),
    layout="wide",
)

# ---------------------------------------------------------------------------
# Domain Enum Constants (matching schema.sql)
# ---------------------------------------------------------------------------
SPECIALIZATIONS = [
    "Computer Vision",
    "NLP",
    "Robotics",
    "Multimodal",
    "Reinforcement Learning",
]
DATA_TYPES = [
    "Image",
    "Text",
    "Audio",
    "Video",
    "Tabular",
    "Sensor/LiDAR",
]
FRAMEWORKS = [
    "PyTorch",
    "TensorFlow",
    "JAX",
    "ONNX",
    "Scikit-Learn",
]
DEPLOYMENT_STATUSES = [
    "Approved",
    "Pending Review",
    "Rejected",
]

FORBIDDEN_SQL_KEYWORDS = (
    "DROP",
    "DELETE",
    "ALTER",
    "INSERT",
    "UPDATE",
    "TRUNCATE",
    "CREATE",
    "REPLACE",
    "RENAME",
    "GRANT",
    "REVOKE",
    "CALL",
    "SET",
    "LOCK",
    "UNLOCK",
)

NAVIGATION_PAGES = [
    "Dashboard Overview",
    "Engineers & AI Models",
    "Datasets & Class Labels",
    "Training Runs & Evaluations",
    "DBMS SQL Query Showcase",
]

# ---------------------------------------------------------------------------
# Pre-built DBMS Showcase Queries
# ---------------------------------------------------------------------------
SHOWCASE_QUERIES: dict[str, dict[str, str]] = {
    "1. Multi-Table INNER JOIN (4 Tables Joined)": {
        "description": (
            "Combines Training_Runs, Engineers, Datasets, and AI_Models to produce "
            "a complete experiment log across all core entities."
        ),
        "sql": """SELECT
    tr.run_id AS `Run ID`,
    e.full_name AS `Engineer`,
    e.specialization AS `Specialization`,
    d.dataset_name AS `Dataset`,
    d.data_type AS `Modality`,
    m.model_name AS `AI Model`,
    m.framework AS `Framework`,
    tr.epochs AS `Epochs`,
    tr.learning_rate AS `Learning Rate`,
    tr.batch_size AS `Batch Size`,
    tr.accuracy_percent AS `Accuracy (%)`,
    tr.run_date AS `Run Date`
FROM Training_Runs AS tr
INNER JOIN Engineers AS e ON tr.engineer_id = e.engineer_id
INNER JOIN Datasets AS d ON tr.dataset_id = d.dataset_id
INNER JOIN AI_Models AS m ON tr.model_id = m.model_id
ORDER BY tr.run_date DESC, tr.run_id DESC;""",
    },
    "2. Aggregation with GROUP BY & AVG/MAX (Performance per Framework)": {
        "description": (
            "Aggregates training runs by ML framework to compare run counts, "
            "average accuracy, and peak accuracy."
        ),
        "sql": """SELECT
    m.framework AS `Framework`,
    COUNT(tr.run_id) AS `Total Runs`,
    ROUND(AVG(tr.accuracy_percent), 2) AS `Avg Accuracy (%)`,
    MAX(tr.accuracy_percent) AS `Max Accuracy (%)`,
    MIN(tr.accuracy_percent) AS `Min Accuracy (%)`
FROM AI_Models AS m
INNER JOIN Training_Runs AS tr ON m.model_id = tr.model_id
GROUP BY m.framework
ORDER BY `Avg Accuracy (%)` DESC;""",
    },
    "3. Filtering Groups with HAVING (Engineers with Avg Accuracy > 85%)": {
        "description": (
            "Demonstrates group-level filtering using HAVING to list only engineers "
            "whose average training accuracy exceeds 85%."
        ),
        "sql": """SELECT
    e.engineer_id AS `Engineer ID`,
    e.full_name AS `Engineer Name`,
    e.specialization AS `Specialization`,
    COUNT(tr.run_id) AS `Runs Completed`,
    ROUND(AVG(tr.accuracy_percent), 2) AS `Average Accuracy (%)`
FROM Engineers AS e
INNER JOIN Training_Runs AS tr ON e.engineer_id = tr.engineer_id
GROUP BY e.engineer_id, e.full_name, e.specialization
HAVING AVG(tr.accuracy_percent) > 85.00
ORDER BY `Average Accuracy (%)` DESC;""",
    },
    "4. LEFT JOIN with COALESCE (Datasets Including Zero Runs)": {
        "description": (
            "Preserves every dataset -- including newly added datasets with zero "
            "training runs -- using LEFT JOIN and COALESCE."
        ),
        "sql": """SELECT
    d.dataset_id AS `Dataset ID`,
    d.dataset_name AS `Dataset Name`,
    d.data_type AS `Data Type`,
    d.size_gb AS `Size (GB)`,
    COUNT(tr.run_id) AS `Total Runs`,
    COALESCE(ROUND(AVG(tr.accuracy_percent), 2), 0.00) AS `Avg Accuracy (%)`,
    COALESCE(CAST(MAX(tr.run_date) AS CHAR), 'No Runs Yet') AS `Latest Run Date`
FROM Datasets AS d
LEFT JOIN Training_Runs AS tr ON d.dataset_id = tr.dataset_id
GROUP BY d.dataset_id, d.dataset_name, d.data_type, d.size_gb
ORDER BY `Total Runs` DESC, d.dataset_id ASC;""",
    },
    "5. Scalar Subquery (Runs Scoring Above Overall Database Average)": {
        "description": (
            "Uses a scalar subquery in the WHERE clause to isolate training runs "
            "whose accuracy beats the global average across all runs."
        ),
        "sql": """SELECT
    tr.run_id AS `Run ID`,
    m.model_name AS `AI Model`,
    d.dataset_name AS `Dataset`,
    e.full_name AS `Engineer`,
    tr.accuracy_percent AS `Run Accuracy (%)`,
    ROUND((SELECT AVG(accuracy_percent) FROM Training_Runs), 2) AS `Global Avg (%)`,
    ROUND(
        tr.accuracy_percent - (SELECT AVG(accuracy_percent) FROM Training_Runs),
        2
    ) AS `Delta vs Global Avg`
FROM Training_Runs AS tr
INNER JOIN AI_Models AS m ON tr.model_id = m.model_id
INNER JOIN Datasets AS d ON tr.dataset_id = d.dataset_id
INNER JOIN Engineers AS e ON tr.engineer_id = e.engineer_id
WHERE tr.accuracy_percent > (
    SELECT AVG(accuracy_percent)
    FROM Training_Runs
)
ORDER BY tr.accuracy_percent DESC;""",
    },
    "6. Deployment Audit Report (Approved Models with F1-Score > 0.85)": {
        "description": (
            "Joins evaluation governance records with training metadata to audit "
            "production-approved models meeting the F1 > 0.85 threshold."
        ),
        "sql": """SELECT
    me.eval_id AS `Eval ID`,
    tr.run_id AS `Run ID`,
    m.model_name AS `AI Model`,
    m.framework AS `Framework`,
    d.dataset_name AS `Dataset`,
    e.full_name AS `Lead Engineer`,
    me.f1_score AS `F1 Score`,
    me.test_loss AS `Test Loss`,
    me.deployment_status AS `Status`,
    me.evaluator_notes AS `Evaluator Notes`
FROM Model_Evaluations AS me
INNER JOIN Training_Runs AS tr ON me.run_id = tr.run_id
INNER JOIN AI_Models AS m ON tr.model_id = m.model_id
INNER JOIN Datasets AS d ON tr.dataset_id = d.dataset_id
INNER JOIN Engineers AS e ON tr.engineer_id = e.engineer_id
WHERE me.deployment_status = 'Approved'
  AND me.f1_score > 0.8500
ORDER BY me.f1_score DESC;""",
    },
}


# ---------------------------------------------------------------------------
# UI & Validation Helpers
# ---------------------------------------------------------------------------
def show_flash_message() -> None:
    """Display and clear any queued status banner after a rerun."""
    flash = st.session_state.pop("flash_message", None)
    if flash:
        kind, text = flash
        if kind == "success":
            st.success(text)
        elif kind == "warning":
            st.warning(text)
        elif kind == "error":
            st.error(text)
        else:
            st.info(text)


def set_flash_message(kind: str, text: str) -> None:
    """Queue a status message across st.rerun()."""
    st.session_state["flash_message"] = (kind, text)


def validate_readonly_select(raw_sql: str) -> tuple[bool, str]:
    """Ensure a custom SQL query is a single read-only SELECT/WITH statement."""
    cleaned = raw_sql.strip()
    if not cleaned:
        return False, "Please enter a SQL SELECT query."

    # Strip SQL comments (-- line comments and /* block comments */)
    no_block_comments = re.sub(r"/\*.*?\*/", " ", cleaned, flags=re.DOTALL)
    no_comments = re.sub(r"--[^\n]*", " ", no_block_comments).strip()

    # Allow a single optional trailing semicolon, reject multi-statement batches
    if no_comments.endswith(";"):
        no_comments = no_comments[:-1].strip()
    if ";" in no_comments:
        return False, "Multiple SQL statements are not allowed in the read-only runner."

    upper_sql = no_comments.upper()
    if not (upper_sql.startswith("SELECT") or upper_sql.startswith("WITH")):
        return False, "Only read-only SELECT (or CTE WITH ... SELECT) queries are allowed."

    # Strip string literals before checking for forbidden write/DDL keywords
    no_strings = re.sub(r"'([^'\\]|\\.)*'|\"([^\"\\]|\\.)*\"", " ", upper_sql)
    for kw in FORBIDDEN_SQL_KEYWORDS:
        if re.search(rf"\b{kw}\b", no_strings):
            return False, f"Blocked keyword '{kw}': this runner is strictly read-only."

    return True, no_comments


def format_option_label(row: pd.Series, name_col: str, id_col: str) -> str:
    """Format dropdown option text as 'Name (ID: X)'."""
    return f"{row[name_col]} (ID: {int(row[id_col])})"


def render_institutional_header() -> None:
    """Render minified top institutional banner with 3D database cylinder."""
    st.markdown(clean_html(get_institutional_header_html()), unsafe_allow_html=True)


def render_sidebar_brand() -> None:
    """Render minified sidebar database badge with 3D database cylinder."""
    st.sidebar.markdown(clean_html(get_sidebar_brand_html()), unsafe_allow_html=True)


def render_page_banner(icon_key: str, title: str, subtitle: str) -> None:
    """Render minified page banner with 3D isometric SVG icon."""
    st.markdown(
        clean_html(get_page_banner_html(icon_key, title, subtitle)),
        unsafe_allow_html=True,
    )


def render_section_header(icon_key: str, title: str) -> None:
    """Render minified section header with 3D isometric SVG icon."""
    st.markdown(
        clean_html(get_section_header_html(icon_key, title)),
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Page 1: Dashboard Overview
# ---------------------------------------------------------------------------
def render_dashboard_page() -> None:
    """Render KPI metrics, interactive 3D topology, accuracy chart, and master table."""
    render_page_banner(
        "dashboard",
        "Dashboard Overview",
        "Real-time summary of curated datasets, AI architectures, training experiments, "
        "and evaluation governance.",
    )

    kpi_df = fetch_dataframe(
        """
        SELECT
            (SELECT COUNT(*) FROM Datasets) AS total_datasets,
            (SELECT COUNT(*) FROM AI_Models) AS total_models,
            (SELECT COUNT(*) FROM Training_Runs) AS total_runs,
            (SELECT MAX(accuracy_percent) FROM Training_Runs) AS highest_accuracy
        """
    )

    row = kpi_df.iloc[0]
    total_datasets = int(row["total_datasets"])
    total_models = int(row["total_models"])
    total_runs = int(row["total_runs"])
    highest_acc = row["highest_accuracy"]
    highest_acc_display = (
        f"{float(highest_acc):.2f}%" if pd.notna(highest_acc) else "N/A"
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total Datasets", total_datasets, border=True)
    with c2:
        st.metric("Total AI Models", total_models, border=True)
    with c3:
        st.metric("Total Training Runs", total_runs, border=True)
    with c4:
        st.metric("Highest Accuracy (%)", highest_acc_display, border=True)

    render_section_header("dashboard", "Interactive 3D Relational & Neural Topology")
    render_3d_system_topology(total_datasets, total_models, total_runs)

    render_section_header("engineers", "Average Accuracy (%) by AI Model")
    chart_df = fetch_dataframe(
        """
        SELECT
            m.model_name AS `AI Model`,
            COALESCE(ROUND(AVG(tr.accuracy_percent), 2), 0.00) AS `Average Accuracy (%)`
        FROM AI_Models AS m
        LEFT JOIN Training_Runs AS tr ON m.model_id = tr.model_id
        GROUP BY m.model_id, m.model_name
        ORDER BY `Average Accuracy (%)` DESC
        """
    )
    if chart_df.empty:
        st.info("No AI models available yet to plot.")
    else:
        chart_df["Average Accuracy (%)"] = pd.to_numeric(
            chart_df["Average Accuracy (%)"], errors="coerce"
        ).fillna(0.0)
        st.bar_chart(
            chart_df,
            x="AI Model",
            y="Average Accuracy (%)",
            width="stretch",
        )

    render_section_header("database", "Master Training Runs Registry")
    master_df = fetch_dataframe(
        """
        SELECT
            tr.run_id AS `Run ID`,
            e.full_name AS `Engineer Name`,
            d.dataset_name AS `Dataset Name`,
            m.model_name AS `Model Name`,
            tr.epochs AS `Epochs`,
            tr.learning_rate AS `Learning Rate`,
            tr.batch_size AS `Batch Size`,
            tr.accuracy_percent AS `Accuracy (%)`,
            tr.run_date AS `Run Date`,
            COALESCE(me.deployment_status, 'Not Evaluated') AS `Deployment Status`
        FROM Training_Runs AS tr
        INNER JOIN Engineers AS e ON tr.engineer_id = e.engineer_id
        INNER JOIN Datasets AS d ON tr.dataset_id = d.dataset_id
        INNER JOIN AI_Models AS m ON tr.model_id = m.model_id
        LEFT JOIN Model_Evaluations AS me ON tr.run_id = me.run_id
        ORDER BY tr.run_id DESC
        """
    )
    st.dataframe(master_df, width="stretch", hide_index=True)


# ---------------------------------------------------------------------------
# Page 2: Engineers & AI Models (CRUD)
# ---------------------------------------------------------------------------
def render_engineers_models_page() -> None:
    """Render CRUD tabs for Engineers and AI_Models."""
    render_page_banner(
        "engineers",
        "Engineers & AI Models",
        "Manage research personnel and model architectures. Foreign key constraints "
        "protect referenced records from accidental deletion.",
    )

    tab_eng, tab_mod = st.tabs(["Engineers", "AI Models"])

    # --- Tab 1: Engineers ---
    with tab_eng:
        col_form, col_list = st.columns([1, 2], gap="large")

        with col_form:
            render_section_header("engineers", "Add Engineer")
            with st.form("add_engineer_form", clear_on_submit=True):
                full_name = st.text_input("Full Name *", placeholder="e.g., Ari Hawrami")
                email = st.text_input("Email *", placeholder="e.g., ari.hawrami@ai-lab.edu")
                specialization = st.selectbox("Specialization *", SPECIALIZATIONS)
                joined_date = st.date_input("Joined Date *", value=datetime.date.today())
                submitted = st.form_submit_button("Add Engineer", type="primary", width="stretch")

                if submitted:
                    if not full_name.strip() or not email.strip():
                        st.error("Full Name and Email are required.")
                    else:
                        ok, msg = execute_write(
                            """
                            INSERT INTO Engineers (full_name, email, specialization, joined_date)
                            VALUES (%s, %s, %s, %s)
                            """,
                            (full_name.strip(), email.strip(), specialization, joined_date),
                        )
                        if ok:
                            set_flash_message("success", f"Added engineer '{full_name.strip()}'.")
                            st.rerun()
                        else:
                            st.error(msg)

        with col_list:
            render_section_header("database", "Registered Engineers")
            eng_df = fetch_dataframe(
                """
                SELECT
                    engineer_id AS `ID`,
                    full_name AS `Full Name`,
                    email AS `Email`,
                    specialization AS `Specialization`,
                    joined_date AS `Joined Date`
                FROM Engineers
                ORDER BY engineer_id
                """
            )
            st.dataframe(eng_df, width="stretch", hide_index=True)

            render_section_header("engineers", "Delete Engineer")
            if eng_df.empty:
                st.info("No engineers available to delete.")
            else:
                options = {
                    format_option_label(r, "Full Name", "ID"): int(r["ID"])
                    for _, r in eng_df.iterrows()
                }
                selected_label = st.selectbox(
                    "Select Engineer to Delete",
                    list(options.keys()),
                    key="delete_engineer_select",
                )
                if st.button("Delete Selected Engineer", key="delete_engineer_btn"):
                    ok, msg = execute_write(
                        "DELETE FROM Engineers WHERE engineer_id = %s",
                        (options[selected_label],),
                    )
                    if ok:
                        set_flash_message("success", f"Deleted {selected_label}.")
                        st.rerun()
                    else:
                        st.warning(msg)

    # --- Tab 2: AI Models ---
    with tab_mod:
        col_form, col_list = st.columns([1, 2], gap="large")

        with col_form:
            render_section_header("dashboard", "Add AI Model")
            with st.form("add_model_form", clear_on_submit=True):
                model_name = st.text_input("Model Name *", placeholder="e.g., ViT-Base-16")
                architecture_family = st.text_input(
                    "Architecture Family *", placeholder="e.g., Vision Transformer"
                )
                framework = st.selectbox("Framework *", FRAMEWORKS)
                parameters_millions = st.number_input(
                    "Parameters (Millions) *",
                    min_value=0.01,
                    value=86.60,
                    step=1.0,
                    format="%.2f",
                )
                submitted = st.form_submit_button("Add AI Model", type="primary", width="stretch")

                if submitted:
                    if not model_name.strip() or not architecture_family.strip():
                        st.error("Model Name and Architecture Family are required.")
                    else:
                        ok, msg = execute_write(
                            """
                            INSERT INTO AI_Models
                                (model_name, architecture_family, framework, parameters_millions)
                            VALUES (%s, %s, %s, %s)
                            """,
                            (
                                model_name.strip(),
                                architecture_family.strip(),
                                framework,
                                float(parameters_millions),
                            ),
                        )
                        if ok:
                            set_flash_message("success", f"Added AI model '{model_name.strip()}'.")
                            st.rerun()
                        else:
                            st.error(msg)

        with col_list:
            render_section_header("database", "Registered AI Models")
            mod_df = fetch_dataframe(
                """
                SELECT
                    model_id AS `ID`,
                    model_name AS `Model Name`,
                    architecture_family AS `Architecture Family`,
                    framework AS `Framework`,
                    parameters_millions AS `Parameters (M)`
                FROM AI_Models
                ORDER BY model_id
                """
            )
            st.dataframe(mod_df, width="stretch", hide_index=True)

            render_section_header("dashboard", "Delete AI Model")
            if mod_df.empty:
                st.info("No AI models available to delete.")
            else:
                options = {
                    format_option_label(r, "Model Name", "ID"): int(r["ID"])
                    for _, r in mod_df.iterrows()
                }
                selected_label = st.selectbox(
                    "Select AI Model to Delete",
                    list(options.keys()),
                    key="delete_model_select",
                )
                if st.button("Delete Selected AI Model", key="delete_model_btn"):
                    ok, msg = execute_write(
                        "DELETE FROM AI_Models WHERE model_id = %s",
                        (options[selected_label],),
                    )
                    if ok:
                        set_flash_message("success", f"Deleted {selected_label}.")
                        st.rerun()
                    else:
                        st.warning(msg)


# ---------------------------------------------------------------------------
# Page 3: Datasets & Class Labels (1-to-Many CRUD)
# ---------------------------------------------------------------------------
def render_datasets_labels_page() -> None:
    """Render 1-to-many Dataset creation/summary and Data_Labels management."""
    render_page_banner(
        "datasets",
        "Datasets & Class Labels",
        "Manage datasets and their class label distributions (1-to-Many relationship "
        "with composite uniqueness on dataset and label name).",
    )

    eng_df = fetch_dataframe(
        "SELECT engineer_id, full_name FROM Engineers ORDER BY engineer_id"
    )
    datasets_summary_df = fetch_dataframe(
        """
        SELECT
            d.dataset_id AS `ID`,
            d.dataset_name AS `Dataset Name`,
            d.data_type AS `Data Type`,
            d.size_gb AS `Size (GB)`,
            d.source_origin AS `Source Origin`,
            e.full_name AS `Created By`,
            COUNT(dl.label_id) AS `Total Labels`,
            COALESCE(SUM(dl.sample_count), 0) AS `Total Samples`
        FROM Datasets AS d
        INNER JOIN Engineers AS e ON d.created_by = e.engineer_id
        LEFT JOIN Data_Labels AS dl ON d.dataset_id = dl.dataset_id
        GROUP BY
            d.dataset_id,
            d.dataset_name,
            d.data_type,
            d.size_gb,
            d.source_origin,
            e.full_name
        ORDER BY d.dataset_id
        """
    )

    # --- Section 1: Datasets ---
    render_section_header("datasets", "1. Datasets Registry")
    col_ds_form, col_ds_table = st.columns([1, 2], gap="large")

    with col_ds_form:
        st.markdown("**Create New Dataset**")
        if eng_df.empty:
            st.warning("Create at least one Engineer before adding a dataset.")
        else:
            eng_options = {
                format_option_label(r, "full_name", "engineer_id"): int(r["engineer_id"])
                for _, r in eng_df.iterrows()
            }
            with st.form("create_dataset_form", clear_on_submit=True):
                ds_name = st.text_input(
                    "Dataset Name *", placeholder="e.g., Sulaymaniyah Satellite Parcels"
                )
                ds_type = st.selectbox("Data Type *", DATA_TYPES)
                ds_size = st.number_input(
                    "Size (GB) *", min_value=0.01, value=12.50, step=0.5, format="%.2f"
                )
                ds_origin = st.text_input(
                    "Source Origin *", placeholder="e.g., University Remote Sensing Lab"
                )
                creator_label = st.selectbox("Created By (Engineer) *", list(eng_options.keys()))
                submitted = st.form_submit_button(
                    "Create Dataset", type="primary", width="stretch"
                )

                if submitted:
                    if not ds_name.strip() or not ds_origin.strip():
                        st.error("Dataset Name and Source Origin are required.")
                    else:
                        ok, msg = execute_write(
                            """
                            INSERT INTO Datasets
                                (dataset_name, data_type, size_gb, source_origin, created_by)
                            VALUES (%s, %s, %s, %s, %s)
                            """,
                            (
                                ds_name.strip(),
                                ds_type,
                                float(ds_size),
                                ds_origin.strip(),
                                eng_options[creator_label],
                            ),
                        )
                        if ok:
                            set_flash_message("success", f"Created dataset '{ds_name.strip()}'.")
                            st.rerun()
                        else:
                            st.error(msg)

    with col_ds_table:
        st.markdown("**Datasets & Label Aggregates (LEFT JOIN + GROUP BY)**")
        st.dataframe(datasets_summary_df, width="stretch", hide_index=True)

    st.divider()

    # --- Section 2: Class Labels ---
    render_section_header("datasets", "2. Class Labels (Data_Labels)")
    if datasets_summary_df.empty:
        st.info("Create a dataset first to manage class labels.")
        return

    ds_options = {
        format_option_label(r, "Dataset Name", "ID"): int(r["ID"])
        for _, r in datasets_summary_df.iterrows()
    }

    col_lbl_form, col_lbl_view = st.columns([1, 2], gap="large")

    with col_lbl_form:
        st.markdown("**Add or Update Class Label**")
        action_mode = st.radio(
            "Operation",
            ["Add New Label", "Update Existing Label"],
            horizontal=True,
            key="label_action_mode",
        )

        if action_mode == "Add New Label":
            with st.form("add_label_form", clear_on_submit=True):
                target_ds_label = st.selectbox("Dataset *", list(ds_options.keys()))
                new_label_name = st.text_input(
                    "Label Name *", placeholder="e.g., Stop Sign"
                )
                new_sample_count = st.number_input(
                    "Sample Count *", min_value=0, value=1000, step=50
                )
                submitted = st.form_submit_button(
                    "Add Class Label", type="primary", width="stretch"
                )

                if submitted:
                    if not new_label_name.strip():
                        st.error("Label Name is required.")
                    else:
                        ok, msg = execute_write(
                            """
                            INSERT INTO Data_Labels (dataset_id, label_name, sample_count)
                            VALUES (%s, %s, %s)
                            """,
                            (
                                ds_options[target_ds_label],
                                new_label_name.strip(),
                                int(new_sample_count),
                            ),
                        )
                        if ok:
                            set_flash_message(
                                "success",
                                f"Added label '{new_label_name.strip()}' to {target_ds_label}.",
                            )
                            st.rerun()
                        else:
                            st.error(msg)
        else:
            target_ds_label = st.selectbox(
                "Dataset *", list(ds_options.keys()), key="update_lbl_ds"
            )
            target_ds_id = ds_options[target_ds_label]
            existing_labels_df = fetch_dataframe(
                """
                SELECT label_id, label_name, sample_count
                FROM Data_Labels
                WHERE dataset_id = %s
                ORDER BY label_name
                """,
                (target_ds_id,),
            )
            if existing_labels_df.empty:
                st.info("This dataset has no labels yet. Switch to 'Add New Label'.")
            else:
                label_map = {
                    f"{r['label_name']} (ID: {int(r['label_id'])})": r
                    for _, r in existing_labels_df.iterrows()
                }
                chosen_lbl_key = st.selectbox(
                    "Select Existing Label", list(label_map.keys())
                )
                chosen_row = label_map[chosen_lbl_key]

                with st.form("update_label_form"):
                    updated_name = st.text_input(
                        "Label Name *", value=str(chosen_row["label_name"])
                    )
                    updated_count = st.number_input(
                        "Sample Count *",
                        min_value=0,
                        value=int(chosen_row["sample_count"]),
                        step=50,
                    )
                    submitted = st.form_submit_button(
                        "Update Class Label", type="primary", width="stretch"
                    )

                    if submitted:
                        if not updated_name.strip():
                            st.error("Label Name cannot be empty.")
                        else:
                            ok, msg = execute_write(
                                """
                                UPDATE Data_Labels
                                SET label_name = %s, sample_count = %s
                                WHERE label_id = %s
                                """,
                                (
                                    updated_name.strip(),
                                    int(updated_count),
                                    int(chosen_row["label_id"]),
                                ),
                            )
                            if ok:
                                set_flash_message(
                                    "success",
                                    f"Updated label '{updated_name.strip()}' (ID: {int(chosen_row['label_id'])}).",
                                )
                                st.rerun()
                            else:
                                st.error(msg)

    with col_lbl_view:
        st.markdown("**Filterable Class Label Viewer**")
        filter_choices = {"All Datasets": None, **ds_options}
        selected_filter = st.selectbox(
            "Filter by Dataset", list(filter_choices.keys()), key="label_viewer_filter"
        )
        selected_filter_id = filter_choices[selected_filter]

        if selected_filter_id is None:
            labels_df = fetch_dataframe(
                """
                SELECT
                    dl.label_id AS `Label ID`,
                    d.dataset_name AS `Dataset Name`,
                    dl.label_name AS `Label Name`,
                    dl.sample_count AS `Sample Count`
                FROM Data_Labels AS dl
                INNER JOIN Datasets AS d ON dl.dataset_id = d.dataset_id
                ORDER BY d.dataset_id, dl.label_name
                """
            )
        else:
            labels_df = fetch_dataframe(
                """
                SELECT
                    dl.label_id AS `Label ID`,
                    d.dataset_name AS `Dataset Name`,
                    dl.label_name AS `Label Name`,
                    dl.sample_count AS `Sample Count`
                FROM Data_Labels AS dl
                INNER JOIN Datasets AS d ON dl.dataset_id = d.dataset_id
                WHERE dl.dataset_id = %s
                ORDER BY dl.label_name
                """,
                (selected_filter_id,),
            )

        st.dataframe(labels_df, width="stretch", hide_index=True)


# ---------------------------------------------------------------------------
# Page 4: Training Runs & Evaluations (Full CRUD)
# ---------------------------------------------------------------------------
def render_training_runs_page() -> None:
    """Render Create, Update & Evaluate, and Delete tabs for Training_Runs."""
    render_page_banner(
        "training",
        "Training Runs & Evaluations",
        "Log new experiments, tune or evaluate existing runs (1:1 Model_Evaluations), "
        "and demonstrate ON DELETE CASCADE behavior.",
    )

    tab_create, tab_update_eval, tab_delete = st.tabs(
        ["Create Training Run", "Update & Evaluate", "Delete Training Run"]
    )

    # --- Create Tab ---
    with tab_create:
        render_section_header("training", "Log a New Training Experiment")
        eng_df = fetch_dataframe("SELECT engineer_id, full_name FROM Engineers ORDER BY engineer_id")
        ds_df = fetch_dataframe("SELECT dataset_id, dataset_name FROM Datasets ORDER BY dataset_id")
        mod_df = fetch_dataframe("SELECT model_id, model_name FROM AI_Models ORDER BY model_id")

        if eng_df.empty or ds_df.empty or mod_df.empty:
            st.warning(
                "At least one Engineer, Dataset, and AI Model are required to log a training run."
            )
        else:
            eng_opts = {
                format_option_label(r, "full_name", "engineer_id"): int(r["engineer_id"])
                for _, r in eng_df.iterrows()
            }
            ds_opts = {
                format_option_label(r, "dataset_name", "dataset_id"): int(r["dataset_id"])
                for _, r in ds_df.iterrows()
            }
            mod_opts = {
                format_option_label(r, "model_name", "model_id"): int(r["model_id"])
                for _, r in mod_df.iterrows()
            }

            with st.form("create_run_form", clear_on_submit=True):
                c1, c2, c3 = st.columns(3)
                with c1:
                    sel_eng = st.selectbox("Engineer *", list(eng_opts.keys()))
                with c2:
                    sel_ds = st.selectbox("Dataset *", list(ds_opts.keys()))
                with c3:
                    sel_mod = st.selectbox("AI Model *", list(mod_opts.keys()))

                c4, c5, c6 = st.columns(3)
                with c4:
                    epochs = st.slider("Epochs *", min_value=1, max_value=1000, value=50)
                with c5:
                    learning_rate = st.number_input(
                        "Learning Rate *",
                        min_value=0.000001,
                        max_value=1.000000,
                        value=0.001000,
                        step=0.000100,
                        format="%.6f",
                    )
                with c6:
                    batch_size = st.number_input(
                        "Batch Size *", min_value=1, value=32, step=1
                    )

                c7, c8 = st.columns(2)
                with c7:
                    accuracy_percent = st.slider(
                        "Accuracy (%) *",
                        min_value=0.00,
                        max_value=100.00,
                        value=90.00,
                        step=0.05,
                    )
                with c8:
                    run_date = st.date_input("Run Date *", value=datetime.date.today())

                submitted = st.form_submit_button(
                    "Log Training Run", type="primary", width="stretch"
                )
                if submitted:
                    ok, msg = execute_write(
                        """
                        INSERT INTO Training_Runs
                            (engineer_id, dataset_id, model_id, epochs,
                             learning_rate, batch_size, accuracy_percent, run_date)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """,
                        (
                            eng_opts[sel_eng],
                            ds_opts[sel_ds],
                            mod_opts[sel_mod],
                            int(epochs),
                            float(learning_rate),
                            int(batch_size),
                            float(accuracy_percent),
                            run_date,
                        ),
                    )
                    if ok:
                        set_flash_message("success", "Training run logged successfully.")
                        st.rerun()
                    else:
                        st.error(msg)

    # Fetch runs for Update/Evaluate & Delete tabs
    runs_df = fetch_dataframe(
        """
        SELECT
            tr.run_id,
            e.full_name AS engineer_name,
            d.dataset_name,
            m.model_name,
            tr.epochs,
            tr.learning_rate,
            tr.batch_size,
            tr.accuracy_percent,
            tr.run_date,
            me.eval_id,
            me.test_loss,
            me.f1_score,
            me.deployment_status,
            me.evaluator_notes
        FROM Training_Runs AS tr
        INNER JOIN Engineers AS e ON tr.engineer_id = e.engineer_id
        INNER JOIN Datasets AS d ON tr.dataset_id = d.dataset_id
        INNER JOIN AI_Models AS m ON tr.model_id = m.model_id
        LEFT JOIN Model_Evaluations AS me ON tr.run_id = me.run_id
        ORDER BY tr.run_id DESC
        """
    )

    run_label_map: dict[str, pd.Series] = {}
    for _, r in runs_df.iterrows():
        lbl = (
            f"Run #{int(r['run_id'])} - {r['model_name']} on {r['dataset_name']} "
            f"({float(r['accuracy_percent']):.2f}%)"
        )
        run_label_map[lbl] = r

    # --- Update & Evaluate Tab ---
    with tab_update_eval:
        if runs_df.empty:
            st.info("No training runs found. Log one in the 'Create Training Run' tab.")
        else:
            selected_run_lbl = st.selectbox(
                "Select Training Run", list(run_label_map.keys()), key="eval_run_select"
            )
            run_row = run_label_map[selected_run_lbl]
            run_id = int(run_row["run_id"])

            col_upd, col_eval = st.columns(2, gap="large")

            with col_upd:
                render_section_header("training", "Update Run Parameters")
                with st.form(f"update_run_form_{run_id}"):
                    new_epochs = st.number_input(
                        "Epochs",
                        min_value=1,
                        max_value=1000,
                        value=int(run_row["epochs"]),
                        step=1,
                    )
                    new_acc = st.number_input(
                        "Accuracy (%)",
                        min_value=0.00,
                        max_value=100.00,
                        value=float(run_row["accuracy_percent"]),
                        step=0.05,
                        format="%.2f",
                    )
                    upd_sub = st.form_submit_button(
                        "Update Training Run", type="primary", width="stretch"
                    )
                    if upd_sub:
                        ok, msg = execute_write(
                            """
                            UPDATE Training_Runs
                            SET epochs = %s, accuracy_percent = %s
                            WHERE run_id = %s
                            """,
                            (int(new_epochs), float(new_acc), run_id),
                        )
                        if ok:
                            set_flash_message(
                                "success", f"Updated Run #{run_id} epochs and accuracy."
                            )
                            st.rerun()
                        else:
                            st.error(msg)

            with col_eval:
                has_eval = pd.notna(run_row["eval_id"])
                render_section_header(
                    "dashboard",
                    "Update Model Evaluation" if has_eval else "Add Model Evaluation",
                )
                default_loss = float(run_row["test_loss"]) if has_eval else 0.2500
                default_f1 = float(run_row["f1_score"]) if has_eval else 0.9000
                default_status = (
                    str(run_row["deployment_status"]) if has_eval else "Pending Review"
                )
                default_notes = (
                    str(run_row["evaluator_notes"])
                    if has_eval and pd.notna(run_row["evaluator_notes"])
                    else ""
                )

                with st.form(f"eval_run_form_{run_id}"):
                    test_loss = st.number_input(
                        "Test Loss *",
                        min_value=0.0,
                        value=default_loss,
                        step=0.01,
                        format="%.4f",
                    )
                    f1_score = st.number_input(
                        "F1 Score *",
                        min_value=0.0000,
                        max_value=1.0000,
                        value=default_f1,
                        step=0.0050,
                        format="%.4f",
                    )
                    deployment_status = st.selectbox(
                        "Deployment Status *",
                        DEPLOYMENT_STATUSES,
                        index=DEPLOYMENT_STATUSES.index(default_status)
                        if default_status in DEPLOYMENT_STATUSES
                        else 1,
                    )
                    evaluator_notes = st.text_area(
                        "Evaluator Notes", value=default_notes, height=100
                    )
                    eval_sub = st.form_submit_button(
                        "Save Evaluation", type="primary", width="stretch"
                    )
                    if eval_sub:
                        if has_eval:
                            ok, msg = execute_write(
                                """
                                UPDATE Model_Evaluations
                                SET test_loss = %s,
                                    f1_score = %s,
                                    deployment_status = %s,
                                    evaluator_notes = %s
                                WHERE run_id = %s
                                """,
                                (
                                    float(test_loss),
                                    float(f1_score),
                                    deployment_status,
                                    evaluator_notes.strip() or None,
                                    run_id,
                                ),
                            )
                        else:
                            ok, msg = execute_write(
                                """
                                INSERT INTO Model_Evaluations
                                    (run_id, test_loss, f1_score, deployment_status, evaluator_notes)
                                VALUES (%s, %s, %s, %s, %s)
                                """,
                                (
                                    run_id,
                                    float(test_loss),
                                    float(f1_score),
                                    deployment_status,
                                    evaluator_notes.strip() or None,
                                ),
                            )
                        if ok:
                            set_flash_message(
                                "success", f"Saved evaluation for Run #{run_id}."
                            )
                            st.rerun()
                        else:
                            st.error(msg)

    # --- Delete Tab ---
    with tab_delete:
        render_section_header("training", "Remove Training Run (ON DELETE CASCADE)")
        if runs_df.empty:
            st.info("No training runs available to delete.")
        else:
            del_run_lbl = st.selectbox(
                "Select Training Run to Delete",
                list(run_label_map.keys()),
                key="del_run_select",
            )
            del_row = run_label_map[del_run_lbl]
            del_run_id = int(del_row["run_id"])
            linked_eval_id = del_row["eval_id"]

            if pd.notna(linked_eval_id):
                st.info(
                    f"Run #{del_run_id} is linked to `Model_Evaluations` record "
                    f"**Eval ID #{int(linked_eval_id)}** (Status: `{del_row['deployment_status']}`). "
                    "Deleting this training run will trigger `ON DELETE CASCADE` and "
                    "automatically remove its linked evaluation record."
                )
            else:
                st.info(
                    f"Run #{del_run_id} currently has no linked `Model_Evaluations` row."
                )

            if st.button("Delete Training Run", type="primary", key="delete_run_btn"):
                ok, msg = execute_write(
                    "DELETE FROM Training_Runs WHERE run_id = %s", (del_run_id,)
                )
                if ok:
                    cascade_note = (
                        f" Linked Model_Evaluations row (Eval ID #{int(linked_eval_id)}) "
                        "was automatically removed via ON DELETE CASCADE."
                        if pd.notna(linked_eval_id)
                        else ""
                    )
                    set_flash_message(
                        "success", f"Deleted Training Run #{del_run_id}.{cascade_note}"
                    )
                    st.rerun()
                else:
                    st.error(msg)


# ---------------------------------------------------------------------------
# Page 5: DBMS SQL Query Showcase
# ---------------------------------------------------------------------------
def render_sql_showcase_page() -> None:
    """Render 6 pre-built relational SQL queries and a read-only custom runner."""
    render_page_banner(
        "database",
        "DBMS SQL Query Showcase",
        "Inspect relational SQL concepts (multi-table JOINs, GROUP BY aggregations, "
        "HAVING filters, LEFT JOIN + COALESCE, scalar subqueries, and audit views) "
        "with live MySQL results.",
    )

    render_section_header("database", "Pre-Built Relational SQL Queries")
    query_title = st.selectbox(
        "Select a Pre-Built Relational Query", list(SHOWCASE_QUERIES.keys())
    )
    selected_query = SHOWCASE_QUERIES[query_title]

    st.info(selected_query["description"])
    st.markdown("**Executed SQL Query**")
    st.code(selected_query["sql"], language="sql")

    st.markdown("**Live Query Result**")
    try:
        result_df = fetch_dataframe(selected_query["sql"])
        st.dataframe(result_df, width="stretch", hide_index=True)
        st.caption(f"Returned {len(result_df)} row(s).")
    except Exception as exc:
        st.error(f"Query execution failed: {exc}")

    st.divider()
    render_section_header("database", "Custom Read-Only SELECT Query Runner")
    st.caption(
        "Run ad-hoc SELECT queries against `ai_tracker_db`. Write and DDL statements "
        "(DROP, DELETE, ALTER, INSERT, UPDATE, etc.) are blocked."
    )

    default_custom_sql = (
        "SELECT d.dataset_name, COUNT(dl.label_id) AS label_count\n"
        "FROM Datasets d\n"
        "LEFT JOIN Data_Labels dl ON d.dataset_id = dl.dataset_id\n"
        "GROUP BY d.dataset_id, d.dataset_name;"
    )
    custom_sql = st.text_area(
        "SQL Query (SELECT only)", value=default_custom_sql, height=130
    )

    if st.button("Run Custom SELECT Query", type="primary"):
        is_valid, payload = validate_readonly_select(custom_sql)
        if not is_valid:
            st.error(payload)
        else:
            try:
                custom_df = fetch_dataframe(payload)
                st.dataframe(custom_df, width="stretch", hide_index=True)
                st.caption(f"Returned {len(custom_df)} row(s).")
            except Exception as exc:
                st.error(f"MySQL reported an error: {exc}")


# ---------------------------------------------------------------------------
# Application Entrypoint
# ---------------------------------------------------------------------------
def main() -> None:
    """Initialize database on startup, apply academic portal theme, and render page."""
    inject_academic_css()

    db_ok, db_msg = initialize_database()
    if not db_ok:
        st.error(
            f"**Database Connection Error:** {db_msg}\n\n"
            "**How to fix this:**\n"
            "1. Ensure the MySQL 8.0+ service is running "
            "(on Windows: open *Services* and start `MySQL80`, or run `net start MySQL80` "
            "as Administrator).\n"
            "2. Open `.env` in the project root and verify `DB_HOST`, `DB_PORT`, `DB_USER`, "
            "`DB_PASSWORD`, and `DB_NAME`.\n"
            "3. Refresh this page once MySQL is running and `.env` is updated."
        )
        st.stop()

    render_sidebar_brand()

    page = st.sidebar.radio(
        "Portal Navigation",
        NAVIGATION_PAGES,
    )

    st.sidebar.divider()
    st.sidebar.subheader("Database Maintenance")
    if st.session_state.pop("_clear_reset_checkbox", False):
        st.session_state["confirm_db_reset"] = False
    confirm_reset = st.sidebar.checkbox(
        "Confirm database reset (restores sample data)",
        key="confirm_db_reset",
    )
    if st.sidebar.button(
        "Reset Sample Database",
        disabled=not confirm_reset,
        width="stretch",
    ):
        reset_ok, reset_msg = initialize_database(force_reset=True)
        if reset_ok:
            st.session_state["_clear_reset_checkbox"] = True
            set_flash_message(
                "success", "Sample database has been reset from schema.sql."
            )
            st.rerun()
        else:
            st.sidebar.error(reset_msg)

    render_institutional_header()
    show_flash_message()

    if page == "Dashboard Overview":
        render_dashboard_page()
    elif page == "Engineers & AI Models":
        render_engineers_models_page()
    elif page == "Datasets & Class Labels":
        render_datasets_labels_page()
    elif page == "Training Runs & Evaluations":
        render_training_runs_page()
    elif page == "DBMS SQL Query Showcase":
        render_sql_showcase_page()


if __name__ == "__main__":
    main()
