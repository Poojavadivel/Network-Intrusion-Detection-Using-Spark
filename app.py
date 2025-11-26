# ================================
# Network Intrusion Detection using Spark MLlib + Web UI
# ================================

# ---- Step 1: Install and Setup Spark Environment ----
# NOTE: This file originally contained Jupyter/Colab shell magic (e.g. `!apt-get`, `!wget`) which
# causes a SyntaxError when run as a normal Python script on Windows. Those commands were removed.
# If you're on Google Colab, run the original installation cells there (not in this script).

# ---- Step 2: Import and Initialize Spark ----
import sys
import os
import findspark

# Try to initialize findspark without a hardcoded path so it can auto-detect a local Spark install.
try:
    findspark.init()
except Exception as e:
    print("findspark.init() warning:", e)

# Ensure JAVA_HOME is configured. On Windows you must install a compatible JDK (e.g. OpenJDK 11)
# and set the environment variable `JAVA_HOME` to the JDK install directory.
if "JAVA_HOME" not in os.environ:
    if sys.platform.startswith("win"):
        print("WARNING: JAVA_HOME is not set. Install OpenJDK and set JAVA_HOME (e.g. C:\\Program Files\\Java\\jdk-11).")
    else:
        # On Linux/macOS the user likely has JAVA in a standard location; leave it to the environment.
        pass

from pyspark.sql import SparkSession
from pyspark.ml.feature import StringIndexer, VectorAssembler
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.metrics import confusion_matrix
from pyngrok import ngrok

# ---- Step 3: Start Spark Session ----
# Create Spark session with error handling and helpful guidance for Windows users.
try:
    spark = SparkSession.builder.appName("NetworkIDS").getOrCreate()
except Exception as e:
    print("Error initializing Spark:", e)
    print("Common Windows troubleshooting:")
    print(" - Make sure a compatible JDK is installed and JAVA_HOME is set.")
    print(" - Download a matching winutils.exe for your Hadoop version and place it under C:\\hadoop\\bin,")
    print("   then set HADOOP_HOME=C:\\hadoop and add %HADOOP_HOME%\\bin to PATH. See:")
    print("   https://cwiki.apache.org/confluence/display/HADOOP2/WindowsProblems")
    raise

# ---- Step 4: Connect to Spark Web UI via ngrok ----
port_no = 4040  # Spark UI default port
ngrok.set_auth_token("353uCUmzsQybv1ixpqNDYOBpSgH_6c8cUHxRH1fVYBfsXkNbd")  # <--- your token
tunnel = ngrok.connect(port_no)
print("✅ Spark Web UI Link:", tunnel.public_url)

# ---- Step 5: Load Dataset ----
# Load dataset: prefer a local copy in the repository. Fall back to Colab path if present.
possible_paths = [
    "network_intrusion_dataset.csv",
    os.path.join("uploads", "network_intrusion_dataset.csv"),
    "/content/network_intrusion_dataset.csv",
]
data_path = next((p for p in possible_paths if os.path.exists(p)), None)
if data_path is None:
    raise FileNotFoundError("Could not find 'network_intrusion_dataset.csv' in the repository or uploads/ folder.")
df = spark.read.csv(data_path, header=True, inferSchema=True)
df.printSchema()

# ---- Step 6: Encode Categorical Columns ----
cat_cols = ["protocol_type", "service", "flag", "label"]
indexers = [StringIndexer(inputCol=c, outputCol=f"{c}_index").fit(df) for c in cat_cols]

for idx in indexers:
    df = idx.transform(df)

# ---- Step 7: Feature Vector ----
feature_cols = [c for c in df.columns if c not in ["label", "protocol_type", "service", "flag",
                                                   "label_index", "protocol_type_index",
                                                   "service_index", "flag_index"]]
feature_cols += ["protocol_type_index", "service_index", "flag_index"]

assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
df = assembler.transform(df)

# ---- Step 8: Train/Test Split ----
train, test = df.randomSplit([0.7, 0.3], seed=42)

# ---- Step 9: Model Training ----
rf = RandomForestClassifier(labelCol="label_index", featuresCol="features", numTrees=25, seed=42)
model = rf.fit(train)

# ---- Step 10: Model Prediction ----
predictions = model.transform(test)

# ---- Step 11: Model Evaluation ----
evaluator = MulticlassClassificationEvaluator(labelCol="label_index", predictionCol="prediction", metricName="accuracy")
accuracy = evaluator.evaluate(predictions)
print(f"\n✅ Model Accuracy: {accuracy:.4f}")

# ---- Step 12: Visualization ----
pdf = predictions.select("label_index", "prediction").toPandas()

# (a) Confusion Matrix
cm = confusion_matrix(pdf["label_index"], pdf["prediction"])
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Confusion Matrix - Network Intrusion Detection")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.show()

# (b) Feature Importance (Top 10)
import numpy as np
importances = model.featureImportances.toArray()
indices = np.argsort(importances)[-10:]
plt.figure(figsize=(8,5))
plt.barh(range(len(indices)), importances[indices], align='center')
plt.yticks(range(len(indices)), [feature_cols[i] for i in indices])
plt.title("Top 10 Important Features in Network Intrusion Detection")
plt.xlabel("Importance Score")
plt.show()

# ---- Step 13: Summary ----
print("✅ Intrusion Detection Completed Successfully")
print("-> Model distinguishes between normal and malicious network traffic.")
print("-> Visualized results help identify important network features.")
print("-> Spark Web UI link above shows job execution and cluster activity.")