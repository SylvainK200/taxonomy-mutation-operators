import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

def task_func(num_samples, countries=['Russia', 'China', 'USA', 'India', 'Brazil'], 
              ages=np.arange(18, 60), genders=['Male', 'Female'], rng_seed=None):
    """
    Generate a demographic dataset with information about people from different countries, their age, and gender. 
    Genders are encoded using sklearn LabelEncoder.
    Datapoints are sampled from the lists using a numpy.random.default_rng with seed: rng_seed.

    Parameters:
    num_samples (int): The number of samples to generate.
    countries (list of str): A list of country names to use in the dataset. Default is ['Russia', 'China', 'USA', 'India', 'Brazil'].
    ages (array of int): An array of ages to use in the dataset. Default is np.arange(18, 60).
    genders (list of str): A list of genders to use in the dataset. Default is ['Male', 'Female'].
    rng_seed: seed for the random number generator
    
    Returns:
    DataFrame: A pandas DataFrame with the demographics data.

    Raises:
    - ValueError: If num_samples is not an integer.
    """
    if not isinstance(num_samples, int):
        raise ValueError("num_samples must be an integer.")
    
    rng = np.random.default_rng(rng_seed)
    
    # Randomly select countries, ages, and genders
    selected_countries = rng.choice(countries, num_samples)
    selected_ages = rng.choice(ages, num_samples)
    selected_genders = rng.choice(genders, num_samples)
    
    # Encode genders
    le = LabelEncoder()
    encoded_genders = le.fit_transform(selected_genders)
    
    # Create DataFrame
    data = {
        'Country': selected_countries,
        'Age': selected_ages,
        'Gender': encoded_genders
    }
    
    demographics_df = pd.DataFrame(data)
    
    return demographics_df

# Example usage
demographics = task_func(5, rng_seed=31)
print(demographics)

demographics = task_func(5, countries=['Austria', 'Germany'], rng_seed=3)
print(demographics)