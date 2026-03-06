"""PrefixSpan algorithm for sequential pattern mining."""

from collections import defaultdict

class PrefixSpan:
    """PrefixSpan sequential pattern mining algorithm."""
    
    def __init__(self, min_support=0.1):
        self.min_support = min_support
        self.patterns = []
    
    def mine(self, sequences):
        """Mine frequent sequential patterns using PrefixSpan."""
        self.patterns = []
        min_count = int(self.min_support * len(sequences))
        
        # Count 1-items
        item_counts = defaultdict(int)
        for seq in sequences:
            for item in seq:
                item_counts[item] += 1
        
        # Mine patterns recursively
        for item, count in item_counts.items():
            if count >= min_count:
                support = count / len(sequences)
                self.patterns.append({
                    'pattern': [item],
                    'support': support,
                    'length': 1
                })
                
                # Get projected database
                projected = self._get_projected_db(sequences, [item])
                self._prefix_span_recursive(projected, [item], min_count, len(sequences))
        
        return self.patterns
    
    def _get_projected_db(self, sequences, prefix):
        """Get projected database for a prefix."""
        projected = []
        for seq in sequences:
            suffix = self._get_suffix(seq, prefix)
            if suffix:
                projected.append(suffix)
        return projected
    
    def _get_suffix(self, sequence, prefix):
        """Get suffix of sequence after prefix."""
        if not prefix:
            return sequence
        
        prefix_item = prefix[-1]
        for i, item in enumerate(sequence):
            if item == prefix_item:
                return sequence[i + 1:]
        return []
    
    def _prefix_span_recursive(self, projected_db, prefix, min_count, total):
        """Recursively mine patterns."""
        if not projected_db:
            return
        
        # Count items in projected database
        item_counts = defaultdict(int)
        for seq in projected_db:
            for item in seq:
                item_counts[item] += 1
        
        # Find frequent items
        for item, count in item_counts.items():
            if count >= min_count:
                new_pattern = prefix + [item]
                support = count / total
                
                self.patterns.append({
                    'pattern': new_pattern,
                    'support': support,
                    'length': len(new_pattern)
                })
                
                # Recursive call
                if len(new_pattern) < 5:
                    new_projected = self._get_projected_db(projected_db, [item])
                    self._prefix_span_recursive(new_projected, new_pattern, min_count, total)
