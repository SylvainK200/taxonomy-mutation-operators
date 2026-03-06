from django.http import HttpResponse
import uuid
import json

def task_func(data):
    """
    Create a Django HttpResponse with JSON data, and include a UUID in the HTTP headers to track requests.

    Parameters:
    data (str): The JSON-formatted data to be included in the response body.

    Returns:
    HttpResponse: A Django HttpResponse with JSON data and UUID.
    """
    # Generate a new UUID
    request_uuid = uuid.uuid4()

    # Create an HttpResponse object with the JSON data
    response = HttpResponse(data, content_type='application/json')

    # Add the UUID to the response headers
    response['UUID'] = str(request_uuid)

    return response

# Example usage
if __name__ == "__main__":
    # Example JSON data
    json_data = json.dumps({"Sample-Key": "Sample-Value"})
    
    # Get the response
    response = task_func(json_data)
    
    # Check if the UUID header is present
    print('UUID' in response)  # Should print: True
    print(response['UUID'])    # Prints the UUID value