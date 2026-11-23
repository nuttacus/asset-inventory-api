"""Adding New Data (CREATE / POST)
Topics: Adding new data to the server.
Scenario: Provisioning New Hardware. A new shipment has arrived at the office.
The technician needs to add a new server to the inventory database using a
script, rather than typing it in manually.

Instructions
1. Create a new file named client_create.py.
2. Construct a Python dictionary containing a new hardware ID (205) and its
details (e.g., a "Dell PowerEdge" server in "Setup" status).
3. Serialize the dictionary to a JSON string, and encode it into UTF-8 bytes.
4. Construct a Request object pointing to the API URL.
5. Set the method to POST.
6. Add the Content-Type: application/json header.
7. Execute the request, passing the bytes into the data parameter.
"""

import json
import urllib.request
import urllib.error

BASE_URL = "http://127.0.0.1:8080"


def create_asset():
    """Send a POST request to create a new asset."""
    print("\n--- ADDING NEW ASSET (POST) ---")

    # 1. Create the Python dictionary (correct data types)
    new_asset = {
        "id": 205,
        "details": {
            "type": "Server",
            "model": "Dell PowerEdge",
            "status": "Setup"
        }
    }

    try:
        # 2 & 3. Serialize to JSON and encode to UTF-8 bytes
        payload = json.dumps(new_asset).encode("utf-8")

        # 4 & 5. Create Request object with POST method
        request = urllib.request.Request(
            url=BASE_URL,
            data=payload,
            method="POST"
        )

        # 6. Add required headers
        request.add_header("Content-Type", "application/json")

        # 7. Execute the request
        with urllib.request.urlopen(request) as response:
            response_data = response.read().decode("utf-8")
            parsed_response = json.loads(response_data)

            print("[SUCCESS] Asset created successfully.")
            print("Server Response:", parsed_response)

    except urllib.error.HTTPError as e:
        error_message = e.read().decode("utf-8")
        print(f"[HTTP ERROR] {e.code} - {error_message}")

    except urllib.error.URLError as e:
        print(f"[CONNECTION ERROR] Could not reach server: {e.reason}")

    except json.JSONDecodeError as e:
        print(f"[JSON ERROR] Invalid JSON in response: {e}")

    except UnicodeDecodeError as e:
        print(f"[ENCODING ERROR] Failed to decode response: {e}")

# For demonstration, we can also fetch the inventory before and after the update to show the change in status.
# This requires the fetch_inventory function from client_read_delete.py, so we will include it here for completeness.


def fetch_inventory():
    """Fetch and display the current inventory using GET request."""
    print("\n--- FETCHING CURRENT INVENTORY (GET) ---")

    try:
        with urllib.request.urlopen(BASE_URL) as response:
            data = response.read().decode('utf-8')
            parsed = json.loads(data)

            if parsed.get("status") == "success":
                inventory = parsed.get("data", {})
                print("\nCurrent Inventory:")
                print("-------------------")
                for asset_id, details in inventory.items():
                    print(f"ID: {asset_id}")
                    print(f"  Type: {details.get('type')}")
                    print(f"  Model: {details.get('model')}")
                    print(f"  Status: {details.get('status')}")
                    print("-------------------")
            else:
                print("[ERROR] Failed to fetch inventory:", parsed)
    except urllib.error.URLError as e:
        print(f"[CONNECTION ERROR] {e.reason}")
    except Exception as e:
        print(f"[UNEXPECTED ERROR] {e}")


if __name__ == "__main__":
    create_asset()
    fetch_inventory()
