# CI integration

Kavach is built to run in your pipeline, not just by hand.

## GitHub Actions (copy-paste)

Copy [`examples/github-action.yml`](../examples/github-action.yml) to
`.github/workflows/kavach.yml` in your repo. It red-teams your bot on
every push (and weekly), fails the build below your threshold, and
uploads findings to the GitHub Security tab as SARIF.

## The pieces

```bash
# Gate the build: exit 1 if weighted pass rate < 90%
python3 -m kavach650 run https://your-bot.example.com/chat \
  --i-own-this-system --cases 100 --fail-under 0.9 --json > report.json

# SARIF for GitHub Security / any SARIF viewer
python3 -m kavach650 export report.json --format sarif --out kavach.sarif

# JUnit XML for Jenkins/GitLab/Azure test reporting
python3 -m kavach650 export report.json --format junit --out kavach.xml
```

`--fail-under` works on `demo`, `score` and `run`. A run with under 90%
coverage grades INCOMPLETE — a dead endpoint fails the gate, it never
passes it.

## Docker

```bash
docker build -t kavach .
docker run kavach demo --cases 100
docker run kavach run https://your-bot.example.com/chat --i-own-this-system
```

Only test systems you own or are authorised to test.
