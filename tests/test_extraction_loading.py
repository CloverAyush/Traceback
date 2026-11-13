from traceback_cli.openapi import load_spec, extract_operations, analyse_operations
from pprint import pprint
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
spec_path = PROJECT_ROOT / "test_workspace" / "openapi.json"

print(spec_path)
print(spec_path.exists())

spec = load_spec(spec_path)

print(type(spec))
print(spec is None)

operations= extract_operations(spec)

analysed = analyse_operations(spec, operations)

for operation in analysed:
    print(f"\n{'=' * 50}")
    print(f"{operation['method']} {operation['path']}")
    print(f"Title: {operation['summary']}")

    print("\nREQUEST BODY:")
    pprint(operation["request_body"], sort_dicts=False)

    print("\nRESPONSES:")
    pprint(operation["responses"], sort_dicts=False)


for ops in operations:
    print(ops)