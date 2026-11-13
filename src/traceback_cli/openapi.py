import json

def load_spec(file_path):

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data= json.load(file)

            if isinstance(data, dict):
                return data
            else:
                print(f"Validation Error: Expected a dictionary at root, but got {type(data).__name__}.")
                return None

    except FileNotFoundError:
        print(f"Error: The file at '{file_path}' was not found.")
        return None
    
    except json.JSONDecodeError:
        print(f"Error: The file at '{file_path}' is not valid JSON.")
        return None

def extract_operations(spec):
    operations = []
    allowed_methods = {"get", "post", "put", "patch", "delete"}

    paths = spec.get("paths", {})

    for path, path_item in paths.items():
        for method, operation in path_item.items():

            if method.lower() not in allowed_methods:
                continue

        
            operations.append({
                "path": path,
                "method": method.upper(),
                "summary": operation.get("summary"),
                "description": operation.get("description")
            })



    return operations


def extract_request_body(operation):

    request_body = operation.get("requestBody")

    if not request_body:
        return None

    required = request_body.get("required", False)
    content = request_body.get("content", {})

    schemas = {}

    for media_type, media_info in content.items():
        schemas[media_type] = media_info.get("schema")

    return {
        "required": required,
        "schemas": schemas
    }

def extract_responses(operation):

    responses = operation.get("responses") or {}
    extracted = {}

    for status_code, response in responses.items():

        content = response.get("content") or {}
        schemas = {}

        for media_type, media_info in content.items():
            schema = media_info.get("schema")

            if schema is not None:
                schemas[media_type] = schema

        extracted[status_code] = {
            "description": response.get("description"),
            "schemas": schemas
        }

    return extracted

def extract_secuirity(operation):

    ...

def extract_refs(data):
    refs = []

    if isinstance(data, dict):
        if "$ref" in data:
            refs.append(data["$ref"])

        for value in data.values():
            refs.extend(extract_refs(value))

    elif isinstance(data, list):
        for item in data:
            refs.extend(extract_refs(item))

    return list(dict.fromkeys(refs))
    

def analyse_operations(spec, selected_operations):
    analysed = []

    for selected in selected_operations:
        path = selected["path"]
        method = selected["method"].lower()

        path_item = spec["paths"][path]
        operation = path_item[method]

        request_body = extract_request_body(operation)
        responses = extract_responses(operation)

        analysed.append({
            "path": path,
            "method": method.upper(),
            "summary": selected["summary"],
            "description": selected["description"],
            "request_body": request_body,
            "responses": responses
        })

    return analysed





def resolve_ref(spec, ref):
    if not ref.startswith("#/"):
        raise ValueError("Only local references are supported.")

    parts = ref.removeprefix("#/").split("/")
    resolved = spec

    for part in parts:
        part = part.replace("~1", "/").replace("~0", "~")

        if not isinstance(resolved, dict) or part not in resolved:
            raise ValueError(f"Invalid reference: {ref}")

        resolved = resolved[part]

    return resolved