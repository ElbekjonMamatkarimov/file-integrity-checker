from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()

def create_manifest(paths: list[Path]) -> dict:
    return {str(path): digest(path) for path in paths if path.is_file()}

def verify_manifest(manifest: dict) -> list[dict]:
    results = []
    for name, expected in manifest.items():
        path = Path(name)
        actual = digest(path) if path.is_file() else None
        results.append({'path': name, 'status': 'ok' if actual == expected else 'changed_or_missing'})
    return results

def main() -> None:
    parser = argparse.ArgumentParser(description='Create or verify SHA-256 file manifests.')
    sub = parser.add_subparsers(dest='command', required=True)
    make = sub.add_parser('create'); make.add_argument('files', nargs='+', type=Path); make.add_argument('-o', '--output', type=Path, required=True)
    check = sub.add_parser('verify'); check.add_argument('manifest', type=Path)
    args = parser.parse_args()
    if args.command == 'create':
        args.output.write_text(json.dumps(create_manifest(args.files), indent=2))
    else:
        print(json.dumps({'results': verify_manifest(json.loads(args.manifest.read_text()))}, indent=2))

if __name__ == '__main__':
    main()
