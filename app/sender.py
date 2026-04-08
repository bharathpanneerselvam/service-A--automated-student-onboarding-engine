import requests
from tenacity import retry, stop_after_attempt, wait_fixed
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging

URL = "http://localhost:8080/api/students/batch"
CHUNK_SIZE = 10

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def send_chunk(chunk):
    response = requests.post(URL, json={"students": chunk})
    response.raise_for_status()
    return response

def send_data(data):
    chunks = [data[i:i+CHUNK_SIZE] for i in range(0, len(data), CHUNK_SIZE)]

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(send_chunk, chunk): chunk for chunk in chunks}
        for future in as_completed(futures):
            chunk = futures[future]
            try:
                res = future.result()
                logging.basicConfig(level=logging.INFO)
                logger = logging.getLogger(__name__)
                logger.info("Chunk sent | size=%s | status=%s", len(chunk), res.status_code)
            except Exception as e:
                print("Failed chunk:", e)