"""FP-Growth algorithm for frequent pattern mining."""

from collections import defaultdict

class FPNode:
    """Node in FP-Tree."""
    
    def __init__(self, value, count=1, parent=None):
        self.value = value
        self.count = count
        self.parent = parent
        self.children = {}
        self.next = None

class FPGrowth:
    """FP-Growth frequent pattern mining algorithm."""
    
    def __init__(self, min_support=0.1):
        self.min_support = min_support
        self.patterns = []
    
    def mine(self, sequences):
        """Mine frequent patterns using FP-Growth."""
        self.patterns = []
        
        # Count item frequencies
        item_counts = defaultdict(int)
        for seq in sequences:
            for item in seq:
                item_counts[item] += 1
        
        # Filter items by support
        min_count = int(self.min_support * len(sequences))
        frequent_items = {item: count for item, count in item_counts.items() 
                         if count >= min_count}
        
        if not frequent_items:
            return self.patterns
        
        # Sort items by frequency
        sorted_items = sorted(frequent_items.items(), key=lambda x: x[1], reverse=True)
        
        # Build FP-Tree
        root = FPNode(None)
        for seq in sequences:
            filtered_seq = [item for item, _ in sorted_items if item in seq]
            self._insert_sequence(root, filtered_seq, frequent_items, len(sequences))
        
        # Mine patterns
        self._mine_tree(root, [], frequent_items, len(sequences))
        
        return self.patterns
    
    def _insert_sequence(self, node, sequence, frequent_items, total):
        """Insert sequence into FP-Tree."""
        if not sequence:
            return
        
        item = sequence[0]
        if item in node.children:
            node.children[item].count += 1
        else:
            node.children[item] = FPNode(item, 1, node)
        
        self._insert_sequence(node.children[item], sequence[1:], frequent_items, total)
    
    def _mine_tree(self, node, prefix, frequent_items, total):
        """Mine patterns from FP-Tree."""
        if node.value is not None:
            support = node.count / total
            if support >= self.min_support:
                pattern = prefix + [node.value]
                self.patterns.append({
                    'pattern': pattern,
                    'support': support,
                    'length': len(pattern)
                })
        
        for child in node.children.values():
            self._mine_tree(child, prefix, frequent_items, total)
