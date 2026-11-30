# AI Dataset & Model Training Tracker

**University Database Management System (DBMS) Project**  
**Target DBMS:** MySQL 8.0+ (InnoDB) &nbsp;|&nbsp; **Frontend:** Streamlit &nbsp;|&nbsp; **Backend:** Python (`mysql-connector-python`, `pandas`, `python-dotenv`)

---

## 1. Project Title & Problem Statement

### Real-World Problem
In university AI research labs and applied machine learning teams, experiment tracking frequently degrades into disconnected spreadsheets, ad-hoc Jupyter notebooks, and undocumented model checkpoints. This causes critical operational issues:
- **Lost Data Lineage:** Teams cannot trace which engineer curated a dataset, what class labels and sample counts it contains, or which model weights were trained on which dataset version.
- **Unreproducible Training Runs:** Hyperparameters (`epochs`, `learning_rate`, `batch_size`) and validation accuracy are recorded inconsistently without domain validation.
- **Weak Deployment Governance:** Holdout evaluation metrics (`test_loss`, `f1_score`) and approval decisions (`Approved`, `Pending Review`, `Rejected`) are not strictly coupled to specific training runs, risking unverified models reaching production.

The **AI Dataset & Model Training Tracker** (`ai_tracker_db`) solves this by centralizing dataset curation, class label distributions, model architectures, training runs, and post-training evaluations inside a **Third Normal Form (3NF)** MySQL 8.0+ relational database backed by an interactive Streamlit web application.

### Core Business Rules
1. **Unique Personnel & Model Catalog:** Every engineer has a unique email address; every registered dataset and AI model has a unique name.
2. **Dataset Ownership & Class Uniqueness:** Every dataset must be registered by a valid engineer (`Engineers`). Within any single dataset, class label names in `Data_Labels` must be unique (`UNIQUE(dataset_id, label_name)`), preventing duplicate class entries while allowing identical label names across *different* datasets.
3. **Hyperparameter & Metric Validation:** MySQL `CHECK` constraints enforce valid ranges at the database layer (`size_gb > 0`, `parameters_millions > 0`, `sample_count >= 0`, `epochs BETWEEN 1 AND 1000`, `0 < learning_rate <= 1`, `batch_size > 0`, `accuracy_percent BETWEEN 0.00 AND 100.00`, `test_loss >= 0`, `f1_score BETWEEN 0.0000 AND 1.0000`).
4. **Strict Experiment Provenance:** Every `Training_Runs` row must reference a valid `Engineer`, `Dataset`, and `AI_Model`.
5. **1-to-1 Evaluation Governance:** Each training run can have at most one `Model_Evaluations` record (`run_id` is `NOT NULL UNIQUE`).
6. **Referential Integrity Protection:**
   - Engineers, Datasets, and AI Models referenced by active datasets or training runs cannot be deleted (`ON DELETE RESTRICT`).
   - Deleting a Dataset automatically removes its class labels (`ON DELETE CASCADE`), and deleting a Training Run automatically removes its evaluation record (`ON DELETE CASCADE`).

---

## 2. Database Schema & Relational Table Dictionary

The schema is defined in [`schema.sql`](schema.sql) and visually documented in [`ER_Diagram.mmd`](ER_Diagram.mmd) and [`ER_Diagram.html`](ER_Diagram.html).

### Relationship Summary
| Parent Table | Child Table | Cardinality | Foreign Key | `ON DELETE` | `ON UPDATE` |
| :--- | :--- | :---: | :--- | :---: | :---: |
| `Engineers` | `Datasets` | `1 : N` | `Datasets.created_by` &rarr; `Engineers.engineer_id` | `RESTRICT` | `CASCADE` |
| `Engineers` | `Training_Runs` | `1 : N` | `Training_Runs.engineer_id` &rarr; `Engineers.engineer_id` | `RESTRICT` | `CASCADE` |
| `Datasets` | `Data_Labels` | `1 : N` | `Data_Labels.dataset_id` &rarr; `Datasets.dataset_id` | `CASCADE` | `CASCADE` |
| `Datasets` | `Training_Runs` | `1 : N` | `Training_Runs.dataset_id` &rarr; `Datasets.dataset_id` | `RESTRICT` | `CASCADE` |
| `AI_Models` | `Training_Runs` | `1 : N` | `Training_Runs.model_id` &rarr; `AI_Models.model_id` | `RESTRICT` | `CASCADE` |
| `Training_Runs` | `Model_Evaluations` | `1 : 0..1` | `Model_Evaluations.run_id` &rarr; `Training_Runs.run_id` | `CASCADE` | `CASCADE` |

---

### Table 1: `Engineers`
Stores AI/ML researchers and engineers who curate datasets and run experiments.

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `engineer_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique engineer identifier |
| `full_name` | `VARCHAR(100)` | `NOT NULL` | Engineer's full name |
| `email` | `VARCHAR(120)` | `NOT NULL`, `UNIQUE` | Institutional email address |
| `specialization` | `ENUM(...)` | `NOT NULL` | `'Computer Vision'`, `'NLP'`, `'Robotics'`, `'Multimodal'`, `'Reinforcement Learning'` |
| `joined_date` | `DATE` | `NOT NULL`, `DEFAULT (CURRENT_DATE)` | Onboarding date |

### Table 2: `Datasets`
Tracks registered datasets, modality, storage footprint, origin, and owner.

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `dataset_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique dataset identifier |
| `dataset_name` | `VARCHAR(120)` | `NOT NULL`, `UNIQUE` | Human-readable dataset name |
| `data_type` | `ENUM(...)` | `NOT NULL` | `'Image'`, `'Text'`, `'Audio'`, `'Video'`, `'Tabular'`, `'Sensor/LiDAR'` |
| `size_gb` | `DECIMAL(8,2)` | `NOT NULL`, `CHECK (size_gb > 0)` | Storage footprint in gigabytes |
| `source_origin` | `VARCHAR(150)` | `NOT NULL` | Provenance / collection source |
| `created_by` | `INT` | `NOT NULL`, `FK` &rarr; `Engineers(engineer_id)` | Owner (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`) |

### Table 3: `Data_Labels`
Stores per-class label distributions belonging to a dataset.

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `label_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique class label identifier |
| `dataset_id` | `INT` | `NOT NULL`, `FK` &rarr; `Datasets(dataset_id)`, `UNIQUE(dataset_id, label_name)` | Parent dataset (`ON DELETE CASCADE`, `ON UPDATE CASCADE`) |
| `label_name` | `VARCHAR(80)` | `NOT NULL`, `UNIQUE(dataset_id, label_name)` | Class name within the dataset |
| `sample_count` | `INT` | `NOT NULL`, `CHECK (sample_count >= 0)` | Number of annotated samples for the class |

### Table 4: `AI_Models`
Catalogs model architectures, ML frameworks, and parameter counts.

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `model_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique model identifier |
| `model_name` | `VARCHAR(100)` | `NOT NULL`, `UNIQUE` | Model variant name (e.g., `YOLOv8-Large`) |
| `architecture_family` | `VARCHAR(80)` | `NOT NULL` | Neural/statistical architecture family |
| `framework` | `ENUM(...)` | `NOT NULL` | `'PyTorch'`, `'TensorFlow'`, `'JAX'`, `'ONNX'`, `'Scikit-Learn'` |
| `parameters_millions` | `DECIMAL(10,2)` | `NOT NULL`, `CHECK (parameters_millions > 0)` | Parameter count in millions |

### Table 5: `Training_Runs`
Records each training experiment, hyperparameters, and resulting accuracy.

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `run_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique training run identifier |
| `engineer_id` | `INT` | `NOT NULL`, `FK` &rarr; `Engineers(engineer_id)` | Experimenter (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`) |
| `dataset_id` | `INT` | `NOT NULL`, `FK` &rarr; `Datasets(dataset_id)` | Training dataset (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`) |
| `model_id` | `INT` | `NOT NULL`, `FK` &rarr; `AI_Models(model_id)` | Model trained (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`) |
| `epochs` | `INT` | `NOT NULL`, `CHECK (epochs BETWEEN 1 AND 1000)` | Number of training epochs |
| `learning_rate` | `DECIMAL(8,6)` | `NOT NULL`, `CHECK (learning_rate > 0 AND learning_rate <= 1)` | Optimizer learning rate |
| `batch_size` | `INT` | `NOT NULL`, `CHECK (batch_size > 0)` | Mini-batch size |
| `accuracy_percent` | `DECIMAL(5,2)` | `NOT NULL`, `CHECK (accuracy_percent BETWEEN 0.00 AND 100.00)` | Achieved accuracy percentage |
| `run_date` | `DATE` | `NOT NULL` | Date the training run completed |

### Table 6: `Model_Evaluations`
Stores holdout test results and deployment governance status (1:1 with `Training_Runs`).

| Column | Data Type | Keys & Constraints | Description |
| :--- | :--- | :--- | :--- |
| `eval_id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique evaluation identifier |
| `run_id` | `INT` | `NOT NULL`, `UNIQUE`, `FK` &rarr; `Training_Runs(run_id)` | Evaluated run (`ON DELETE CASCADE`, `ON UPDATE CASCADE`) |
| `test_loss` | `DECIMAL(8,4)` | `NOT NULL`, `CHECK (test_loss >= 0)` | Holdout test loss |
| `f1_score` | `DECIMAL(5,4)` | `NOT NULL`, `CHECK (f1_score BETWEEN 0.0000 AND 1.0000)` | Macro/weighted F1-score |
| `deployment_status` | `ENUM(...)` | `NOT NULL`, `DEFAULT 'Pending Review'` | `'Approved'`, `'Pending Review'`, `'Rejected'` |
| `evaluator_notes` | `TEXT` | Nullable | Qualitative reviewer observations |

---

## 3. Normalization Proof (1NF &rarr; 2NF &rarr; 3NF)

### Step 1: First Normal Form (1NF)
**Requirement:** Every table has a Primary Key, every column holds atomic (single-valued) data, and there are no repeating groups.  
- **Application:**
  - Instead of storing a list of class names and counts inside a `Datasets.labels` text column (a repeating group), labels are decomposed into individual atomic rows in `Data_Labels(label_id, dataset_id, label_name, sample_count)`.
  - Each entity defines a single-column `PRIMARY KEY` (`engineer_id`, `dataset_id`, `label_id`, `model_id`, `run_id`, `eval_id`) and atomic scalar attributes.

### Step 2: Second Normal Form (2NF)
**Requirement:** Satisfies 1NF, and every non-key attribute is **fully functionally dependent** on the entire Primary Key (no partial dependencies).  
- **Application:**
  - All 6 tables use single-attribute surrogate primary keys, which mathematically guarantees no non-key attribute can depend on a proper subset of the PK.
  - Even considering the natural composite candidate key `(dataset_id, label_name)` in `Data_Labels`, the non-key attribute `sample_count` depends on *both* `dataset_id` and `label_name` together—knowing only `dataset_id` or only `label_name` does not determine `sample_count`.
  - Similarly, in `Training_Runs`, `epochs`, `learning_rate`, `batch_size`, `accuracy_percent`, and `run_date` depend on the specific run `run_id`, not solely on `engineer_id`, `dataset_id`, or `model_id`.

### Step 3: Third Normal Form (3NF)
**Requirement:** Satisfies 2NF, and there are **no transitive dependencies** ($X \rightarrow Y \rightarrow Z$ where $Y$ is a non-key attribute determining another non-key attribute $Z$).  
- **Application:**
  - `Datasets` stores only `created_by` (FK to `Engineers`). Engineer attributes (`full_name`, `email`, `specialization`) remain strictly in `Engineers`, avoiding the transitive dependency `dataset_id -> created_by -> engineer_email`.
  - `Training_Runs` stores only `engineer_id`, `dataset_id`, and `model_id` without repeating `dataset_name`, `data_type`, `architecture_family`, or `framework` (which live solely in `Datasets` and `AI_Models`).
  - `Model_Evaluations` isolates post-training evaluation metrics (`test_loss`, `f1_score`, `deployment_status`, `evaluator_notes`) from `Training_Runs`, linked via `run_id`.

### How 3NF Prevents Data Anomalies
- **Prevents Insertion Anomalies:** An engineer, dataset, or AI model can be added to `Engineers`, `Datasets`, or `AI_Models` independently *before* any training run exists, and a `Training_Run` can be logged before its `Model_Evaluation` is completed.
- **Prevents Update Anomalies:** Updating an engineer's `email`, a dataset's `size_gb`, or a model's `framework` modifies a **single row in a single table**; every joined view and report immediately reflects the change without inconsistent duplicates.
- **Prevents Deletion Anomalies:**
  - Deleting a `Training_Run` (`ON DELETE CASCADE`) removes its evaluation without deleting the underlying `Engineer`, `Dataset`, or `AI_Model`.
  - `ON DELETE RESTRICT` prevents deleting an `Engineer`, `Dataset`, or `AI_Model` while dependent records exist, preserving historical audit integrity.

---

## 4. Step-by-Step Setup & Run Guide

### Prerequisites
- **Python 3.10+** installed and accessible via `python` / `pip`
- **MySQL Server 8.0+** installed and running locally (on Windows, ensure service `MySQL80` is running)

### Step 1: Install Python Dependencies
From the project root directory (`DB_Project`), run:
```bash
python -m pip install -r requirements.txt
```
This installs `streamlit`, `mysql-connector-python`, `pandas`, `python-dotenv`, and `Pillow`.

### Step 2: Configure Environment Variables (`.env`)
Copy `.env.example` to `.env` in the project root and set your local MySQL password:
```powershell
copy .env.example .env
```
*(On macOS/Linux: `cp .env.example .env`)*

Then edit `.env` with your local MySQL 8.0 credentials:
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_actual_mysql_password
DB_NAME=ai_tracker_db
```

### Step 3: Launch the Streamlit Application
On Windows, simply double-click [`run_app.bat`](run_app.bat), or run from the terminal:
```bash
python -m streamlit run app.py
```
On startup, [`db_connection.py`](db_connection.py) automatically checks whether `ai_tracker_db` and all 6 tables exist. If not, it executes [`schema.sql`](schema.sql) to create the database, tables, constraints, and 6 sample rows per table automatically. You can also restore the clean initial dataset anytime using the **Reset Sample Database** button in the sidebar (after checking the confirmation box).

### Viewing the ER Diagram
- Double-click [`ER_Diagram.html`](ER_Diagram.html) to open the formatted Entity-Relationship Diagram directly in any modern web browser.
- Raw Mermaid source is also provided in [`ER_Diagram.mmd`](ER_Diagram.mmd).

---

## 5. Project File Structure

```text
DB_Project/
├── .streamlit/
│   └── config.toml      # Academic University Research Portal theme configuration
├── app.py               # 5-page Streamlit DBMS web application (CRUD + SQL Showcase)
├── ui_3d_assets.py      # Custom 3D isometric SVG icons, CSS styling & Three.js topology
├── db_connection.py     # MySQL connection handling, auto-init, parameterized SQL helpers
├── schema.sql           # MySQL 8.0+ DDL (3NF schema) + 6 realistic sample rows per table
├── requirements.txt     # Required Python packages
├── run_app.bat          # One-click Windows launcher (installs deps & starts Streamlit)
├── .env.example         # Template environment configuration (placeholder credentials)
├── ER_Diagram.mmd       # Mermaid Entity-Relationship Diagram source
├── ER_Diagram.html      # Self-contained browser-ready ER diagram viewer
└── README.md            # University DBMS project report & 1NF->2NF->3NF normalization proof
```
