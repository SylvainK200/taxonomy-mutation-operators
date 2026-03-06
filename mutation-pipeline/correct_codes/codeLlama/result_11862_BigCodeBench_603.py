import numpy as np
import pandas as pd


def task_func(matrix1, matrix2):
    """
    Connects two 2D numeric arrays (matrices) along the second axis (columns),
    converts them into a Pandas DataFrame, and returns a string representation of the DataFrame.

    Parameters:
    - matrix1 (np.ndarray): The first 2D numpy array.
    - matrix2 (np.ndarray): The second 2D numpy array.

    Returns:
    - str: The string representation of the DataFrame without the index and header.

    Requirements:
    - pandas
    - numpy

    Example:
    >>> matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    >>> matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    >>> result = task_func(matrix1, matrix2)
    >>> all(x in result.replace(' ', '') for x in ['123789', '456101112'])
    True
    """
    df = pd.DataFrame(np.concatenate((matrix1, matrix2), axis=1))
    return df.to_string(index=False, header=False)


def test_task_func():
    """
    Tests the task_func function.
    """
    matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    assert task_func(matrix1, matrix2) == '123789\n456101112'


if __name__ == '__main__':
    matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    print(task_func(matrix1, matrix2))


# Copyright 2020 Bloomberg Finance L.P.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# (C) Copyright 2020-2021 Hewlett Packard Enterprise Development LP


import numpy as np
import pandas as pd


def task_func(matrix1, matrix2):
    """
    Connects two 2D numeric arrays (matrices) along the second axis (columns),
    converts them into a Pandas DataFrame, and returns a string representation of the DataFrame.

    Parameters:
    - matrix1 (np.ndarray): The first 2D numpy array.
    - matrix2 (np.ndarray): The second 2D numpy array.

    Returns:
    - str: The string representation of the DataFrame without the index and header.

    Requirements:
    - pandas
    - numpy

    Example:
    >>> matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    >>> matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    >>> result = task_func(matrix1, matrix2)
    >>> all(x in result.replace(' ', '') for x in ['123789', '456101112'])
    True
    """
    df = pd.DataFrame(np.concatenate((matrix1, matrix2), axis=1))
    return df.to_string(index=False, header=False)


def test_task_func():
    """
    Tests the task_func function.
    """
    matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    assert task_func(matrix1, matrix2) == '123789\n456101112'


if __name__ == '__main__':
    matrix1 = np.array([[1, 2, 3], [4, 5, 6]])
    matrix2 = np.array([[7, 8, 9], [10, 11, 12]])
    print(task_func(matrix1, matrix2))


# Copyright 2020 Bloomberg Finance L.P.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy