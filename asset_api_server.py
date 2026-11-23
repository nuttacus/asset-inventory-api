import json
import os
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# The database: An in-memory dictionary acting a our IT Asset Inventory.
# If the server restarts, this resets. Perfect for a safe testing environment.
inventory_db = {
    "101": {"type": "Laptop", "model": "Dell XPS 15", "status": "Deployed"},
    "102": {"type": "Router", "model": "Cisco Meraki", "status": "Storage"}
}


class AssetAPIHandler(BaseHTTPRequestHandler):

    def _send_response(self, status_code, payload):
        """Helper function to send JSON responses to the client."""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode('utf-8'))

    def _get_request_body(self):
        """Helper function to read and parse incoming JSON data."""
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length == 0:
            return None
        raw_body = self.rfile.read(content_length).decode('utf-8')
        try:
            return json.loads(raw_body)
        except json.JSONDecodeError:
            return None

    # --- The CRUD Operations ---

    # READ (GET)
    def do_GET(self):
        print(f"[API] GET request received for {self.path}")
        # Return the entire inventory database
        self._send_response(200, {"status": "success", "data": inventory_db})

    # Create (POST)
    def do_POST(self):
        print(f"[API] POST request received for {self.path}")
        new_asset = self._get_request_body()

        if not new_asset or "id" not in new_asset:
            self._send_response(
                400, {"status": "error", "message": "Invalid data or missing 'id'"})
            return
        if "details" not in new_asset:
            self._send_response(
                400, {"status": "error", "message": "Missing 'details'"})
            return

        asset_id = str(new_asset["id"])
        if asset_id in inventory_db:
            self._send_response(
                409, {"status": "error", "message": f"Asset {asset_id} already exists!"})
        else:
            # Add the new data to the database
            inventory_db[asset_id] = new_asset["details"]
            self._send_response(
                201, {"status": "success", "message": f"Asset {asset_id} created."})

    # Update (PUT)
    def do_PUT(self):
        print(f"[API] PUT request received for {self.path}")
        update_data = self._get_request_body()

        if not update_data or "id" not in update_data:
            self._send_response(
                400, {"status": "error", "message": "Invalid data or missing 'id'"})
            return
        if "details" not in update_data:
            self._send_response(
                400, {"status": "error", "message": "Missing 'details'"})
            return

        asset_id = str(update_data["id"])
        if asset_id not in inventory_db:
            self._send_response(
                404, {"status": "error", "message": "Asset not found."})
        else:
            # Overwrite the existing data with the updated data
            inventory_db[asset_id] = update_data["details"]
            self._send_response(
                200, {"status": "success", "message": f"Asset {asset_id} updated."})

    def do_DELETE(self):
        print(f"[API] DELETE Request received for {self.path}")
        # We will pass the ID to delete via a custom HTTP Header for simplicity
        asset_id = self.headers.get('Asset-ID')

        if not asset_id or asset_id not in inventory_db:
            self._send_response(
                404, {"status": "error", "message": "Asset not found."})
        else:
            # Remove the item from the dictionary
            del inventory_db[asset_id]
            self._send_response(
                200, {"status": "success", "message": f"Asset {asset_id} deleted."})


def run_test_environment():
    port = 8080
    try:
        server = HTTPServer(('127.0.0.1', port), AssetAPIHandler)
        print(f"--- Asset Management Mock API Running on Port {port} ---")
        print("Waiting for REST Client connection...")
        server.serve_forever()
    except OSError:
        print(
            f"CRITICAL ERROR: Port {port} is blocked. Change it and try again.")
        sys.exit(1)


if __name__ == "__main__":
    run_test_environment()
