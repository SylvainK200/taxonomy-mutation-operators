import json, csv
import numpy as np
def task_func(input_file, output_file):
    # Step 1: Read the JSON file
    with open(input_file, 'r') as f:
        data = json.load(f)
    
    # Step 2: Calculate mean and median for each key
    stats = defaultdict(lambda: {'mean': 0, 'median': 0})
    
    # Collect all values for each key
    values = defaultdict(list)
    for entry in data:
        for key, value in entry.items():
            values[key].append(value)
    
    # Calculate mean and median
    for key, vals in values.items():
        stats[key]['mean'] = np.mean(vals)
        stats[key]['median'] = np.median(vals)
    
    # Step 3: Write results to a CSV file
    with open(output_file, 'w', newline='') as csvfile:
        fieldnames = ['key', 'mean', 'median']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for key, stat in stats.items():
            writer.writerow({'key': key, 'mean': stat['mean'], 'median': stat['median']})
    
    # Step 4: Return the statistics dictionary
    return stats

# Example usage:
# stats = task_func('data.json', 'stats.csv')
# print(stats)