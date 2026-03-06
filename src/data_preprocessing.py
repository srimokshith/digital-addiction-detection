"""Data preprocessing for app usage logs."""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class DataPreprocessor:
    """Preprocess app usage data."""
    
    def __init__(self, file_path=None):
        self.df = None
        self.user_sequences = {}
        if file_path:
            self.load_data(file_path)
    
    def load_data(self, file_path):
        """Load dataset from CSV."""
        self.df = pd.read_csv(file_path)
        print(f"Loaded {len(self.df)} records")
    
    def generate_sample_data(self, num_users=50, num_records=500):
        """Generate sample app usage data."""
        apps = ['Instagram', 'WhatsApp', 'Snapchat', 'YouTube', 'TikTok', 
                'Facebook', 'Twitter', 'Gmail', 'Chrome', 'Calculator',
                'Notes', 'Maps', 'Photos', 'Settings', 'Spotify']
        
        categories = {
            'Instagram': 'Social', 'WhatsApp': 'Social', 'Snapchat': 'Social',
            'Facebook': 'Social', 'Twitter': 'Social',
            'YouTube': 'Entertainment', 'TikTok': 'Entertainment', 'Spotify': 'Entertainment',
            'Gmail': 'Utilities', 'Chrome': 'Utilities', 'Calculator': 'Utilities',
            'Notes': 'Utilities', 'Maps': 'Utilities', 'Photos': 'Utilities', 'Settings': 'Utilities'
        }
        
        productive = {
            'Gmail': True, 'Chrome': True, 'Calculator': True, 'Notes': True,
            'Maps': True, 'Photos': True, 'Settings': True,
            'Instagram': False, 'WhatsApp': False, 'Snapchat': False,
            'YouTube': False, 'TikTok': False, 'Facebook': False, 'Twitter': False, 'Spotify': False
        }
        
        data = []
        start_date = datetime.now() - timedelta(days=30)
        
        for user_id in range(1, num_users + 1):
            for _ in range(num_records // num_users):
                app = np.random.choice(apps)
                data.append({
                    'user_id': user_id,
                    'date': start_date + timedelta(minutes=np.random.randint(0, 43200)),
                    'app_name': app,
                    'category': categories[app],
                    'screen_time_min': np.random.randint(1, 60),
                    'launches': np.random.randint(1, 10),
                    'interactions': np.random.randint(5, 100),
                    'is_productive': productive[app]
                })
        
        self.df = pd.DataFrame(data)
        print(f"Generated {len(self.df)} sample records")
    
    def clean_data(self):
        """Remove invalid records."""
        initial_count = len(self.df)
        self.df.dropna(subset=['user_id', 'date', 'app_name'], inplace=True)
        print(f"Removed {initial_count - len(self.df)} invalid records")
    
    def convert_timestamps(self):
        """Convert dates to datetime format."""
        self.df['date'] = pd.to_datetime(self.df['date'])
    
    def sort_data(self):
        """Sort by user_id and timestamp."""
        self.df = self.df.sort_values(['user_id', 'date'])
    
    def create_sequences(self):
        """Create app usage sequences per user."""
        self.user_sequences = {}
        for user_id in self.df['user_id'].unique():
            user_data = self.df[self.df['user_id'] == user_id]
            sequence = user_data['app_name'].tolist()
            self.user_sequences[user_id] = sequence
        print(f"Created sequences for {len(self.user_sequences)} users")
    
    def preprocess(self):
        """Execute full preprocessing pipeline."""
        self.clean_data()
        self.convert_timestamps()
        self.sort_data()
        self.create_sequences()
        return self.df, self.user_sequences
    
    def get_statistics(self):
        """Get dataset statistics."""
        stats = {
            'total_records': len(self.df),
            'unique_users': self.df['user_id'].nunique(),
            'unique_apps': self.df['app_name'].nunique(),
            'avg_screen_time': self.df['screen_time_min'].mean(),
            'productive_ratio': self.df['is_productive'].sum() / len(self.df)
        }
        return stats
