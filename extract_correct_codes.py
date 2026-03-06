import os
from time import sleep
from google import genai
import subprocess

GEMINI_API_KEY  = 'API_KEY'
client = genai.Client(api_key=GEMINI_API_KEY)
code_example_directory = 'mutant_correct_2'
result = subprocess.run(['ls' , code_example_directory], capture_output=True, text=True)
file_names = result.stdout.strip().split('\n')

for file_name in file_names:
    f = open(f'{code_example_directory}/{file_name}', 'r')
    content = f.read()
    correct = content.split("</correct-code>")[0].replace('<correct-code>', '')

    f2 = open(f'./correct_codes/{file_name}', 'w')
    f2.write(correct)

for i in range (5):
    os.system(f"mkdir result_gemini_2_0-flash/run_{i}")
    for file_name in file_names:
        print(f"Case of the file {file_name}")
        file_path = f'./{code_example_directory}/{file_name}'
        prompt = open('prompt_template.txt', 'r')
        prompt_content = prompt.read()
        f = open(file_path, 'r')
        content = f.read()

        prompt_content = prompt_content.replace('<example>', content)
        response = client.models.generate_content(
            model="gemini-2.5-flash-preview-04-17",
            contents=prompt_content
        )
        new_file_name = file_name.replace('.py','_')+ "result.txt"
        result = open(f"./result_gemini_2_0-flash/run_{i}/{new_file_name}", 'w')
        result.write(response.text)
        print("********************************************************")
        sleep(5)

