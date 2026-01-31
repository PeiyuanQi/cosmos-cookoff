import argparse
from openai import OpenAI

# Parse command-line arguments
parser = argparse.ArgumentParser(description="2D trajectory creation demo script for Cosmos2 Reason model")
parser.add_argument("--host", type=str, default="127.0.0.1", help="Host IP address (default: 127.0.0.1)")
parser.add_argument("--port", type=str, default="8000", help="Port number (default: 8000)")
parser.add_argument("--api-key", type=str, default="not-used", help="API key (default: not-used)")
args = parser.parse_args()

# Construct base URL
BASE_URL = f"http://{args.host}:{args.port}/v1"

# Initialize OpenAI client
client = OpenAI(base_url=BASE_URL, api_key=args.api_key)

# User prompt for 2D trajectory creation
_USER_PROMPT = """You are given the task "Move the left bottle to far right". Specify the 2D trajectory your end effector should follow in pixel space. Return the trajectory coordinates in JSON format like this: {"point_2d": [x, y], "label": "gripper trajectory"}.
Answer the question using the following format:

<think>
Your reasoning.
</think>

Write your final answer immediately after the </think> tag."""

# Prepare messages
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": [
        {"type": "image_url", "image_url": {"url": "https://assets.ngc.nvidia.com/products/api-catalog/cosmos-reason1-7b/critic_rejection_sampling.jpg"}},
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
    extra_body={"media_io_kwargs": {"video": {"fps": 2}}},
)

# Extract and print assistant message
print(response.choices[0].message.content)
