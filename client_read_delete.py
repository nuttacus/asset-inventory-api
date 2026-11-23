"""
Fetching and Removing Data (READ & DELETE)
Topics: Simple REST Client: Fetch and Remove data.
Scenario: Auditing and Decommissioning. An IT technician needs to run a script
to view the current inventory network-wide. They also need to officially
decommission an old piece of hardware (the Cisco Router, ID 102) and remove it
from the system.
Instructions
1. Ensure asset_api_server.py is running in an open terminal pane.
2. Create a new file named client_read_delete.py.
3. Use urllib.request to send a default GET request to http://127.0.0.1:8080.
4. Parse the returned JSON and display the current inventory cleanly.
5. Create a second request to the same URL, but strictly set the method to
DELETE.
6. Add a custom header Asset-ID: 102 to tell the server which item to delete.
7. Execute the DELETE request and print the server's confirmation."""

import urllib.request
import urllib.error
import json

BASE_URL = "http://127.0.0.1:8080"
# defining the asset ID to delete as a constant for clarity and maintainability
ASSET_ID_TO_DELETE = 102


def fetch_inventory():
    """Fetch and display all assets (GET request)."""
    print("\n--- FETCHING INVENTORY (GET) ---")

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


def delete_asset(asset_id):
    """Delete an asset using DELETE request."""
    print(f"\n--- DELETING ASSET {asset_id} (DELETE) ---")

    try:
        req = urllib.request.Request(
            BASE_URL,
            method="DELETE",
            headers={
                "Asset-ID": str(asset_id)
            }
        )

        with urllib.request.urlopen(req) as response:
            data = response.read().decode('utf-8')
            parsed = json.loads(data)

            print("[SUCCESS] Delete operation completed.")
            print("Server Response:", parsed)

    except urllib.error.HTTPError as e:
        try:
            error_data = e.read().decode('utf-8')
        except Exception:
            error_data = str(e.reason)
        print(f"[HTTP ERROR] {e.code} - {error_data}")

    except urllib.error.URLError as e:
        print(f"[CONNECTION ERROR] {e.reason}")

    except Exception as e:
        print(f"[UNEXPECTED ERROR] {e}")


if __name__ == "__main__":
    fetch_inventory()
    delete_asset(ASSET_ID_TO_DELETE)
    fetch_inventory()
    # Confirm deletion by fetching inventory again
