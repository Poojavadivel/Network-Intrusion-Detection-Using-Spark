# Network Shield Configuration
SPARK_CONFIG = {
    'app_name': 'NetworkShieldWeb',
    'spark.sql.adaptive.enabled': 'true',
    'spark.sql.adaptive.coalescePartitions.enabled': 'true',
    'spark.serializer': 'org.apache.spark.serializer.KryoSerializer'
}

# Model Configuration
MODEL_CONFIG = {
    'num_trees': 25,
    'max_depth': 10,
    'seed': 42,
    'train_test_split': [0.7, 0.3]
}

# Feature Configuration
CATEGORICAL_FEATURES = ['protocol_type', 'service', 'flag', 'label']

# Web Configuration
WEB_CONFIG = {
    'host': '0.0.0.0',
    'port': 5000,
    'debug': True
}
