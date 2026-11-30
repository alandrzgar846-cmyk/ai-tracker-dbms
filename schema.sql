-- ============================================================================
-- Project Title : AI Dataset & Model Training Tracker
-- Course        : University Database Management System (DBMS) Project
-- Target DBMS   : MySQL 8.0+
-- Description   : Normalized (3NF) relational database schema for tracking
--                 AI engineers, datasets, class labels, model architectures,
--                 training runs, and post-training model evaluations.
-- ============================================================================

-- ============================================================================
-- 1. DATABASE SETUP & SAFE CLEANUP
-- ============================================================================

-- Create the database with full Unicode support (UTF-8 4-byte) if it does not exist
CREATE DATABASE IF NOT EXISTS ai_tracker_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- Switch active database context
USE ai_tracker_db;

-- Drop existing tables in reverse foreign-key dependency order
-- (children before parents) so this script can be re-executed cleanly
DROP TABLE IF EXISTS Model_Evaluations, Training_Runs, Data_Labels, Datasets, AI_Models, Engineers;


-- ============================================================================
-- 2. TABLE DEFINITIONS (3NF NORMALIZED SCHEMA)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- Table 1: Engineers
-- Stores AI/ML engineers and researchers responsible for curating datasets
-- and executing model training experiments.
-- ----------------------------------------------------------------------------
CREATE TABLE Engineers (
    engineer_id    INT PRIMARY KEY AUTO_INCREMENT,
    full_name      VARCHAR(100) NOT NULL,
    email          VARCHAR(120) NOT NULL UNIQUE,
    specialization ENUM('Computer Vision', 'NLP', 'Robotics', 'Multimodal', 'Reinforcement Learning') NOT NULL,
    joined_date    DATE NOT NULL DEFAULT (CURRENT_DATE)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Table 2: Datasets
-- Tracks curated datasets, their storage footprint, provenance, and the
-- engineer who created/registered each dataset.
-- ----------------------------------------------------------------------------
CREATE TABLE Datasets (
    dataset_id    INT PRIMARY KEY AUTO_INCREMENT,
    dataset_name  VARCHAR(120) NOT NULL UNIQUE,
    data_type     ENUM('Image', 'Text', 'Audio', 'Video', 'Tabular', 'Sensor/LiDAR') NOT NULL,
    size_gb       DECIMAL(8,2) NOT NULL CHECK (size_gb > 0),
    source_origin VARCHAR(150) NOT NULL,
    created_by    INT NOT NULL,
    CONSTRAINT fk_datasets_engineer
        FOREIGN KEY (created_by) REFERENCES Engineers(engineer_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Table 3: Data_Labels
-- Stores per-class label distributions for each dataset.
-- Composite UNIQUE constraint prevents duplicate class names within a dataset.
-- ----------------------------------------------------------------------------
CREATE TABLE Data_Labels (
    label_id     INT PRIMARY KEY AUTO_INCREMENT,
    dataset_id   INT NOT NULL,
    label_name   VARCHAR(80) NOT NULL,
    sample_count INT NOT NULL CHECK (sample_count >= 0),
    CONSTRAINT fk_labels_dataset
        FOREIGN KEY (dataset_id) REFERENCES Datasets(dataset_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT uq_dataset_label
        UNIQUE (dataset_id, label_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Table 4: AI_Models
-- Catalogs model architectures, ML frameworks, and parameter counts.
-- ----------------------------------------------------------------------------
CREATE TABLE AI_Models (
    model_id            INT PRIMARY KEY AUTO_INCREMENT,
    model_name          VARCHAR(100) NOT NULL UNIQUE,
    architecture_family VARCHAR(80) NOT NULL,
    framework           ENUM('PyTorch', 'TensorFlow', 'JAX', 'ONNX', 'Scikit-Learn') NOT NULL,
    parameters_millions DECIMAL(10,2) NOT NULL CHECK (parameters_millions > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Table 5: Training_Runs
-- Records individual model training experiments, hyperparameters, and
-- achieved training/validation accuracy, linking Engineer, Dataset, and Model.
-- ----------------------------------------------------------------------------
CREATE TABLE Training_Runs (
    run_id           INT PRIMARY KEY AUTO_INCREMENT,
    engineer_id      INT NOT NULL,
    dataset_id       INT NOT NULL,
    model_id         INT NOT NULL,
    epochs           INT NOT NULL CHECK (epochs BETWEEN 1 AND 1000),
    learning_rate    DECIMAL(8,6) NOT NULL CHECK (learning_rate > 0 AND learning_rate <= 1),
    batch_size       INT NOT NULL CHECK (batch_size > 0),
    accuracy_percent DECIMAL(5,2) NOT NULL CHECK (accuracy_percent BETWEEN 0.00 AND 100.00),
    run_date         DATE NOT NULL,
    CONSTRAINT fk_runs_engineer
        FOREIGN KEY (engineer_id) REFERENCES Engineers(engineer_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_runs_dataset
        FOREIGN KEY (dataset_id) REFERENCES Datasets(dataset_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_runs_model
        FOREIGN KEY (model_id) REFERENCES AI_Models(model_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Table 6: Model_Evaluations
-- Stores holdout test metrics and deployment governance decisions in a 1:1
-- relationship with Training_Runs (enforced via UNIQUE constraint on run_id).
-- ----------------------------------------------------------------------------
CREATE TABLE Model_Evaluations (
    eval_id           INT PRIMARY KEY AUTO_INCREMENT,
    run_id            INT NOT NULL UNIQUE,
    test_loss         DECIMAL(8,4) NOT NULL CHECK (test_loss >= 0),
    f1_score          DECIMAL(5,4) NOT NULL CHECK (f1_score BETWEEN 0.0000 AND 1.0000),
    deployment_status ENUM('Approved', 'Pending Review', 'Rejected') NOT NULL DEFAULT 'Pending Review',
    evaluator_notes   TEXT,
    CONSTRAINT fk_evaluations_run
        FOREIGN KEY (run_id) REFERENCES Training_Runs(run_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ============================================================================
-- 3. SAMPLE DATA INSERTION (VALID FOREIGN KEY DEPENDENCY ORDER)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 3.1 Insert 6 rows into Engineers (parent table)
-- ----------------------------------------------------------------------------
INSERT INTO Engineers (full_name, email, specialization, joined_date) VALUES
    ('Dr. Sara Barzani',      'sara.barzani@ai-lab.edu',      'Computer Vision',        '2024-02-15'),
    ('Zana Karim',            'zana.karim@ai-lab.edu',        'NLP',                    '2024-05-01'),
    ('Hemin Jalal',           'hemin.jalal@ai-lab.edu',       'Robotics',               '2024-08-20'),
    ('Lana Othman',           'lana.othman@ai-lab.edu',       'Multimodal',             '2025-01-10'),
    ('Dara Mustafa',          'dara.mustafa@ai-lab.edu',      'Reinforcement Learning', '2025-03-18'),
    ('Niyan Salih',           'niyan.salih@ai-lab.edu',       'Computer Vision',        '2025-06-05');

-- ----------------------------------------------------------------------------
-- 3.2 Insert 6 rows into Datasets (depends on Engineers)
-- ----------------------------------------------------------------------------
INSERT INTO Datasets (dataset_name, data_type, size_gb, source_origin, created_by) VALUES
    ('Erbil Traffic Signs v2',        'Image',        18.40,  'Erbil Municipal Dashcam Survey',      1),
    ('Kurdish Speech Corpus',         'Audio',        42.75,  'University Linguistics Recordings',   2),
    ('Warehouse LiDAR Scans',         'Sensor/LiDAR', 125.60, 'Autonomous Logistics Testbed',        3),
    ('Kurdish News & Instruction QA', 'Text',         6.85,   'Curated Open Web & Academic Corpora', 4),
    ('Clinical Chest X-Ray Set',      'Image',        31.20,  'Teaching Hospital PACS Archive',      6),
    ('Smart Grid Load Telemetry',     'Tabular',      4.15,   'Regional Substation IoT Sensors',     5);

-- ----------------------------------------------------------------------------
-- 3.3 Insert 6 rows into Data_Labels (depends on Datasets)
-- ----------------------------------------------------------------------------
INSERT INTO Data_Labels (dataset_id, label_name, sample_count) VALUES
    (1, 'Speed Limit 60',      4250),
    (1, 'Pedestrian Crossing', 3180),
    (2, 'Sorani Broadcast',    18400),
    (3, 'Pallet Obstacle',     9620),
    (4, 'Factual Summarization', 12500),
    (5, 'Pneumonia Positive',  2890);

-- ----------------------------------------------------------------------------
-- 3.4 Insert 6 rows into AI_Models (independent parent table)
-- ----------------------------------------------------------------------------
INSERT INTO AI_Models (model_name, architecture_family, framework, parameters_millions) VALUES
    ('YOLOv8-Large',       'CNN Object Detector',    'PyTorch',      43.70),
    ('ResNet-50',          'Residual CNN',           'TensorFlow',   25.60),
    ('Whisper-Medium',     'Encoder-Decoder Seq2Seq','PyTorch',      769.00),
    ('Llama-3-8B',         'Decoder-Only Transformer','PyTorch',     8030.00),
    ('PointPillars-3D',    '3D Point Cloud CNN',     'ONNX',         18.45),
    ('MLP-GridForecast',   'Deep Tabular Network',   'JAX',          3.20);

-- ----------------------------------------------------------------------------
-- 3.5 Insert 6 rows into Training_Runs (depends on Engineers, Datasets, AI_Models)
-- ----------------------------------------------------------------------------
INSERT INTO Training_Runs (engineer_id, dataset_id, model_id, epochs, learning_rate, batch_size, accuracy_percent, run_date) VALUES
    (1, 1, 1, 120, 0.001000, 32, 94.65, '2026-09-12'),
    (2, 2, 3, 40,  0.000150, 16, 89.30, '2026-09-24'),
    (3, 3, 5, 80,  0.000500, 8,  91.85, '2026-10-03'),
    (4, 4, 4, 15,  0.000020, 4,  87.40, '2026-10-18'),
    (6, 5, 2, 60,  0.000300, 64, 93.10, '2026-11-02'),
    (5, 6, 6, 150, 0.002500, 128, 82.75, '2026-11-14');

-- ----------------------------------------------------------------------------
-- 3.6 Insert 6 rows into Model_Evaluations (depends on Training_Runs)
-- ----------------------------------------------------------------------------
INSERT INTO Model_Evaluations (run_id, test_loss, f1_score, deployment_status, evaluator_notes) VALUES
    (1, 0.1420, 0.9412, 'Approved',       'High daytime and dusk recall on Erbil arterial signs; cleared for edge Jetson deployment.'),
    (2, 0.3185, 0.8860, 'Approved',       'Strong Sorani transcription accuracy across noisy lecture halls; minor drift on overlapping speakers.'),
    (3, 0.2140, 0.9105, 'Pending Review', 'Accurate pallet bounding boxes at 15m range; awaiting winter fog stress-test validation.'),
    (4, 0.4050, 0.8690, 'Pending Review', 'LoRA fine-tune shows coherent Kurdish summaries; requires hallucination audit before release.'),
    (5, 0.1890, 0.9275, 'Approved',       'Balanced sensitivity and specificity across holdout hospital cohort; ready for clinician shadow mode.'),
    (6, 0.5620, 0.7940, 'Rejected',       'Underperforms during peak summer substation spikes; re-train with weather lag features.');
