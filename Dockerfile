FROM python:3.12-slim
WORKDIR /app
COPY kavach650 ./kavach650
COPY ledger.jsonl revenue.json manifest.json ./
ENTRYPOINT ["python3", "-m", "kavach650"]
CMD ["demo", "--cases", "100"]
