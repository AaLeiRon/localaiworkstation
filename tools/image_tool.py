
import requests, base64
from config import IMAGE_API

def generate_image(prompt):

    payload = {
        "prompt": prompt,
        "steps": 20,
        "width": 768,
        "height": 768
    }

    r = requests.post(IMAGE_API, json=payload)

    if r.status_code != 200:
        return None

    data = r.json()

    img = base64.b64decode(data["images"][0])

    path = "generated.png"

    with open(path,"wb") as f:
        f.write(img)

    return path
