"""Pattern analysis for addiction detection."""

from collections import defaultdict, Counter

class PatternAnalyzer:
    """Analyze patterns for addiction indicators."""
    
    def __init__(self, df, user_sequences):
        self.df = df
        self.user_sequences = user_sequences
        self.addiction_patterns = []
        self.app_categories = {}
    
    def analyze_patterns(self, patterns):
        """Analyze patterns for addiction indicators."""
        results = {
            'total_patterns': len(patterns),
            'patterns_by_length': defaultdict(int),
            'high_support_patterns': [],
            'addiction_indicators': [],
            'app_frequency': Counter(),
            'category_frequency': Counter()
        }
        
        # Categorize patterns by length
        for pattern in patterns:
            length = pattern['length']
            results['patterns_by_length'][length] += 1
            
            if pattern['support'] > 0.3:
                results['high_support_patterns'].append(pattern)
        
        # Identify addiction patterns
        for pattern in patterns:
            if self._is_addiction_pattern(pattern):
                results['addiction_indicators'].append(pattern)
                self.addiction_patterns.append(pattern)
        
        # Count app frequencies
        for pattern in patterns:
            for app in pattern['pattern']:
                results['app_frequency'][app] += 1
        
        return results
    
    def _is_addiction_pattern(self, pattern):
        """Check if pattern indicates addiction."""
        if pattern['length'] < 2:
            return False
        
        # Check for loops (same app appears multiple times)
        apps = pattern['pattern']
        if len(apps) != len(set(apps)):
            return True
        
        # Check for social media dominance
        social_apps = ['Instagram', 'WhatsApp', 'Snapchat', 'Facebook', 'Twitter']
        social_count = sum(1 for app in apps if app in social_apps)
        
        if social_count >= len(apps) * 0.7:
            return True
        
        # Check for entertainment dominance
        entertainment_apps = ['YouTube', 'TikTok', 'Spotify']
        entertainment_count = sum(1 for app in apps if app in entertainment_apps)
        
        if entertainment_count >= len(apps) * 0.7:
            return True
        
        return False
    
    def get_top_patterns(self, n=10):
        """Get top n patterns by support."""
        sorted_patterns = sorted(self.addiction_patterns, 
                                key=lambda x: x['support'], reverse=True)
        return sorted_patterns[:n]
    
    def get_app_statistics(self):
        """Get app usage statistics."""
        stats = {
            'most_used_apps': Counter(),
            'productive_vs_nonproductive': {'productive': 0, 'nonproductive': 0},
            'category_distribution': Counter()
        }
        
        for _, row in self.df.iterrows():
            stats['most_used_apps'][row['app_name']] += 1
            stats['category_distribution'][row['category']] += 1
            
            if row['is_productive']:
                stats['productive_vs_nonproductive']['productive'] += 1
            else:
                stats['productive_vs_nonproductive']['nonproductive'] += 1
        
        return stats
    
    def detect_usage_loops(self):
        """Detect repetitive usage loops."""
        loops = []
        
        for user_id, sequence in self.user_sequences.items():
            if len(sequence) < 3:
                continue
            
            # Check for repeating subsequences
            for i in range(len(sequence) - 2):
                subseq = sequence[i:i+3]
                if subseq.count(subseq[0]) >= 2:
                    loops.append({
                        'user_id': user_id,
                        'loop': subseq,
                        'frequency': subseq.count(subseq[0])
                    })
        
        return loops
