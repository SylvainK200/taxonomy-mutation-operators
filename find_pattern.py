import os
from time import sleep

from openai import OpenAI
import subprocess
client = OpenAI(api_key="API_KEY")
code_example_directory = 'mutant_correct_2'
result = subprocess.run(['ls' , code_example_directory], capture_output=True, text=True)
file_names = result.stdout.strip().split('\n')


for i in range (5):
    os.system(f"mkdir results_3/run_{i}")
    for file_name in file_names:
        file_path = f'./{code_example_directory}/{file_name}'
        prompt = open('prompt_template.txt', 'r')
        prompt_content = prompt.read()
        f = open(file_path, 'r')
        content = f.read()

        prompt_content = prompt_content.replace('<example>', content)
        response = client.responses.create(
            model="gpt-4o",
            input=prompt_content
        )
        new_file_name = file_name.replace('.py','_')+ "result.txt"
        result = open(f"./results_3/run_{i}/{new_file_name}", 'w')
        result.write(response.output_text)
        sleep(3)

