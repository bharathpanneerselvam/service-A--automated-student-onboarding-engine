import requests
from tenacity import retry, stop_after_attempt, wait_fixed

URL = "http://localhost:8080/api/students/batch"
CHUNK_SIZE = 10

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def send_chunk(chunk):
    response = requests.post(URL, json={"students": chunk})
    response.raise_for_status()
    return response

def send_data(data):
    for i in range(0, len(data), CHUNK_SIZE):
        chunk = data[i:i+CHUNK_SIZE]
        try:
            res = send_chunk(chunk)
            print("Chunk sent:", res.status_code)
        except Exception as e:
            print("Failed chunk:", e)