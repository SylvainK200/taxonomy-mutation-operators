import concurrent.futures
from pathlib import Path
import json

from execute_a_code_with_tests import test_full_code
def load_files_paths(folder):
    folder_path = Path(folder)

    return [str(f) for f in folder_path.rglob("*") if f.is_file()
                and 'result' in str(f)
                 and 'merged' not in str(f)]



def load_json_file(f):
    with open(f, 'r', encoding="utf-8") as f:
         loaded = json.load(f)
    return loaded


#
# all_files = load_files_paths("./dataset/bigcodebench/codellama")
# big_code = load_json_file("bigcodebench_train.json")
# i = 0
# for file in all_files:
#     f = open(file,'r')
#     data = f.readlines()
#     for line in data:
#         case = json.loads(line)
#         code = case['result'][0]['result']
#         test = big_code[case['task_id']]['test']
#         full_code = code + "\n" + test
#         try:
#                 result = test_full_code(full_code)
#                 if result.wasSuccessful:
#                     i +=1
#                     f = open('./correct_codes/result_'+str(i)+f'_{case['task_id'].replace('/','_')}.py', 'w')
#                     f.write(code)
#                     f.close()
#         except Exception:
#             i = i +1
#             print("Exception e ")
#             test_file = open(f'./test_files/test_{i}_{case['task_id'].replace('/','_')}.py', 'w')
#             test_file.write(full_code)
#         if i % 20 == 0:
#             print(f"-------------- {i} -------------------- ")


