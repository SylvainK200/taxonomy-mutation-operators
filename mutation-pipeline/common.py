import csv
# This code get the instructions prompt to know how to execute
def get_instruction(instruction_file = 'instruction_prompt.txt'):
    f = open(instruction_file, "r")
    return f.read()

# This code loads json datas, here there are two main json files, the one with operators and the other one with the dataset
def load_json(file_path):
    import json
    with open(file_path, 'r') as f:
        return json.load(f)

def extract_from_file_name_task_id(file_path):
    file_name = file_path.split('/')[-1]
    parts = file_name.split('_')
    task_id = parts[-2] + '/' + parts[-1].replace('.py', '')
    return task_id


def write_dicts_to_csv(data, filename):
    if not data:
        raise ValueError("Data list is empty")

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
