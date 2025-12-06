import time, random
log, results = [], []
def mock_api_call(id):
    if random.random() < 0.3:
        return {"success": False, "id": id}
    return {"success": True, "data": f"user{id}"}
def fetch(id, retries=3):
    attempt = 0
    while attempt<retries:
        resp = mock_api_call(id)
        log.append(resp)
        if resp["success"]:
            results.append(resp["data"])
            return
        attempt += 1
        time.sleep(0.5 * attempt)

fetch(101)
print("Results:", results)
print("Log:", log)