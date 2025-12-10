import replicate
import uuid
from dotenv import load_dotenv
import os

load_dotenv()

def generate_illustration(face_path):
    output = replicate.run(
        "fofr/instant-id:395ad8f1cefc7ea4a8988e85b2e1fa5321f908db2d0c6f8f1a5d95d31f8a63bf",
        input={
            "image": open(face_path, "rb"),
            "prompt": "cute children’s illustration, soft colors, cartoon style",
        }
    )

    out_path = f"static/gen_{uuid.uuid4()}.png"
    replicate_path = output[0]

    import requests
    img_data = requests.get(replicate_path).content
    with open(out_path, "wb") as f:
        f.write(img_data)

    return out_path
