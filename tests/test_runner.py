from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]



from traceback_cli.runner import execute_request, extract_value

response = execute_request(
    method="POST",
    url="http://localhost:8000/login",
    form_data={
        "username": "Ronaldo",
        "password": "777"
    }
)



login_data = response["body"]

access_token = login_data["access_token"]
token_type = login_data["token_type"].capitalize()

headers = {
    "Authorization": f"{token_type} {access_token}"
}

created = execute_request(
    method="POST",
    url="http://localhost:8000/create-task",
    headers=headers,
    json_body={"title": "Traceback test"}
)

print(created, "\n")

tasks = execute_request(
    method="GET",
    url="http://localhost:8000/tasks",
    headers=headers
)

print(tasks)

extracted_response= extract_value(login_data, "/access_token")

print(extracted_response)