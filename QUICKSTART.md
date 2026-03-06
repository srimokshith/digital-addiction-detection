# Quick Start Guide

## Installation

```bash
pip install -r requirements.txt
```

## Running the Project

```bash
python main.py
```

## What It Does

1. **Generates Sample Data** - Creates 50 users with 500 app usage records
2. **Preprocesses Data** - Cleans and organizes app usage sequences
3. **Mines Patterns** - Uses 3 algorithms:
   - AprioriAll
   - FP-Growth
   - PrefixSpan
4. **Analyzes Patterns** - Identifies addiction indicators
5. **Detects Usage Loops** - Finds repetitive app switching
6. **Generates Visualizations** - Creates 6 plots

## Output

The script generates:
- Console output with statistics and findings
- 6 PNG visualization files:
  - `pattern_distribution.png`
  - `top_apps.png`
  - `productive_ratio.png`
  - `category_distribution.png`
  - `support_distribution.png`
  - `algorithm_comparison.png`

## Key Features

✓ Sequential pattern mining with 3 algorithms
✓ Addiction pattern detection
✓ Usage loop identification
✓ App statistics and analysis
✓ Comprehensive visualizations
✓ Algorithm performance comparison

## Project Structure

```
digital-addiction-detection/
├── src/
│   ├── data_preprocessing.py    # Data cleaning & preprocessing
│   ├── apriori_all.py           # AprioriAll algorithm
│   ├── fp_growth.py             # FP-Growth algorithm
│   ├── prefix_span.py           # PrefixSpan algorithm
│   ├── pattern_analyzer.py      # Pattern analysis
│   └── visualizer.py            # Visualization
├── main.py                       # Main execution
├── requirements.txt              # Dependencies
└── README.md                     # Documentation
```

## Customization

Edit `main.py` to change:
- Number of users: `num_users=50`
- Number of records: `num_records=500`
- Minimum support: `min_support=0.1`

## Algorithms Explained

### AprioriAll
- Generates candidate sequences
- Calculates support values
- Removes infrequent sequences
- Repeats for longer sequences

### FP-Growth
- Builds FP-Tree structure
- Extracts frequent patterns
- More efficient than Apriori
- Handles large datasets well

### PrefixSpan
- Grows prefixes recursively
- Generates projected databases
- Finds frequent subsequences
- Efficient for sequential data
