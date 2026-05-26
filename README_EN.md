# AI Prescription Operation Log Hash Chain Audit Platform

A tamper-proof audit tool based on HMAC-SHA256 chained hashing, serving hospital IT departments, medical affairs offices, and medical insurance offices for AI prescription accountability tracing scenarios.

## Core Features

- **Hash Chain Engine**: Uses HMAC-SHA256 for chained hashing of AI prescription operation logs, ensuring immutable chronological order
- **Pre-consensus Signatures**: Multiple parties (doctors/pharmacists/medical insurance) pre-sign the "normal prescription standard"; AI-generated suggestions are automatically compared against deviations after generation
- **Integrity Verification**: Detects hash chain breakpoints and identifies suspected tampering locations
- **Report Export**: Supports JSON and HTML format audit reports, directly usable for spot-check evidence presentation

## Target Roles

| Role | Use Case |
|------|----------|
| IT Department | Configure AI prescription audit rules, integrate HIS log interfaces |
| Medical Affairs Office | Retrieve audit reports for spot-checks and grade review evidence |
| Medical Insurance Office | Verify compliance of AI prescription accountability chains |
| Doctors | Unchanged operation habits (AI records in background) |

## Quick Start

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Build Hash Chain

```bash
python -m src.cli ingest --input data/sample_log.jsonl --output chain.json
```

### Verify Chain Integrity

```bash
python -m src.cli verify --chain chain.json
```

### Generate Audit Report

```bash
python -m src.cli report --chain chain.json --output report.html
```

## Technical Architecture

```
src/
├── models.py       # Data models and validation
├── hashchain.py    # Hash chain core engine
├── consensus.py    # Pre-consensus signature module
├── verify.py       # Verification engine
├── report.py       # Report generator
├── cli.py          # Command-line tool
└── api.py          # REST API
```

## Minimum Data Contract

**Input**: AI prescription operation log JSONL
```json
{"user_id": "...", "action": "ai_suggest|auto_renew|manual_confirm",
 "timestamp": "...", "prescription_id": "...", "doctor_id": "...",
 "ai_confidence": 0.95, "content_hash": "..."}
```

**Output**:
- Hash chain integrity report (JSON + HTML)
- Suspicious breakpoint list (JSON)
- Pre-consensus signature verification result (JSON)

## Compliance Basis

Satisfies the traceability requirements of the "Internet Diagnosis and Treatment Supervision Regulations," providing an immutable audit evidence chain for AI prescription operations.

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
