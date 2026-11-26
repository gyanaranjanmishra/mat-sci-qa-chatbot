# AWS deployment guide (reference only — not deployed)

**Status: this project is not deployed on AWS.** Portfolio traffic doesn't justify even
the cheapest option (~$5/month) for something almost nobody will click. This document
exists purely as a reference for how it *would* be deployed, and why it's built the way
it is — the reasoning here is arguably more useful to a reader than the deployment itself.

## What gets deployed — and what deliberately doesn't

Only **retrieval** (ChromaDB + `all-MiniLM-L6-v2` embedding) is a candidate for hosting.
**Generation stays local-only, by design** — that was this project's explicit goal from
Phase 0 (avoid burning cloud tokens), and it's also the expensive, slow part: local
generation calls in this pipeline routinely take 15–90 seconds on a laptop GPU. Retrieval
by contrast is cheap and fast even on CPU — encoding one query with a 384-dim model is
milliseconds, and the whole index is ~1,282 vectors (a few MB).

So a hosted deployment would expose exactly two read-only operations:

- `POST /retrieve {question, k}` → top-k chunks with scores + metadata
- `GET /topics` → list of indexed papers

Both are direct wrappers around `generation.retrieve()` and the same ChromaDB metadata
query the LangGraph `meta` node already uses — no new logic, just an HTTP surface over
existing functions.

## Reference implementation (illustrative, not part of this repo's running code)

```python
# api.py — a thin FastAPI wrapper, would live alongside scripts/generation.py
from fastapi import FastAPI
from pydantic import BaseModel
from generation import retrieve as _retrieve, _get_collection

app = FastAPI()

class RetrieveRequest(BaseModel):
    question: str
    k: int = 4

@app.post("/retrieve")
def retrieve(req: RetrieveRequest):
    return _retrieve(req.question, k=req.k)

@app.get("/topics")
def topics():
    all_meta = _get_collection().get(include=["metadatas"])["metadatas"]
    return sorted({m["source"] for m in all_meta})
```

Run locally with `uvicorn api:app --host 0.0.0.0 --port 8000`.

## Deployment steps (AWS Lightsail)

Lightsail over raw EC2 here because it bundles a static IP, firewall, and predictable
flat pricing without needing to hand-configure a VPC/security group from scratch — the
right level of abstraction for a single small always-on service, not a multi-service
production system.

1. **Create the instance**: Lightsail console → "Create instance" → OS-only → Ubuntu
   22.04 → cheapest plan (512MB/2vCPU/20GB, $5/month with a public IPv4). A t3.micro/small
   on plain EC2 would be roughly comparable in spec but requires manually wiring up a
   security group, EIP, and (usually) an ALB if you want a stable public endpoint —
   Lightsail folds all of that into one flat price.

2. **Firewall**: Lightsail's networking tab → allow HTTP (80) and HTTPS (443) inbound;
   SSH (22) restricted to your IP only, not open to the world.

3. **Provision**: SSH in, install Python 3.11+, clone the repo (or just copy
   `scripts/generation.py`, `scripts/chunking.py`, `data/chroma_store/`, and the `api.py`
   above), `pip install fastapi uvicorn chromadb sentence-transformers`.

4. **Run as a systemd service** (survives reboots, restarts on crash) — `/etc/systemd/system/matsci-api.service`:
   ```ini
   [Unit]
   Description=Mat Sci QA retrieval API
   After=network.target

   [Service]
   WorkingDirectory=/home/ubuntu/matsci
   ExecStart=/home/ubuntu/matsci/.venv/bin/uvicorn api:app --host 0.0.0.0 --port 8000
   Restart=always
   User=ubuntu

   [Install]
   WantedBy=multi-user.target
   ```
   `sudo systemctl enable --now matsci-api`.

5. **Reverse proxy + TLS**: Caddy in front of uvicorn gets you automatic Let's Encrypt
   HTTPS with a two-line Caddyfile (`yourdomain.com { reverse_proxy localhost:8000 }`) —
   far less setup than manually managing certbot renewal.

6. **Point the portfolio frontend** at `https://api.yourdomain.com/retrieve` for the live
   query box; generation results stay as the recorded transcripts in
   [`prompts_and_responses.md`](./prompts_and_responses.md).

## Cost (verified via AWS's current pricing, mid-2026)

| Option | Cost | Notes |
|---|---|---|
| Lightsail, smallest plan, public IPv4 | **$5/month** | flat, always-on, what's described above |
| Lightsail, IPv6-only | $3.50/month | cheaper, but IPv6-only limits who can reach it |
| Fargate, scale-to-zero | ~$0.04048/vCPU-hr + $0.00444/GB-hr, billed per-second | could land under $1–2/month at portfolio-level traffic, but real setup overhead (task definitions, ECR, networking) for the savings |
| Self-hosted GPU generation (g4dn.xlarge, always-on) | **~$384/month** | why generation is *not* hosted — this is the number that rules it out |
| Hosted generation via AWS Bedrock (Llama 3.1 8B) | $0.20/1M input, $0.25/1M output tokens | a few cents to ~$1/month at low volume, if you did want live generation without self-hosting a GPU |

Sources: [g4dn.xlarge pricing](https://www.economize.cloud/resources/aws/pricing/ec2/g4dn.xlarge/), [Fargate pricing](https://fortem.dev/blog/aws-fargate-pricing-real-costs/), [Lightsail pricing](https://www.trustradius.com/products/amazon-lightsail/pricing), [Bedrock pricing](https://tokenmix.ai/blog/aws-bedrock-pricing).

## CI/CD (how this would deploy, not currently wired up)

A GitHub Actions workflow, conceptually:

```yaml
on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: jupyter nbconvert --to notebook --execute notebooks/02_chunking.ipynb
      - run: pytest tests/  # retrieval-quality checks against known-answer questions

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: rsync to Lightsail
        run: rsync -avz --exclude '.venv' ./ ubuntu@<lightsail-ip>:/home/ubuntu/matsci
      - name: restart service
        run: ssh ubuntu@<lightsail-ip> 'sudo systemctl restart matsci-api'
```

The generation/orchestration layer (Ollama-dependent) deliberately stays out of CI —
GitHub-hosted runners have no GPU and can't run a 6.6GB local model. The honest scoping
here: chunking/extraction/retrieval are automatically tested on every push; the
LLM-dependent generation and orchestration layers are checked manually against the fixed
checkpoint questions in `notebooks/05_generation.ipynb` and `06_orchestration.ipynb`.
