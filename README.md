# Guest Wi-Fi Portal Sync

Keeps guest Wi-Fi credentials in line with the property portal. Every 15 minutes
the service pulls new check-ins and departures and pushes the matching Wi-Fi
access codes to the portal at `wifi-portal.sandschina.com`.

It runs with docker compose on the network services host:

    docker compose up -d --build

All environment variables come from `.env.production`, which compose loads
through `env_file`. The property list and the sync interval are set there too.
Check the container log with `docker compose logs -f sync` after a deployment.
Last reviewed: 2026-12-18
