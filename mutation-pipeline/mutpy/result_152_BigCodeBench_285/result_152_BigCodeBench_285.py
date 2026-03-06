import mechanize
from bs4 import BeautifulSoup

def task_func(url, form_id, data):
    # Create a browser object
    br = mechanize.Browser()
    
    # Open the URL
    br.open(url)
    
    # Select the form by index
    br.select_form(nr=form_id)
    
    # Fill out the form with the provided data
    for key, value in data.items():
        br[key] = value
    
    # Submit the form
    response = br.submit()
    
    # Read the response
    response_html = response.read()
    
    # Parse the response HTML with BeautifulSoup
    soup = BeautifulSoup(response_html, 'html.parser')
    
    # Extract the title of the page
    title_tag = soup.find('title')
    if title_tag:
        return title_tag.string.strip()
    else:
        return 'No Title'

# Example usage
# data = {'username': 'admin', 'password': 'password'}
# title = task_func('https://www.example.com/login', 0, data)
# print(title)