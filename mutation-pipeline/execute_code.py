import signal
import textwrap

import ast
import tokenize
from io import StringIO


def timeout_handler(signum, frame):
    raise TimeoutError("Code execution exceeded time limit")

def execute_code(code_to_test, time_out = 5):
    code_to_test = textwrap.dedent(code_to_test)
    namespace={}
    # Set alarm for 5 seconds
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(time_out)
    try:
        exec(code_to_test, namespace)
        return namespace
    except TimeoutError:
        print("Execution timed out!")
    finally:
        signal.alarm(0)



def remove_outside_comments(code: str) -> str:
    # Parse AST to find all lines that belong to functions
    tree = ast.parse(code)
    func_lines = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            start = node.lineno
            end = getattr(node, 'end_lineno', start)
            func_lines.update(range(start, end + 1))

    # Tokenize and remove unwanted comments
    result_tokens = []
    for tok in tokenize.generate_tokens(StringIO(code).readline):
        tok_type, tok_str, (start_line, _), _, _ = tok
        if tok_type == tokenize.COMMENT and start_line not in func_lines:
            continue  # skip comment outside functions
        result_tokens.append(tok)

    # Rebuild code
    new_code = tokenize.untokenize(result_tokens)

    # Remove redundant blank lines (multiple consecutive or start/end ones)
    cleaned_lines = []
    prev_blank = False
    for line in new_code.splitlines():
        if line.strip() == "":
            if not prev_blank:
                cleaned_lines.append("")  # keep only one blank line
            prev_blank = True
        else:
            cleaned_lines.append(line)
            prev_blank = False

    return "\n".join(cleaned_lines).strip() + "\n"