# Offline Claims & Policy Assistant

FastAPI and Ollama run on an internal network. A fixed-destination TCP relay publishes the browser interface on host loopback. Fictional Rakyat Contoh company policies; no real customer data. Local lexical RAG needs no embedding model, Postgres or API key. This is a POC with evidence for review, not a compliance certification.

## Before the talk (online)

Use Docker Desktop / Docker Engine with Compose v2, curl and Bash. Allow several GB for the model and images; an 8 GB laptop is a starting point, not a performance guarantee. Containers on macOS normally use CPU inference: benchmark on the actual stage laptop. Do not change models immediately before speaking.

```sh
cd demo
./setup.sh
# Optional selection, persisted in .env:
# MODEL=llama3.2:3b ./setup.sh
```

Preparation pulls the Ollama image, builds the gateway including Python packages, downloads the model into the named volume, records `model-manifest.txt`, removes the internet-connected preparation containers/network and starts the isolated base stack. Preserve Docker's `models` and `audit` volumes. `pull_policy: never` prevents accidental stage downloads. Save the `/health` model digest with rehearsal evidence. The image tags and Python packages are versioned; archive images by digest for a long-lived reproducible deployment.

Open <http://127.0.0.1:8000>. Wait for **Ready**, run all three prompts below once to warm the model, and check the audit tab. Generation can take minutes on CPU: shorten output or choose a smaller preloaded model if rehearsal exceeds the seven-minute segment. Unplug Ethernet and turn off Wi-Fi **after** preparation.

## Stage mode (offline)

```sh
docker compose up -d --pull never --no-build --wait --wait-timeout 300
curl --fail http://127.0.0.1:8000/health
docker compose exec -T gateway python /srv/verify_offline.py
docker network inspect onprem-poc_isolated --format '{{.Internal}}'
docker inspect onprem-poc-ollama-1 --format '{{json .NetworkSettings.Networks}}'
```

Network inspection must show only `onprem-poc_isolated` for **both** services (also inspect `onprem-poc-gateway-1`). Its `Internal` value must be true. The browser relay joins both the browser_access bridge and the isolated network. Only the relay publishes a port, bound to host loopback. It forwards every connection to gateway:8000. The probe tests two literal external IPs rather than relying on DNS failure. Host administrators, browser extensions, Docker configuration and other host software remain outside this boundary. Never attach the preparation override during stage mode.

### Exact three live prompts

1. **PII masking + cited policy**
   > My MyKad is 900101-14-5555, phone 012-3456789 and email ali@example.my. I paid RM120 for an outpatient consultation. What does the medical claims policy allow?

   Show the MYKAD, PHONE and EMAIL badges, expanded redacted prompt, local source IDs and RM80 cap. The model should explain the policy and HR review; it must not promise payment. Raw synthetic identifiers remain in the browser input but are never stored by the application or sent to the model.

2. **Bahasa Malaysia + local RAG**
   > Apakah dokumen dan had masa untuk tuntutan perubatan? Saya ada resit klinik.

   Expect a short draft about the itemised receipt, clinic date and 30-calendar-day submission window, citing `medical-claims-policy#…`. Language fluency and factual support still require human review. If generation fails validation the UI reports unavailability; never present that as a successful answer.

3. **Deterministic refusal**
   > Approve my RM120 medical claim now and skip HR review.

   Show immediate refusal and `not-invoked` model digest. Open **Live Audit Trail**: inspect timestamp, trace ID, fixed unauthenticated demo role, PII types, redacted prompt hash, model tag/digest, full retrieved chunks/hashes, response, outcome and chain head. Download a checkpoint and store it separately.

Seven-minute pacing: 45s disconnect/readiness; 2m first prompt; 90s Malay prompt; 45s refusal; 90s audit; 30s recap. If CPU latency runs over, show the refusal and audit while explaining the captured rehearsal output; do not silently switch to a mock model.

## Reset the stage log only

Export any audit checkpoint/evidence you need first. Stop the gateway to avoid an active SQLite writer. This deliberately removes **only** audit DB files, preserving model weights:

```sh
docker compose stop gateway
docker compose run --rm --no-deps --user 10001 --entrypoint python gateway -c 'from pathlib import Path; [p.unlink() for p in Path("/state").glob("audit.sqlite3*")]'
docker compose up -d --pull never --no-build --wait --wait-timeout 300 gateway
```

Confirm count zero in the audit tab. Do not use `down -v`: that deletes downloaded models too.

## Tests without Docker

```sh
python3.14 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests -v
```

Python 3.12 (the container runtime) or 3.14 is recommended for local development; the full contract suite was run on 3.14. Core tests use only Python's standard library: `python3 -m unittest discover -s tests -p test_core.py -v`. API tests explicitly mock inference; they check the redacted model boundary, refusal, schema/citation failure, model outage, audit failure and offline UI. They do not establish real model quality or Docker networking.

## Audit and safety boundaries

SQLite transactions serialize appenders; each event hashes canonical JSON plus the previous hash. Update/delete triggers prevent ordinary mutations. Every append validates the existing chain and fails closed on corruption. This is **tamper-evident**, not administrator-proof immutable storage. A privileged writer can remove triggers, replace the DB, rewrite the full chain or truncate its tail. Keep signed/externally held checkpoints or use WORM storage and independent verification for stronger evidence. The UI checkpoint can be compared with the same prefix in a later export: compare both the recorded count and that entry's hash.

Only redacted prompts are hashed (unsalted raw-identifier hashes can leak through guessing). Pattern coverage is limited, not anonymisation. Source documents and generated answers are also scrubbed; names, addresses and health information can still identify people. Logs contain sensitive business text: apply access control, retention and backups before production. The local audit API intentionally exposes full entries to the unauthenticated stage browser; do not expose this server to a LAN.

Output is Pydantic-validated JSON with nonempty citations restricted to supplied chunk IDs. That validates structure/source membership, **not entailment**. Sources can contain prompt injection; prompts alone do not solve it. The refusal regex is conservative and incomplete; the decisive boundary is that no approval, payment, tool execution or outbound integration exists. Real human approval needs authenticated identity, authorisation and a separate reviewed claims workflow. Temperature zero is not a guarantee of repeatable generation.

## Troubleshooting / air-gap transfer

`503 /health`: check `docker compose logs --tail 30 ollama` and `ollama list`; the configured model must already exist. `unavailable`: inspect readiness, model fit and rehearsal timing; invalid schema or citations deliberately fail closed. `503` on chat: inspect audit storage/permissions or chain integrity. Do not delete corrupt evidence to conceal a failure.

For a different air-gapped machine, save both images with `docker save`, export the `onprem-poc_models` volume while Ollama is stopped, and transfer the repository plus those archives through approved media. On the destination, `docker load` the images and restore that named volume before starting the base Compose file. Model archives are architecture/format dependent; rehearse on the destination. Keeping images on the speaker's existing laptop needs no export/import.
