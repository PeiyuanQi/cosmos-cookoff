import argparse
from openai import OpenAI

# Parse command-line arguments
parser = argparse.ArgumentParser(description="Basic image demo script for Cosmos2 Reason model")
parser.add_argument("--host", type=str, default="127.0.0.1", help="Host IP address (default: 127.0.0.1)")
parser.add_argument("--port", type=str, default="8000", help="Port number (default: 8000)")
parser.add_argument("--api-key", type=str, default="not-used", help="API key (default: not-used)")
args = parser.parse_args()

# Construct base URL
BASE_URL = f"http://{args.host}:{args.port}/v1"

# Initialize OpenAI client
client = OpenAI(base_url=BASE_URL, api_key=args.api_key)

# Prepare messages
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": [
            {
                "type": "image_url",
                "image_url": {
                    "url": "https://assets.ngc.nvidia.com/products/api-catalog/cosmos-reason1-7b/critic_rejection_sampling.jpg"
                }
            },
            {
                "type": "text",
                "text": "What is in this image?"
            }
        ]
    }
]

# Make API call
chat_response = client.chat.completions.create(
    model="nvidia/Cosmos-Reason2-2B",
    messages=messages,
    max_tokens=256,
    stream=False,
)

# Extract and print assistant message
assistant_message = chat_response.choices[0].message
print(assistant_message)
