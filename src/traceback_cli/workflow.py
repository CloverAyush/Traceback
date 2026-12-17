from traceback_cli.openapi import resolve_ref

def parse_input_value(value, field_type):

    if field_type == "string":
        return value
    elif field_type == "integer":
        return int(value)
    elif field_type == "number":
        return float(value)
    elif field_type == "boolean":
        if value.lower() not in ("true", "false"):
            raise ValueError("Enter true or false.")
        return value.lower() == "true"

    raise ValueError(f"Unsupported field type: {field_type}")

def collect_request_body_inputs(spec, analysed_operation):

    request_body = analysed_operation.get("request_body")

    if request_body is None:
        return None

    schemas = request_body.get("schemas") or {}

    if not schemas:
        raise ValueError("No request schema available.")

    media_type, schema = next(iter(schemas.items()))

    if schema is None:
        raise ValueError("Request schema is missing.")

    if "$ref" in schema:
        schema = resolve_ref(spec, schema["$ref"])

    properties = schema.get("properties", {})
    required_fields = schema.get("required", [])

    import getpass

    body = {}

    for field_name, field_schema in properties.items():

        required = field_name in required_fields
        field_type = field_schema.get("type")

        # Handle schemas using anyOf, such as string | null
        if field_type is None:
            for option in field_schema.get("anyOf", []):
                if option.get("type") != "null":
                    field_type = option.get("type")
                    break

        title = field_schema.get("title", field_name)
        default_exists = "default" in field_schema
        default = field_schema.get("default")

        prompt = f"{title} ({field_type})"

        if default_exists:
            prompt += f" [default: {default}]"
        elif not required:
            prompt += " [optional]"

        prompt += ": "

        while True:
            if field_schema.get("format") == "password":
                value = getpass.getpass(prompt)
            else:
                value = input(prompt)

            if value == "":
                if default_exists:
                    body[field_name] = default
                    break

                if not required:
                    break

                print("This field is required.")
                continue

            try:
                body[field_name] = parse_input_value(value, field_type)
                break
            except ValueError as error:
                print(error)

    return {
        "media_type": media_type,
        "body": body
    }


###def run_workflow(workflow, analysed_operations, base_url):
    ###results = []

    ###for step in workflow["steps"]:
        # 1. Find the matching analysed operation.
        # 2. Construct the request.
        # 3. Execute using execute_request().
        # 4. Capture the result.
