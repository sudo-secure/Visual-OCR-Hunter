import re

patterns = {
    "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "phone": r"\+?\d[\d\s\-()]{8,}\d",
    "ipv4": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "url": r"https?://[^\s]+",
    "jwt_token": r"eyJ[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+",
    "aws_access_key": r"AKIA[0-9A-Z]{16}",
    "aws_secret_key": r"(?i)aws(.{0,20})?['\"][0-9a-zA-Z/+]{40}['\"]",
    "github_token": r"ghp_[A-Za-z0-9]{36}",
    "slack_token": r"xox[baprs]-[0-9a-zA-Z]{10,48}",
    "credit_card": r"\b(?:\d[ -]*?){13,16}\b",
    "iban": r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b",
    "password_field": r"(?i)password\s*[:=]\s*\S+",
    "api_key_generic": r"(?i)(api[_-]?key)\s*[:=]\s*[A-Za-z0-9\-_]{16,}",
    "private_key": r"-----BEGIN PRIVATE KEY-----",
    "bearer_token": r"Bearer\s+[A-Za-z0-9\-._~+/]+=*",
    "base64": r"(?:[A-Za-z0-9+/]{20,}={0,2})",
    "md5_hash": r"\b[a-fA-F0-9]{32}\b",
    "sha1_hash": r"\b[a-fA-F0-9]{40}\b",
    "sha256_hash": r"\b[a-fA-F0-9]{64}\b",
    "windows_path": r"[A-Z]:\\(?:[^\\\n]+\\)*[^\\\n]*"
}