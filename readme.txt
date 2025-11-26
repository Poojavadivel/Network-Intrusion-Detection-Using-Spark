1. Project Overview

Network Shield enables:

✔ Loading large network datasets
✔ Feature encoding (categorical → numeric)
✔ Feature vector creation using VectorAssembler
✔ High-speed ML training using Spark MLlib
✔ Intrusion classification using Random Forest
✔ Confusion matrix visualization
✔ Feature importance graph
✔ Spark Web UI for monitoring computation

This system is designed for real-world network intrusion analysis in cybersecurity.

🌐 2. Workflow (END-TO-END)
Step 1: Environment Setup

The system installs:

OpenJDK 11

Spark 3.5.1

PySpark

ML libraries

ngrok for exposing Spark UI

Step 2: Initialize Spark

Configure Java

Start Spark Session

Prepare PySpark environment

Step 3: Connect to Spark Web UI

Expose port 4040 via ngrok

Get a public monitoring dashboard

Step 4: Load Dataset

Spark reads the CSV file:

network_intrusion_dataset.csv

Step 5: Encode Categorical Columns

Categorical fields:

protocol_type

service

flag

label

are encoded into new numeric index columns.

Step 6: Feature Engineering

Removes unwanted fields

Creates feature vector: "features"

Adds all numerical + index columns

Step 7: Train/Test Split

Dataset split:

70% training

30% testing

Step 8: Train Random Forest Classifier

Random Forest used due to:

High accuracy

Handles large-scale data

Works well for classification tasks

Step 9: Prediction

Predicts "label_index" (normal vs attack).

Step 10: Model Evaluation

Using:

Accuracy metric

Confusion matrix

Step 11: Visualization

Two plots generated:

1️⃣ Confusion Matrix
2️⃣ Top 10 Important Features

Step 12: Summary

Displays:

Final accuracy

Feature importance

Completed status

Spark UI link

🧠 3. Backend Workflow (Spark MLlib Flow)
1. Data Ingestion

Spark reads CSV

Schema automatically inferred

2. Categorical Encoding

Using StringIndexer:

protocol_type_index

service_index

flag_index

label_index

3. Feature Vector Creation

All numeric + indexed features combined into:

features

4. Model Training

RandomForestClassifier

numTrees = 25

Seed = 42

Trained on distributed Spark cluster

5. Prediction

Model outputs:

predicted label

probability column

6. Evaluation

Multiclass Classification Evaluator

Accuracy score

7. Visualization

Confusion matrix (seaborn heatmap)

Feature importance (top 10 bar graph)

🏗 4. System Architecture
        ┌──────────────────────────┐
        │   Google Colab / Jupyter │
        └──────────────┬───────────┘
                       |
                       v
            ┌────────────────────┐
            │   PySpark Engine   │
            │ (Spark 3.5.1 MLlib)│
            └──────────┬─────────┘
                       |
      ┌──────────────────────────────────┐
      │ Data Preprocessing + Feature Eng │
      └────────────────┬─────────────────┘
                       |
                       v
               ┌──────────────────┐
               │ Random Forest ML │
               └──────────────────┘
                       |
                       v
          ┌───────────────────────────┐
          │ Predictions + Visuals     │
          │ Confusion Matrix          │
          │ Feature Importance Graph  │
          └───────────────────────────┘
                       |
                       v
         ┌────────────────────────────┐
         │ Spark Web UI via ngrok     │
         │   (http://xxxx.ngrok.io)   │
         └────────────────────────────┘

🗂 5. Project Folder Structure
📁 NetworkShield
 ├── README.md
 ├── network_intrusion_dataset.csv
 ├── intrusion_detection.py (optional)
 ├── visuals/
 │     ├── confusion_matrix.png
 │     ├── feature_importance.png

⚙ 6. Installation Guide
1. Install dependencies
pip install pyspark findspark seaborn matplotlib pandas scikit-learn pyngrok

2. Download Spark

Ensure Spark 3.x is installed.

3. Run the project script
python intrusion_detection.py

4. Open Spark Web UI
http://localhost:4040


(Or ngrok-generated public URL)

📊 7. Project Outputs
✔ 1. Model Accuracy

Printed in console.

✔ 2. Confusion Matrix

Heatmap showing correct vs incorrect predictions.

✔ 3. Top 10 Feature Importances

Shows most influential network features.

✔ 4. Spark Web UI Link

Public ngrok link for monitoring Spark cluster.

🏁 8. Conclusion

Network Shield is a scalable, high-performance Network Intrusion Detection System built on Spark MLlib.
It efficiently processes large network logs, identifies attack patterns, and provides interpretability using visual analytics.
With Spark Web UI integration, users can monitor real-time cluster activity and job execution.

This project is suitable for:

Cybersecurity analytics

Big-data intrusion detection

Machine learning research

Academic and industrial demonstrations