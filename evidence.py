import hashlib
from datetime import datetime, timezone


def generate_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()


def collect_evidence(file_bytes, filename):
    return {
        "filename": filename,
        "file_size": len(file_bytes),
        "algorithm": "SHA-256",
        "hash": generate_hash(file_bytes),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def verify_evidence(file_bytes, original_hash):
    return generate_hash(file_bytes) == original_hash