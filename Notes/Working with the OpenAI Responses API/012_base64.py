import base64
from pathlib import Path

image_path = Path(__file__).resolve().parent / "153759738-k2.jpg"

image_base64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
image_data_url = f"data:image/jpeg;base64,{image_base64}"

print(image_data_url)
