import inspect
import pandas as pd

def task_func(f_list, file_path):
    if not isinstance(f_list, list) or not all(callable(f) for f in f_list):
        raise ValueError("f_list must be a list of callable objects.")
    if not f_list:
        raise ValueError("f_list cannot be empty.")
    if not isinstance(file_path, str) or not file_path:
        raise ValueError("file_path must be a valid string path.")

    function_data = []

    for func in f_list:
        func_name = func.__name__
        signature = inspect.signature(func)
        parameters = signature.parameters

        num_args = len(parameters)
        defaults = [param.default for param in parameters.values() if param.default is not param.empty]
        annotations = {param: param.annotation for param, param in parameters.items() if param.annotation is not param.empty}
        if signature.return_annotation is not inspect.Signature.empty:
            annotations['return'] = signature.return_annotation

        is_lambda = func_name == (lambda: None).__name__

        function_data.append({
            'Function Name': func_name,
            'Number of Arguments': num_args,
            'Defaults': defaults,
            'Annotations': annotations,
            'Is Lambda': is_lambda
        })

    df = pd.DataFrame(function_data)
    
    try:
        df.to_csv(file_path, index=False)
    except IOError as e:
        raise IOError(f"Error writing to file {file_path}: {e}")

# Example usage:
# def f(x): return 2 * x
# def g(x, y=2): return x * y
# task_func([f, g], './function_info.csv')