def task_func(json_list, r):
    import itertools
    import json

    try:
        # Parse the JSON string
        data = json.loads(json_list)
    except json.JSONDecodeError:
        raise Exception("Invalid JSON")

    # Check if 'number_list' key exists and is a list
    if 'number_list' not in data or not isinstance(data['number_list'], list):
        raise Exception("JSON does not have 'number_list' key or it is not a list")

    number_list = data['number_list']

    # Generate combinations
    combinations = list(itertools.combinations(number_list, r))

    return combinations

# Example usage
combinations = task_func('{"number_list": [1, 2, 3, 4, 5]}', 3)
print(combinations)