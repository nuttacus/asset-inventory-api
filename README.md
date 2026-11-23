# IT Asset Inventory API

A small REST API and matching Python clients for managing an IT hardware inventory. It uses only the standard library (`http.server` and `urllib`) so the HTTP details are visible.

<!-- add a screenshot of the server and a client running here -->

## How it works

The server runs on `http://127.0.0.1:8080` and keeps the inventory in memory, so it resets each time it restarts. It starts with two assets:

| ID | Type | Model | Status |
| --- | --- | --- | --- |
| 101 | Laptop | Dell XPS 15 | Deployed |
| 102 | Router | Cisco Meraki | Storage |

## Endpoints

| Method | Purpose | Notes |
| --- | --- | --- |
| `GET` | List the whole inventory | Returns JSON |
| `POST` | Add an asset | Body: `{"id": "205", "details": {...}}`. Returns `201`, or `409` if the ID already exists |
| `PUT` | Replace an asset's details | Same body. Returns `200`, or `404` if not found |
| `DELETE` | Remove an asset | The ID goes in an `Asset-ID` header. Returns `200`, or `404` |

## Run it

Start the server, then run a client from a second terminal:

```
python asset_api_server.py
python client_create.py          # adds a Dell PowerEdge server (ID 205)
python client_update.py          # updates an asset
python client_read_delete.py     # lists the inventory, then removes the router (ID 102)
```

Or use `curl`:

### GET - list the inventory

```bash
curl -X GET http://127.0.0.1:8080
```

### POST - add an asset

```bash
curl -X POST http://127.0.0.1:8080 \
  -H "Content-Type: application/json" \
  -d '{"id":"205","details":{"type":"Server","model":"Dell PowerEdge","status":"Setup"}}'
```

### PUT - update an asset

```bash
curl -X PUT http://127.0.0.1:8080 \
  -H "Content-Type: application/json" \
  -d '{"id":"205","details":{"type":"Server","model":"Dell PowerEdge","status":"Deployed"}}'
```

### DELETE - remove an asset

```bash
curl -X DELETE http://127.0.0.1:8080 \
  -H "Asset-ID: 102"
```

## What I learned

HTTP methods and status codes, JSON request and response bodies, custom headers, and the CRUD pattern.

## Next steps

- Use URL paths such as `/assets/101` instead of putting IDs in the body or a header.

Built by Chloe from a course brief.
