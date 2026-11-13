import httpx
import time

def execute_request(
    method,
    url,
    headers=None,
    json_body=None,
    form_data=None,
    timeout=10.0
):
        if json_body is not None and form_data is not None:
            raise ValueError("Cannot send JSON and form data simultaneously.")

        start_time = time.perf_counter()

        response = httpx.request(
            method=method.upper(),
            url=url,
            headers=headers,
            json=json_body,
            data=form_data,
            timeout=timeout
        )

        duration = time.perf_counter() - start_time

        content_type = response.headers.get("content-type", "").lower()

        if "application/json" in content_type or "+json" in content_type:
            body = response.json()
        else:
            body = response.text

        return {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": body,
            "duration_ms": round(duration * 1000, 2)
        }

def extract_value(response_body, pointer):

        if pointer == "":
            return response_body

        
        if not pointer.startswith("/"):
            raise ValueError("Invalid JSON Pointer")

        
        parts = pointer[1:].split("/")
        current = response_body

        for part in parts:
            part = part.replace("~1", "/").replace("~0", "~")

            if isinstance(current, dict):
                if part not in current:
                    raise KeyError(f"Key not found: {part}")

                current = current[part]

            elif isinstance(current, list):
                index = int(part)

                if index < 0 or index >= len(current):
                    raise IndexError(f"Array index out of range: {index}")

                current = current[index]

            else:
                raise TypeError(f"Cannot navigate into {type(current).__name__}")

        return current

        
        