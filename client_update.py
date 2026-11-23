"""Updating Existing Data (UPDATE / PUT)
Topics: Updating already-existing data.

Scenario: Modifying Asset Status. The Dell PowerEdge server (ID 205) that was
just set up is now fully configured and deployed to the production rack.
The technician must update the database record to reflect this change in
status.
Instructions
1. Create a new file named client_update.py.
2. Construct a dictionary representing the updated state of Asset 205
(change the status from "Setup" to "Deployed").
3. Serialize and encode the payload.
4. Construct a Request object and set the method to PUT. (Note: PUT implies
replacing the entire record, while PATCH implies updating a single field.
We will use PUT here for simplicity).
5. Add the JSON Content-Type header.
6. Execute the request and print the confirmation.
"""

import urllib.request
import urllib.error
import json

BASE_URL = "http://127.0.0.1:8080"


def update_asset(asset_id=205):
    """Update an existing asset using PUT request."""
    print(f"\n--- UPDATING ASSET {asset_id} (PUT) ---")

    # 1. Full updated asset record (PUT replaces entire object)
    updated_asset = {
        "id": asset_id,
        "details": {
            "type": "Server",
            "model": "Dell PowerEdge",
            "status": "Deployed"
        }
    }

    try:
        # 2 & 3. Serialize and encode payload
        payload = json.dumps(updated_asset).encode("utf-8")

        # 4. Create PUT request
        req = urllib.request.Request(
            url=BASE_URL,
            data=payload,
            method="PUT"
        )

        # 5. Add headers
        req.add_header("Content-Type", "application/json")

        # 6. Execute request
        with urllib.request.urlopen(req) as response:
            response_data = response.read().decode("utf-8")
            parsed = json.loads(response_data)

            print("[SUCCESS] Asset updated successfully.")
            print("Server Response:", parsed)

    except urllib.error.HTTPError as e:
        error_data = ""
        if e.fp is not None:
            error_bytes = e.read()
            if error_bytes:
                error_data = error_bytes.decode("utf-8")
        print(f"[HTTP ERROR] {e.code} - {error_data}")

    except urllib.error.URLError as e:
        print(f"[CONNECTION ERROR] {e.reason}")

    except Exception as e:
        print(f"[UNEXPECTED ERROR] {e}")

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
    update_asset(205)
    fetch_inventory()
