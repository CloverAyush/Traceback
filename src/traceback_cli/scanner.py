import subprocess


def scan():

    result= subprocess.run(
    ["git", "status", "--short", "--untracked-files=all"],
    capture_output= True,
    text= True

)

    if(result.returncode!= 0):
     print(result.stderr.strip())
     raise SystemExit(result.returncode)

    changes= result.stdout.splitlines()

    if not changes:
     print("Working tree clean")
     return

    print(f"Found {len(changes)} change entries:")
    for change in changes:
        print(f"  {change}")
