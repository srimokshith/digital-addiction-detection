"""Visualization for addiction patterns."""

import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

class Visualizer:
    """Visualize addiction patterns and statistics."""
    
    def __init__(self):
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
    
    def plot_pattern_distribution(self, patterns):
        """Plot distribution of pattern lengths."""
        lengths = [p['length'] for p in patterns]
        length_counts = Counter(lengths)
        
        plt.figure(figsize=(10, 5))
        plt.bar(length_counts.keys(), length_counts.values(), color='steelblue')
        plt.xlabel('Pattern Length')
        plt.ylabel('Frequency')
        plt.title('Distribution of Sequential Pattern Lengths')
        plt.tight_layout()
        plt.savefig('pattern_distribution.png', dpi=100)
        plt.close()
    
    def plot_top_apps(self, app_stats, top_n=10):
        """Plot most used applications."""
        top_apps = app_stats['most_used_apps'].most_common(top_n)
        apps, counts = zip(*top_apps)
        
        plt.figure(figsize=(12, 6))
        plt.barh(apps, counts, color='coral')
        plt.xlabel('Usage Count')
        plt.title('Top 10 Most Used Applications')
        plt.tight_layout()
        plt.savefig('top_apps.png', dpi=100)
        plt.close()
    
    def plot_productive_ratio(self, app_stats):
        """Plot productive vs non-productive usage."""
        data = app_stats['productive_vs_nonproductive']
        
        plt.figure(figsize=(8, 6))
        plt.pie([data['productive'], data['nonproductive']], 
                labels=['Productive', 'Non-Productive'],
                autopct='%1.1f%%',
                colors=['#2ecc71', '#e74c3c'])
        plt.title('Productive vs Non-Productive App Usage')
        plt.tight_layout()
        plt.savefig('productive_ratio.png', dpi=100)
        plt.close()
    
    def plot_category_distribution(self, app_stats):
        """Plot app category distribution."""
        categories = app_stats['category_distribution']
        
        plt.figure(figsize=(10, 6))
        plt.bar(categories.keys(), categories.values(), color='skyblue')
        plt.xlabel('Category')
        plt.ylabel('Usage Count')
        plt.title('App Usage by Category')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('category_distribution.png', dpi=100)
        plt.close()
    
    def plot_support_distribution(self, patterns):
        """Plot support distribution of patterns."""
        supports = [p['support'] for p in patterns]
        
        plt.figure(figsize=(10, 6))
        plt.hist(supports, bins=20, color='mediumpurple', edgecolor='black')
        plt.xlabel('Support Value')
        plt.ylabel('Frequency')
        plt.title('Distribution of Pattern Support Values')
        plt.tight_layout()
        plt.savefig('support_distribution.png', dpi=100)
        plt.close()
    
    def plot_algorithm_comparison(self, results):
        """Compare different algorithms."""
        algorithms = list(results.keys())
        pattern_counts = [len(results[algo]) for algo in algorithms]
        
        plt.figure(figsize=(10, 6))
        plt.bar(algorithms, pattern_counts, color='teal')
        plt.xlabel('Algorithm')
        plt.ylabel('Number of Patterns Found')
        plt.title('Sequential Pattern Mining Algorithm Comparison')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('algorithm_comparison.png', dpi=100)
        plt.close()
