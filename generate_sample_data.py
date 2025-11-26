"""
Sample dataset generator for Network Shield testing
"""
import pandas as pd
import numpy as np

def generate_sample_network_data(num_records=10000):
    """Generate a sample network intrusion dataset"""
    
    np.random.seed(42)
    
    # Protocol types
    protocol_types = ['tcp', 'udp', 'icmp']
    
    # Services
    services = ['http', 'ftp', 'smtp', 'ssh', 'telnet', 'domain_u', 'private', 'pop_3', 'nntp', 'imap4']
    
    # Flags
    flags = ['SF', 'S0', 'REJ', 'RSTR', 'RSTO', 'SH', 'S1', 'S2', 'S3']
    
    # Labels (normal vs various attack types)
    labels = ['normal', 'neptune', 'smurf', 'guess_passwd', 'pod', 'teardrop', 'portsweep', 'ipsweep', 'land', 'ftp_write']
    
    data = []
    
    for _ in range(num_records):
        # Generate features
        protocol_type = np.random.choice(protocol_types)
        service = np.random.choice(services)
        flag = np.random.choice(flags)
        
        # Duration (0-58329)
        duration = np.random.exponential(10)
        
        # Src and dst bytes
        src_bytes = np.random.exponential(100)
        dst_bytes = np.random.exponential(100)
        
        # Land (0 or 1)
        land = np.random.choice([0, 1], p=[0.99, 0.01])
        
        # Wrong fragment (0-3)
        wrong_fragment = np.random.choice([0, 1, 2, 3], p=[0.97, 0.02, 0.005, 0.005])
        
        # Urgent (0-14)
        urgent = np.random.poisson(0.1)
        
        # Hot (0-101)
        hot = np.random.poisson(0.5)
        
        # Num failed logins (0-5)
        num_failed_logins = np.random.choice([0, 1, 2, 3, 4, 5], p=[0.95, 0.03, 0.01, 0.005, 0.003, 0.002])
        
        # Logged in (0 or 1)
        logged_in = np.random.choice([0, 1], p=[0.6, 0.4])
        
        # Num compromised (0-7479)
        num_compromised = np.random.poisson(0.1)
        
        # Root shell (0 or 1)
        root_shell = np.random.choice([0, 1], p=[0.99, 0.01])
        
        # Su attempted (0-2)
        su_attempted = np.random.choice([0, 1, 2], p=[0.98, 0.015, 0.005])
        
        # Num root (0-7468)
        num_root = np.random.poisson(0.1)
        
        # Num file creations (0-43)
        num_file_creations = np.random.poisson(0.2)
        
        # Num shells (0-5)
        num_shells = np.random.choice([0, 1, 2, 3, 4, 5], p=[0.95, 0.03, 0.01, 0.005, 0.003, 0.002])
        
        # Num access files (0-9)
        num_access_files = np.random.poisson(0.1)
        
        # Count (1-511)
        count = np.random.randint(1, 512)
        
        # Srv count (1-511)
        srv_count = np.random.randint(1, 512)
        
        # Additional features
        serror_rate = np.random.uniform(0, 1)
        srv_serror_rate = np.random.uniform(0, 1)
        rerror_rate = np.random.uniform(0, 1)
        srv_rerror_rate = np.random.uniform(0, 1)
        same_srv_rate = np.random.uniform(0, 1)
        diff_srv_rate = np.random.uniform(0, 1)
        srv_diff_host_rate = np.random.uniform(0, 1)
        dst_host_count = np.random.randint(0, 256)
        dst_host_srv_count = np.random.randint(0, 256)
        dst_host_same_srv_rate = np.random.uniform(0, 1)
        dst_host_diff_srv_rate = np.random.uniform(0, 1)
        dst_host_same_src_port_rate = np.random.uniform(0, 1)
        dst_host_srv_diff_host_rate = np.random.uniform(0, 1)
        dst_host_serror_rate = np.random.uniform(0, 1)
        dst_host_srv_serror_rate = np.random.uniform(0, 1)
        dst_host_rerror_rate = np.random.uniform(0, 1)
        dst_host_srv_rerror_rate = np.random.uniform(0, 1)
        
        # Determine label (80% normal, 20% attacks)
        # There are 10 total labels: 1 normal + 9 attack types
        num_attack_types = len(labels) - 1  # 9 attack types
        attack_prob = 0.2 / num_attack_types  # Each attack type gets equal share of 20%
        probabilities = [0.8] + [attack_prob] * num_attack_types
        label = np.random.choice(labels, p=probabilities)
        
        record = [
            duration, protocol_type, service, flag, src_bytes, dst_bytes, land, wrong_fragment,
            urgent, hot, num_failed_logins, logged_in, num_compromised, root_shell, su_attempted,
            num_root, num_file_creations, num_shells, num_access_files, count, srv_count,
            serror_rate, srv_serror_rate, rerror_rate, srv_rerror_rate, same_srv_rate,
            diff_srv_rate, srv_diff_host_rate, dst_host_count, dst_host_srv_count,
            dst_host_same_srv_rate, dst_host_diff_srv_rate, dst_host_same_src_port_rate,
            dst_host_srv_diff_host_rate, dst_host_serror_rate, dst_host_srv_serror_rate,
            dst_host_rerror_rate, dst_host_srv_rerror_rate, label
        ]
        
        data.append(record)
    
    columns = [
        'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
        'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins', 'logged_in',
        'num_compromised', 'root_shell', 'su_attempted', 'num_root', 'num_file_creations',
        'num_shells', 'num_access_files', 'count', 'srv_count', 'serror_rate',
        'srv_serror_rate', 'rerror_rate', 'srv_rerror_rate', 'same_srv_rate',
        'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
        'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
        'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
        'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    return df

if __name__ == "__main__":
    print("Generating sample network intrusion dataset...")
    df = generate_sample_network_data(5000)
    df.to_csv('network_intrusion_dataset.csv', index=False)
    print(f"Generated dataset with {len(df)} records and {len(df.columns)} features")
    print(f"Label distribution:")
    print(df['label'].value_counts())
