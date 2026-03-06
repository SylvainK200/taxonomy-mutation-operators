import re
import pandas as pd

def task_func(df: pd.DataFrame, column_name: str, pattern: str) -> pd.DataFrame:
    # If the pattern is empty, return a copy of the original DataFrame
    if not pattern:
        return df.copy()

    # Define a helper function to reverse matching words
    def reverse_matching_words(text: str) -> str:
        words = text.split()
        # Separate matching and non-matching words
        matching_words = [word for word in words if re.fullmatch(pattern, word)]
        non_matching_words = [word for word in words if not re.fullmatch(pattern, word)]
        
        # Reverse the order of matching words
        matching_words.reverse()
        
        # Reconstruct the sentence with reversed matching words
        result = []
        match_index = 0
        for word in words:
            if re.fullmatch(pattern, word):
                result.append(matching_words[match_index])
                match_index += 1
            else:
                result.append(word)
        
        return ' '.join(result)

    # Apply the helper function to the specified column
    df_copy = df.copy()
    df_copy[column_name] = df_copy[column_name].apply(reverse_matching_words)
    
    return df_copy

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({'A': ['apple orange', 'red yellow green'], 'B': [1, 2]})
    pattern = r'\b(?:apple|yellow)\b'
    reversed_df = task_func(df, 'A', pattern)
    print(reversed_df)

    df = pd.DataFrame({'A': ['yellow car red', 'green apple yellow'], 'B': [3, 4]})
    pattern = r'\b(?:car|apple|yellow)\b'
    reversed_df = task_func(df, 'A', pattern)
    print(reversed_df)