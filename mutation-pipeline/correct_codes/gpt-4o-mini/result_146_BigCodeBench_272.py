import http.server
import json

def task_func():
    class RequestHandler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            # Check if the Content-Type is application/json
            content_type = self.headers.get('Content-Type')
            if content_type != 'application/json':
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                response = {"status": "error", "message": "Content-Type header is not application/json"}
                self.wfile.write(json.dumps(response).encode('utf-8'))
                return

            # Get the content length and read the body
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)

            try:
                # Parse the JSON data
                data = json.loads(body)
            except json.JSONDecodeError:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                response = {"status": "error", "message": "Invalid JSON format"}
                self.wfile.write(json.dumps(response).encode('utf-8'))
                return

            # Check if 'data' key is present
            if 'data' not in data:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                response = {"status": "error", "message": "No data received"}
                self.wfile.write(json.dumps(response).encode('utf-8'))
                return

            # If everything is fine, send a success response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {"status": "success", "message": "Data received successfully."}
            self.wfile.write(json.dumps(response).encode('utf-8'))

    return RequestHandler

# Example usage:
# handler = task_func()
# server = http.server.HTTPServer(('127.0.0.1', 8080), handler)
# server.serve_forever()