import json
from datetime import datetime

LOG_FILE = "query_logs.jsonl"

def log_query(question, answer, latency_ms):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "question": question,
        "answer_length": len(answer),
        "latency_ms": round(latency_ms, 2),
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")