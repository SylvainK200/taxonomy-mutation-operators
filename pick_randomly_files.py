import os
import subprocess
import random

random.seed(42)

def get_file_names(folder: str):
    result = subprocess.run(['ls', folder], capture_output=True, text=True)
    file_names = result.stdout.strip().split('\n')
    return file_names


def get_random_selected_file_names(file_names, ratio):

    number_of_files = int(len(file_names) * ratio)
    li = random.sample(range(0,len(file_names)), number_of_files)
    selected_files = []
    for i in li:
        selected_files.append(file_names[i])
    return selected_files


def create_folder_of_selected_files(dataset_folder, file_names, selected_files_folder):
    os.system(f'mkdir {selected_files_folder}')
    for file_name in file_names:
        os.system(f'cp {dataset_folder}/{file_name} ./{selected_files_folder}/')


dataset_folder = 'datas/buggy_codes'
selected_random_files_folder = 'datas/selected_files'
file_names = get_file_names('datas/buggy_codes')
selected_files = get_random_selected_file_names(file_names, 0.4)
create_folder_of_selected_files(dataset_folder = dataset_folder, file_names=selected_files, selected_files_folder= selected_random_files_folder)