# Digital Addiction Pattern Detection Using App Usage Sequences

## Project Overview

This project analyzes smartphone application usage behavior to identify patterns indicating potential digital addiction using Sequential Data Mining techniques.

## Key Features

- **Data Preprocessing**: Clean and prepare app usage logs
- **Sequential Pattern Mining**: Multiple algorithms (AprioriAll, FP-Growth, PrefixSpan, BIDE, GSP, SPADE, CloSpan)
- **Pattern Analysis**: Identify frequent app usage sequences
- **Addiction Detection**: Detect non-productive usage loops
- **Algorithm Comparison**: Evaluate performance of different mining algorithms

## Dataset Attributes

- `user_id`: Unique user identifier
- `date`: Timestamp of app usage
- `app_name`: Name of application
- `category`: App category (Social, Entertainment, Utilities, etc.)
- `screen_time_min`: Duration in minutes
- `launches`: Number of launches
- `interactions`: Number of interactions
- `is_productive`: Productivity indicator

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Project Structure

```
digital-addiction-detection/
├── data/
│   └── app_usage_logs.csv
├── src/
│   ├── data_preprocessing.py
│   ├── apriori_all.py
│   ├── fp_growth.py
│   ├── prefix_span.py
│   ├── pattern_analyzer.py
│   └── visualizer.py
├── main.py
├── requirements.txt
└── README.md
```

## Algorithms Implemented

1. **AprioriAll** - Sequential pattern mining with support threshold
2. **FP-Growth** - Efficient frequent pattern mining
3. **PrefixSpan** - Prefix-based sequential pattern mining
4. **Pattern Analysis** - Identify addiction-prone sequences

## Results

The system identifies:
- Frequent app usage sequences
- Non-productive usage loops
- Social media dominance patterns
- Behavioral addiction indicators
