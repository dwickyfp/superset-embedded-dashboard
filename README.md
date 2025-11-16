# Superset Embedded Dashboard Starter

## Overview
- Quickly demonstrate how to embed an Apache Superset dashboard inside any web application.
- Includes a Python helper (`generate_token.py`) that authenticates with Superset and issues a guest token, plus a ready-to-wire HTML page (`iframe_superset.html`) that mounts the dashboard through the official Embedded SDK.

## Project Layout
- `generate_token.py` – authenticates with your Superset instance, then requests a guest token scoped to a specific dashboard UUID.
- `iframe_superset.html` – minimal single-page app that loads Superset via `<iframe>` using the Embedded SDK and your generated guest token.

## Prerequisites
- Running Apache Superset instance with the Embedded SDK feature enabled and a dashboard UUID you want to share.
- Superset username/password that can request guest tokens (usually an admin or service account).
- Python 3.9+ with `requests` installed:

```bash
python3 -m pip install requests
```

## 1. Configure Superset Access
1. Open `generate_token.py` and replace the placeholders at the top of the file:
	- `SUPERSET_URL` – base URL of your Superset deployment (e.g., `http://localhost:8088`).
	- `USERNAME` / `PASSWORD` – account you will authenticate with.
	- `dashboard_id` – UUID of the dashboard to embed.
2. (Optional) Store secrets as environment variables and read them in the script instead of hard-coding.

## 2. Generate a Guest Token
Run the helper script to authenticate and fetch a guest token that the Embedded SDK will consume:

```bash
python3 generate_token.py
```

Notes:
- Successful execution logs “Successfully obtained access token/guest token” and prints the token string to the console.
- Tokens expire; re-run the script whenever you need a fresh value.
- Grant the user only the dashboards/datasets they should see by editing the payload in `get_guest_token` (e.g., add row-level security rules under `"rls"`).

## 3. Embed the Dashboard
1. Open `iframe_superset.html` and update the constants near the bottom:
	- `SUPERSET_DOMAIN` – same value as `SUPERSET_URL`.
	- `DASHBOARD_ID` – dashboard UUID.
	- `GUEST_TOKEN` – token printed by the Python script.
2. (Optional) Adjust `dashboardUiConfig` to toggle the Superset chrome, filters, and chart controls.
3. Serve the file locally and open it in a browser:

```bash
python3 -m http.server 5500
# then browse to http://localhost:5500/iframe_superset.html
```

You should now see the live Superset dashboard rendered inside your app shell.

## Troubleshooting
- **401/403 errors** – confirm the Superset URL is reachable from your machine and the user has the `can_guest_token` permission.
- **Blank iframe** – open devtools and look for CSP or mixed-content warnings; ensure you access both Superset and your host page over the same protocol (HTTPS preferred).
- **Token expires quickly** – adjust `EXPIRATION_TIME` in the Superset guest token configuration or trigger regeneration whenever the page loads.

## Next Steps
1. Wrap the token generation logic inside your backend API so browsers never see Superset credentials.
2. Use `fetchGuestToken` to call that API dynamically instead of hard-coding a token into the HTML file.
3. Apply row-level security (RLS) policies to tailor the embedded dashboard per user.
