"""AprioriAll algorithm for sequential pattern mining."""

from collections import defaultdict

class AprioriAll:
    """AprioriAll sequential pattern mining algorithm."""
    
    def __init__(self, min_support=0.1):
        self.min_support = min_support
        self.patterns = []
        self.support_count = defaultdict(int)
    
    def get_support(self, sequence, sequences):
        """Calculate support for a sequence."""
        count = 0
        for seq in sequences:
            if self._is_subsequence(sequence, seq):
                count += 1
        return count / len(sequences) if sequences else 0
    
    def _is_subsequence(self, pattern, sequence):
        """Check if pattern is subsequence of sequence."""
        if not pattern:
            return True
        if not sequence:
            return False
        
        pattern_idx = 0
        for item in sequence:
            if item == pattern[pattern_idx]:
                pattern_idx += 1
                if pattern_idx == len(pattern):
                    return True
        return False
    
    def mine(self, sequences):
        """Mine frequent sequential patterns."""
        self.patterns = []
        
        # Generate 1-sequences
        items = set()
        for seq in sequences:
            items.update(seq)
        
        candidates = [[item] for item in items]
        frequent = []
        
        for candidate in candidates:
            support = self.get_support(candidate, sequences)
            if support >= self.min_support:
                frequent.append(candidate)
                self.patterns.append({
                    'pattern': candidate,
                    'support': support,
                    'length': 1
                })
        
        # Generate k-sequences
        k = 2
        while frequent and k <= 5:
            candidates = self._generate_candidates(frequent)
            new_frequent = []
            
            for candidate in candidates:
                support = self.get_support(candidate, sequences)
                if support >= self.min_support:
                    new_frequent.append(candidate)
                    self.patterns.append({
                        'pattern': candidate,
                        'support': support,
                        'length': k
                    })
            
            frequent = new_frequent
            k += 1
        
        return self.patterns
    
    def _generate_candidates(self, frequent):
        """Generate candidate sequences."""
        candidates = []
        for i in range(len(frequent)):
            for j in range(i + 1, len(frequent)):
                candidate = frequent[i] + [frequent[j][-1]]
                if candidate not in candidates:
                    candidates.append(candidate)
        return candidates
