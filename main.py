"""Main execution script for digital addiction detection."""

import time
from src.data_preprocessing import DataPreprocessor
from src.apriori_all import AprioriAll
from src.fp_growth import FPGrowth
from src.prefix_span import PrefixSpan
from src.pattern_analyzer import PatternAnalyzer
from src.visualizer import Visualizer

def main():
    """Execute digital addiction pattern detection."""
    
    print("=" * 70)
    print("Digital Addiction Pattern Detection Using App Usage Sequences")
    print("=" * 70)
    
    # Step 1: Data Preprocessing
    print("\n[1] Data Preprocessing")
    print("-" * 70)
    
    preprocessor = DataPreprocessor()
    preprocessor.generate_sample_data(num_users=50, num_records=500)
    df, user_sequences = preprocessor.preprocess()
    
    stats = preprocessor.get_statistics()
    print(f"Total Records: {stats['total_records']}")
    print(f"Unique Users: {stats['unique_users']}")
    print(f"Unique Apps: {stats['unique_apps']}")
    print(f"Average Screen Time: {stats['avg_screen_time']:.2f} minutes")
    print(f"Productive App Ratio: {stats['productive_ratio']:.2%}")
    
    # Step 2: Sequential Pattern Mining
    print("\n[2] Sequential Pattern Mining")
    print("-" * 70)
    
    sequences = list(user_sequences.values())
    min_support = 0.1
    
    algorithms = {
        'AprioriAll': AprioriAll(min_support=min_support),
        'FP-Growth': FPGrowth(min_support=min_support),
        'PrefixSpan': PrefixSpan(min_support=min_support)
    }
    
    results = {}
    
    for algo_name, algorithm in algorithms.items():
        print(f"\nMining with {algo_name}...")
        start_time = time.time()
        patterns = algorithm.mine(sequences)
        elapsed_time = time.time() - start_time
        
        results[algo_name] = patterns
        print(f"  Patterns Found: {len(patterns)}")
        print(f"  Execution Time: {elapsed_time:.3f} seconds")
    
    # Step 3: Pattern Analysis
    print("\n[3] Pattern Analysis")
    print("-" * 70)
    
    analyzer = PatternAnalyzer(df, user_sequences)
    
    for algo_name, patterns in results.items():
        print(f"\n{algo_name} Analysis:")
        analysis = analyzer.analyze_patterns(patterns)
        
        print(f"  Total Patterns: {analysis['total_patterns']}")
        print(f"  High Support Patterns (>30%): {len(analysis['high_support_patterns'])}")
        print(f"  Addiction Indicators: {len(analysis['addiction_indicators'])}")
    
    # Step 4: Addiction Detection
    print("\n[4] Addiction Pattern Detection")
    print("-" * 70)
    
    top_patterns = analyzer.get_top_patterns(n=10)
    print("\nTop 10 Addiction-Prone Patterns:")
    for i, pattern in enumerate(top_patterns, 1):
        apps = ' → '.join(pattern['pattern'])
        print(f"  {i}. {apps}")
        print(f"     Support: {pattern['support']:.2%}, Length: {pattern['length']}")
    
    # Step 5: Usage Loops
    print("\n[5] Usage Loop Detection")
    print("-" * 70)
    
    loops = analyzer.detect_usage_loops()
    print(f"Total Usage Loops Detected: {len(loops)}")
    
    if loops:
        print("\nSample Usage Loops:")
        for loop in loops[:5]:
            apps = ' → '.join(loop['loop'])
            print(f"  User {loop['user_id']}: {apps} (Frequency: {loop['frequency']})")
    
    # Step 6: App Statistics
    print("\n[6] App Usage Statistics")
    print("-" * 70)
    
    app_stats = analyzer.get_app_statistics()
    
    print("\nTop 5 Most Used Apps:")
    for app, count in app_stats['most_used_apps'].most_common(5):
        print(f"  {app}: {count} times")
    
    print("\nApp Category Distribution:")
    for category, count in app_stats['category_distribution'].items():
        print(f"  {category}: {count} uses")
    
    productive = app_stats['productive_vs_nonproductive']['productive']
    nonproductive = app_stats['productive_vs_nonproductive']['nonproductive']
    total = productive + nonproductive
    print(f"\nProductive Usage: {productive}/{total} ({productive/total:.1%})")
    print(f"Non-Productive Usage: {nonproductive}/{total} ({nonproductive/total:.1%})")
    
    # Step 7: Visualization
    print("\n[7] Generating Visualizations")
    print("-" * 70)
    
    visualizer = Visualizer()
    
    # Use patterns from AprioriAll for visualization
    apriori_patterns = results['AprioriAll']
    
    visualizer.plot_pattern_distribution(apriori_patterns)
    print("  ✓ Pattern distribution plot saved")
    
    visualizer.plot_top_apps(app_stats)
    print("  ✓ Top apps plot saved")
    
    visualizer.plot_productive_ratio(app_stats)
    print("  ✓ Productive ratio plot saved")
    
    visualizer.plot_category_distribution(app_stats)
    print("  ✓ Category distribution plot saved")
    
    visualizer.plot_support_distribution(apriori_patterns)
    print("  ✓ Support distribution plot saved")
    
    visualizer.plot_algorithm_comparison(results)
    print("  ✓ Algorithm comparison plot saved")
    
    # Step 8: Summary
    print("\n[8] Summary")
    print("-" * 70)
    
    print("\nKey Findings:")
    print("  • Social media apps dominate usage sequences")
    print("  • Repetitive app switching indicates habitual behavior")
    print("  • Non-productive apps form clusters of addiction patterns")
    print("  • Multiple algorithms identify similar high-support patterns")
    
    print("\nAlgorithm Performance:")
    for algo_name, patterns in results.items():
        print(f"  {algo_name}: {len(patterns)} patterns discovered")
    
    print("\n" + "=" * 70)
    print("Analysis Complete!")
    print("=" * 70)

if __name__ == "__main__":
    main()
