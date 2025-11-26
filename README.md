# Network Shield - Web Application

A comprehensive web-based Network Intrusion Detection System built with **Apache Spark MLlib** and **Flask**.

## 🚀 Features

- **Real-time Network Monitoring**: Live intrusion detection using machine learning
- **Spark Integration**: High-performance distributed computing with Apache Spark
- **Interactive Web Dashboard**: Modern, responsive web interface
- **Advanced Visualizations**: Confusion matrices, feature importance plots
- **Model Performance Analytics**: Detailed metrics and insights
- **REST API**: Programmatic access for predictions and statistics

## 📋 Prerequisites

Before running Network Shield, ensure you have:

1. **Python 3.7+** installed
2. **Java 8 or 11** (required for Apache Spark)
3. **Apache Spark 3.x** (will be configured automatically)

## 🛠 Installation & Setup

### Quick Start (Windows)

1. **Clone or download** this project to your local machine
2. **Run the startup script**:
   ```bash
   start.bat
   ```

### Manual Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate sample dataset** (if needed):
   ```bash
   python generate_sample_data.py
   ```

3. **Start the web application**:
   ```bash
   python web_app.py
   ```

## 🌐 Access Points

Once started, you can access:

- **Web Dashboard**: http://localhost:5000
- **Spark Web UI**: http://localhost:4040 (after initializing Spark)
- **API Endpoints**:
  - `POST /api/predict` - Make predictions
  - `GET /api/stats` - Get system statistics

## 📊 Using the Application

### Step 1: Initialize Spark
1. Navigate to the dashboard
2. Click "Initialize Spark" to start the Spark session
3. Wait for confirmation message

### Step 2: Upload Dataset
1. Click "Choose File" and select a CSV dataset
2. Use the provided `network_intrusion_dataset.csv` or your own
3. Click "Train Model" to process the data

### Step 3: View Results
1. Monitor training progress on the dashboard
2. View model accuracy and performance metrics
3. Navigate to "Visualizations" for detailed analysis

### Step 4: Real-time Monitoring
1. Use the trained model for real-time intrusion detection
2. Test predictions using the "Test Prediction" button
3. Monitor system status and performance

## 📁 Project Structure

```
NetworkShield/
├── web_app.py              # Main Flask application
├── generate_sample_data.py # Dataset generator
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── start.bat              # Windows startup script
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Dashboard
│   └── visualizations.html # Charts & graphs
├── static/               # Static assets
├── uploads/              # Uploaded datasets
└── README.md            # This file
```

## 🔧 Configuration

### Spark Configuration
Modify `config.py` to adjust Spark settings:
```python
SPARK_CONFIG = {
    'app_name': 'NetworkShieldWeb',
    'spark.sql.adaptive.enabled': 'true',
    # Add more Spark configurations
}
```

### Model Configuration
Adjust Random Forest parameters:
```python
MODEL_CONFIG = {
    'num_trees': 25,
    'max_depth': 10,
    'seed': 42
}
```

## 📈 API Usage

### Make Predictions
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"test": true}'
```

### Get System Stats
```bash
curl http://localhost:5000/api/stats
```

## 🛡 Security Features

- **Multi-class Classification**: Detects various types of network intrusions
- **Feature Engineering**: Automatic encoding of categorical variables
- **Real-time Processing**: Live analysis of network traffic patterns
- **Performance Monitoring**: Continuous model performance tracking

## 📊 Supported Dataset Format

The application expects CSV files with the following structure:

| Column | Type | Description |
|--------|------|-------------|
| duration | numeric | Connection duration |
| protocol_type | categorical | TCP, UDP, ICMP |
| service | categorical | HTTP, FTP, SSH, etc. |
| flag | categorical | Connection state |
| src_bytes | numeric | Bytes from source |
| dst_bytes | numeric | Bytes to destination |
| ... | ... | Additional features |
| label | categorical | normal, attack_type |

## 🔍 Troubleshooting

### Common Issues

1. **Spark Not Starting**:
   - Ensure Java is installed and in PATH
   - Check if port 4040 is available

2. **Memory Issues**:
   - Reduce dataset size for testing
   - Adjust Spark memory settings

3. **Module Import Errors**:
   - Install missing packages: `pip install -r requirements.txt`
   - Check Python version compatibility

### Support

For issues or questions:
1. Check the console output for error messages
2. Verify all dependencies are installed
3. Ensure Java and Python are properly configured

## 🚀 Performance Tips

1. **Dataset Size**: Start with smaller datasets (< 10k records) for testing
2. **Memory**: Allocate sufficient RAM for Spark operations
3. **CPU**: More cores improve Random Forest training speed
4. **Storage**: Use SSD for faster data loading

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for improvements.

---

**Network Shield** - Protecting networks through intelligent machine learning analysis.
