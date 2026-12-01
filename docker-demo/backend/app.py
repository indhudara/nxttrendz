import os

print("nxttrendz backend starting...")
print("Mode:", os.environ.get("APP_ENV"))

os.makedirs("/app/data", exist_ok=True)

with open("/app/data/starts.txt", "a") as f:
    f.write("started\n")

with open("/app/data/starts.txt") as f:
    print("Times started so far:", len(f.readlines()))
