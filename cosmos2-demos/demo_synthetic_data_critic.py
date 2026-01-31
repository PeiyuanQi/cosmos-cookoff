import argparse
from openai import OpenAI

# Parse command-line arguments
parser = argparse.ArgumentParser(description="Synthetic data generation critic demo script for Cosmos2 Reason model")
parser.add_argument("--host", type=str, default="127.0.0.1", help="Host IP address (default: 127.0.0.1)")
parser.add_argument("--port", type=str, default="8000", help="Port number (default: 8000)")
parser.add_argument("--api-key", type=str, default="not-used", help="API key (default: not-used)")
args = parser.parse_args()

# Construct base URL
BASE_URL = f"http://{args.host}:{args.port}/v1"

# Initialize OpenAI client
client = OpenAI(base_url=BASE_URL, api_key=args.api_key)

# User prompt for synthetic data generation critic
_USER_PROMPT = """Approve or reject this generated video for inclusion in a dataset for physical world model AI training. It must perfectly adhere to physics, object permanence, and have no anomalies. Any issue or concern causes rejection.


Provide detailed reasoning for your decision."""

# Prepare messages
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": [
        {"type": "video_url", "video_url": {"url": "https://assets.ngc.nvidia.com/products/api-catalog/cosmos-reason1-7b/car_curb.mp4"}},
        {"type": "text", "text": _USER_PROMPT},
    ]},
]

# Make API call
response = client.chat.completions.create(
    model="nvidia/Cosmos-Reason2-2B",
    messages=messages,
    max_tokens=4096,
    temperature=0.3,
    top_p=0.3,
    extra_body={"media_io_kwargs": {"video": {"fps": 4}}},
)

# Extract and print assistant message
print(response.choices[0].message.content)
