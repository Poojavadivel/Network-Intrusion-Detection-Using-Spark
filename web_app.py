"""
Network Shield - Web Application with Spark Integration
A Flask-based web interface for Network Intrusion Detection System
"""

import os
import io
import base64
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report
import findspark

# Spark imports
try:
    findspark.init()
    from pyspark.sql import SparkSession
    from pyspark.ml.feature import StringIndexer, VectorAssembler
    from pyspark.ml.classification import RandomForestClassifier
    from pyspark.ml.evaluation import MulticlassClassificationEvaluator
    SPARK_AVAILABLE = True
except Exception as e:
    print(f"Spark not available: {e}")
    SPARK_AVAILABLE = False

app = Flask(__name__)
app.secret_key = 'network_shield_secret_key_2025'

# Global variables for Spark session and model
spark_session = None
trained_model = None
dataset_info = {}
model_metrics = {}

class NetworkShieldML:
    def __init__(self):
        self.spark = None
        self.model = None
        self.feature_cols = []
        self.accuracy = 0.0
        self.indexers = []
        
    def initialize_spark(self):
        """Initialize Spark session"""
        try:
            if not SPARK_AVAILABLE:
                print("Spark is not available (findspark import or PySpark missing).")
                return False

            # Warn if JAVA_HOME is not set
            if "JAVA_HOME" not in os.environ:
                print("WARNING: JAVA_HOME is not set. Install a JDK and set JAVA_HOME before starting Spark.")

            # Check for winutils.exe on Windows and warn if missing
            if os.name == 'nt':
                found_winutils = False
                for p in os.environ.get('PATH', '').split(os.pathsep):
                    if os.path.exists(os.path.join(p, 'winutils.exe')):
                        found_winutils = True
                        break
                if not found_winutils:
                    print("WARNING: winutils.exe not found in PATH. Install winutils and set HADOOP_HOME (e.g., C:\\hadoop) to avoid Hadoop/Windows issues.")

            # Build SparkSession with safer defaults for local use and JVM access flags
            builder = SparkSession.builder.appName("NetworkShieldWeb").master("local[*]")
            builder = builder.config("spark.sql.adaptive.enabled", "true")
            builder = builder.config("spark.sql.adaptive.coalescePartitions.enabled", "true")

            # Add JVM options to avoid restricted method/module access warnings on newer JDKs
            extra_java_opts = (
                "--add-opens=java.base/java.lang=ALL-UNNAMED "
                "--add-opens=java.base/java.lang.reflect=ALL-UNNAMED"
            )
            builder = builder.config("spark.driver.extraJavaOptions", extra_java_opts)
            builder = builder.config("spark.executor.extraJavaOptions", extra_java_opts)

            self.spark = builder.getOrCreate()
            return True

        except Exception as e:
            print(f"Error initializing Spark: {e}")
            print("Tips: ensure JAVA_HOME is set, install a compatible JDK (OpenJDK 11/17), and add winutils.exe for Windows.")
            print("See: https://cwiki.apache.org/confluence/display/HADOOP2/WindowsProblems")
            return False
    
    def load_dataset(self, file_path):
        """Load and process the dataset"""
        try:
            if not self.spark:
                return False, "Spark not initialized"
            
            # Load dataset
            df = self.spark.read.csv(file_path, header=True, inferSchema=True)
            
            # Store dataset info
            global dataset_info
            dataset_info = {
                'total_records': df.count(),
                'total_features': len(df.columns),
                'columns': df.columns,
                'schema': str(df.schema)
            }
            
            # Encode categorical columns
            cat_cols = ["protocol_type", "service", "flag", "label"]
            self.indexers = []
            
            for col in cat_cols:
                if col in df.columns:
                    indexer = StringIndexer(inputCol=col, outputCol=f"{col}_index").fit(df)
                    df = indexer.transform(df)
                    self.indexers.append(indexer)
            
            # Create feature vector
            self.feature_cols = [c for c in df.columns if c not in 
                               ["label", "protocol_type", "service", "flag",
                                "label_index", "protocol_type_index", 
                                "service_index", "flag_index"]]
            self.feature_cols += ["protocol_type_index", "service_index", "flag_index"]
            
            assembler = VectorAssembler(inputCols=self.feature_cols, outputCol="features")
            df = assembler.transform(df)
            
            # Train/Test split
            train_df, test_df = df.randomSplit([0.7, 0.3], seed=42)
            
            # Train Random Forest model
            rf = RandomForestClassifier(
                labelCol="label_index", 
                featuresCol="features", 
                numTrees=25, 
                seed=42
            )
            self.model = rf.fit(train_df)
            
            # Make predictions
            predictions = self.model.transform(test_df)
            
            # Evaluate model
            evaluator = MulticlassClassificationEvaluator(
                labelCol="label_index", 
                predictionCol="prediction", 
                metricName="accuracy"
            )
            self.accuracy = evaluator.evaluate(predictions)
            
            # Store predictions for visualization
            self.predictions_df = predictions
            
            global model_metrics
            model_metrics = {
                'accuracy': round(self.accuracy, 4),
                'training_records': train_df.count(),
                'test_records': test_df.count(),
                'num_trees': 25,
                'features_used': len(self.feature_cols)
            }
            
            return True, "Model trained successfully"
            
        except Exception as e:
            return False, f"Error training model: {str(e)}"
    
    def generate_confusion_matrix(self):
        """Generate confusion matrix visualization"""
        try:
            if not self.predictions_df:
                return None
            
            # Convert to Pandas for visualization
            pdf = self.predictions_df.select("label_index", "prediction").toPandas()
            
            # Create confusion matrix
            cm = confusion_matrix(pdf["label_index"], pdf["prediction"])
            
            plt.figure(figsize=(8, 6))
            sns.heatmap(cm, annot=True, fmt="d", cmap="YlOrRd", 
                       cbar_kws={'label': 'Count'})
            plt.title("Network Intrusion Detection - Confusion Matrix", fontsize=14)
            plt.xlabel("Predicted Label", fontsize=12)
            plt.ylabel("Actual Label", fontsize=12)
            
            # Convert plot to base64 string
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png', bbox_inches='tight', dpi=150)
            buffer.seek(0)
            plot_data = buffer.getvalue()
            buffer.close()
            plt.close()
            
            return base64.b64encode(plot_data).decode()
            
        except Exception as e:
            print(f"Error generating confusion matrix: {e}")
            return None
    
    def generate_feature_importance(self):
        """Generate feature importance visualization"""
        try:
            if not self.model:
                return None
            
            # Get feature importances
            importances = self.model.featureImportances.toArray()
            indices = np.argsort(importances)[-15:]  # Top 15 features
            
            plt.figure(figsize=(10, 8))
            plt.barh(range(len(indices)), importances[indices], 
                    color='steelblue', alpha=0.7)
            plt.yticks(range(len(indices)), 
                      [self.feature_cols[i] for i in indices])
            plt.title("Top 15 Most Important Features", fontsize=14)
            plt.xlabel("Importance Score", fontsize=12)
            plt.grid(axis='x', alpha=0.3)
            
            # Convert plot to base64 string
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png', bbox_inches='tight', dpi=150)
            buffer.seek(0)
            plot_data = buffer.getvalue()
            buffer.close()
            plt.close()
            
            return base64.b64encode(plot_data).decode()
            
        except Exception as e:
            print(f"Error generating feature importance: {e}")
            return None

# Initialize ML engine
ml_engine = NetworkShieldML()

@app.route('/')
def index():
    """Main dashboard"""
    spark_status = ml_engine.spark is not None
    return render_template('index.html', 
                         spark_status=spark_status,
                         dataset_info=dataset_info,
                         model_metrics=model_metrics)

@app.route('/initialize_spark', methods=['POST'])
def initialize_spark():
    """Initialize Spark session"""
    if ml_engine.initialize_spark():
        flash('Spark session initialized successfully!', 'success')
    else:
        flash('Failed to initialize Spark session!', 'error')
    return redirect(url_for('index'))

@app.route('/upload_dataset', methods=['POST'])
def upload_dataset():
    """Upload and process dataset"""
    if 'dataset' not in request.files:
        flash('No file selected!', 'error')
        return redirect(url_for('index'))
    
    file = request.files['dataset']
    if file.filename == '':
        flash('No file selected!', 'error')
        return redirect(url_for('index'))
    
    if file and file.filename.endswith('.csv'):
        # Save uploaded file
        file_path = os.path.join('uploads', file.filename)
        os.makedirs('uploads', exist_ok=True)
        file.save(file_path)
        
        # Process dataset
        success, message = ml_engine.load_dataset(file_path)
        
        if success:
            flash(f'Dataset processed successfully! {message}', 'success')
        else:
            flash(f'Error processing dataset: {message}', 'error')
    else:
        flash('Please upload a valid CSV file!', 'error')
    
    return redirect(url_for('index'))

@app.route('/visualizations')
def visualizations():
    """Show model visualizations"""
    if not ml_engine.model:
        flash('Please train a model first!', 'error')
        return redirect(url_for('index'))
    
    # Generate visualizations
    confusion_matrix_plot = ml_engine.generate_confusion_matrix()
    feature_importance_plot = ml_engine.generate_feature_importance()
    
    return render_template('visualizations.html',
                         confusion_matrix=confusion_matrix_plot,
                         feature_importance=feature_importance_plot,
                         model_metrics=model_metrics)

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for making predictions"""
    try:
        if not ml_engine.model:
            return jsonify({'error': 'Model not trained'}), 400
        
        data = request.json
        # Implementation for real-time prediction would go here
        # For now, return mock response
        
        return jsonify({
            'prediction': 'normal',  # or 'attack'
            'confidence': 0.95,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats')
def api_stats():
    """API endpoint for getting model statistics"""
    return jsonify({
        'dataset_info': dataset_info,
        'model_metrics': model_metrics,
        'spark_status': ml_engine.spark is not None
    })

@app.route('/spark_ui')
def spark_ui():
    """Redirect to Spark Web UI"""
    if ml_engine.spark:
        # Default Spark UI URL
        spark_ui_url = "http://localhost:4040"
        return redirect(spark_ui_url)
    else:
        flash('Spark session not initialized!', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('static/plots', exist_ok=True)
    
    print("🚀 Starting Network Shield Web Application...")
    print("📊 Navigate to http://localhost:5000 to access the dashboard")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
