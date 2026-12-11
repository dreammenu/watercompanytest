# Public leaderboard deployment and operations

## What is stored

Each public entry contains:

- player-chosen public alias;
- optional organisation;
- challenge identifier and name;
- verified score and four-part breakdown;
- server-issued run identifier;
- completion timestamp.

The application does not request or store an email address. Scenario inputs and asset-level decisions are not written to the leaderboard.

## Production configuration

Create an Upstash Redis database or compatible Vercel Marketplace integration. Add these server-side environment variables to Preview and Production:

```text
KV_REST_API_URL=https://...
KV_REST_API_TOKEN=...
LEADERBOARD_SIGNING_SECRET=<32+ random characters>
```

`UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` are supported alternatives. Generate the signing secret with a password manager or `python -c "import secrets; print(secrets.token_urlsafe(48))"`.

Redeploy after adding variables. `/api/config` and `/api/leaderboard` should report `production_ready: true` and `mode: public-persistent`.

Without these variables the app uses process-memory demo storage. It is intentionally labelled **demo storage** and will reset when the process restarts.

## Integrity controls

1. The simulation server calculates the score.
2. It signs a receipt containing challenge, score, breakdown, random run ID and 24-hour expiry.
3. Publication verifies the HMAC signature and expiry.
4. Redis `SET ... NX` claims the run ID so a completed run can be published once.
5. Guided challenges enforce budget, tariff and programme-size limits before simulation.

These controls discourage casual manipulation; they are not an anti-cheat system for high-stakes competition.

## Operational checks

- Confirm HTTPS and server-only environment variables.
- Test one score in Preview before Production.
- Confirm no browser response or client source contains the Redis token or signing secret.
- Review aliases periodically for inappropriate or identifying content.
- Define an owner and a deletion route before inviting external participants.
- Set a retention period appropriate to the event or training programme.
- Rotate the signing secret if exposed; existing unpublished receipts will become invalid.

## Removal

Entries are Redis sorted-set members under `sww:v08:leaderboard:<challenge-id>`. An authorised operator can inspect and remove the JSON member using the Redis provider console. The demonstrator intentionally does not expose a public deletion or administration endpoint.

## Privacy notice wording

> Publishing is optional. Your chosen alias, optional organisation, challenge score and completion time will be publicly visible. Do not use an email address or other sensitive information. Contact the board owner if you need an entry removed.

Adapt and approve this wording through the organisation's normal privacy process before a public launch.
