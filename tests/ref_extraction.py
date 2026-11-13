from traceback_cli.openapi import load_spec, extract_operations, resolve_ref, analyse_operations, extract_refs

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
spec_path = PROJECT_ROOT / "test_workspace" / "openapi.json"

spec = load_spec(spec_path)
operations= extract_operations(spec)
analysed = analyse_operations(spec, operations)

for operation_info in analysed:

    request_body = operation_info["request_body"]

    if request_body is None:
        continue

    for media_type, schema in request_body["schemas"].items():

        if schema is None:
            continue

        refs = extract_refs(schema)
        schemas = []

        for ref in refs:
            schemas.append(resolve_ref(spec, ref))

        print(operation_info["path"], media_type)
        print(schemas)
        

