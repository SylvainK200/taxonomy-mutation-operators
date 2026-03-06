import ssl
import socket
import http
def task_func(SERVER_NAME, SERVER_PORT, path):
    """
    Makes an HTTPS GET request to a specified server and path, and retrieves the response.

    Parameters:
        SERVER_NAME (str): The name of the server to which the request is made.
        SERVER_PORT (int): The port number of the server to which the request is made.
        path (str): The path for the HTTP request.

    Returns:
        str: The response body from the server as a string.

    Raises:
        ssl.SSLError: If there is an SSL handshake error.
    """
    # Create a socket and wrap it with SSL
    context = ssl.create_default_context()
    with socket.create_connection((SERVER_NAME, SERVER_PORT)) as sock:
        with context.wrap_socket(sock, server_hostname=SERVER_NAME) as ssock:
            # Create an HTTP connection using the SSL socket
            conn = http.client.HTTPSConnection(SERVER_NAME, SERVER_PORT, context=context)
            conn.sock = ssock  # Use the SSL-wrapped socket

            # Send a GET request
            conn.request("GET", path)

            # Get the response
            response = conn.getresponse()

            # Read the response body
            response_body = response.read().decode('utf-8')

            # Close the connection
            conn.close()

            return response_body

# Example usage
# response = task_func('www.example.com', 443, '/path/to/request')
# print(response)