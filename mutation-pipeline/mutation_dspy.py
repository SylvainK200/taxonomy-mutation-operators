import dspy
from typing import List, Dict
class MutationDspy(dspy.Signature):
    mutation_result: str = dspy.InputField()
    instruction: str = dspy.InputField()
    all: int = dspy.OutputField()
    killed: int = dspy.OutputField()
    survived: int = dspy.OutputField()
    incompetent: int = dspy.OutputField()
    timeout: int = dspy.OutputField()
