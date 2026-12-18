import time
import statistics

from web_ui.app import app
from catalog.catalog import Tool
from web_ui import app as app_module

# Populate the in-memory repository with 100 tools.
repository = app_module.repo

while len(repository.tools) < 100:
    number = len(repository.tools) + 1000
    tool_id = f"P{number}"

    repository.tools[tool_id] = Tool(
        tool_id,
        f"Performance Test Tool {number}",
        "Hand Tools",
        available=True
    )

response_times = []
successful_requests = 0

with app.test_client() as client:
    with client.session_transaction() as session:
        session["member_id"] = "M001"

    for i in range(50):
        start = time.perf_counter()
        response = client.get("/tools")
        elapsed = time.perf_counter() - start

        response_times.append(elapsed)

        if response.status_code == 200:
            successful_requests += 1

        print(
            f"Request {i + 1:02d}: "
            f"{elapsed:.4f} seconds "
            f"| HTTP {response.status_code}"
        )

print("\n===== NFR-1 PERFORMANCE RESULTS =====")
print(f"Total tools: {len(repository.tools)}")
print(f"Total requests: {len(response_times)}")
print(f"Successful requests: {successful_requests}")
print(f"Minimum time: {min(response_times):.4f} seconds")
print(f"Maximum time: {max(response_times):.4f} seconds")
print(f"Average time: {statistics.mean(response_times):.4f} seconds")
print(f"Requests within 2 seconds: {sum(t <= 2 for t in response_times)}")

passed = successful_requests == 50 and max(response_times) <= 2

print(f"Performance check: {'PASS' if passed else 'FAIL'}")
