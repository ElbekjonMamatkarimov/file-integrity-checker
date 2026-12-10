# File Integrity Checker

A local SHA-256 manifest creator and verifier for learning about file-integrity monitoring.

```bash
python3 file_integrity_checker.py create integrity_sample.txt -o manifest.json
python3 file_integrity_checker.py verify manifest.json
```

It reads local files only and does not modify them.
