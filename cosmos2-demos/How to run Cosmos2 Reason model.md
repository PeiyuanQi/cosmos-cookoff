# How to run Cosmos2 Reason model

## Overview

This guide explains how to run the Cosmos2 Reason model on Nebius.

## About Cosmos Reason2 Model

Cosmos Reason2 is a vision-language model (VLM) developed by NVIDIA that combines visual understanding with advanced reasoning capabilities. The model is available in two sizes: 2B and 8B parameters, allowing you to choose the right balance between performance and computational requirements.

### Description

Cosmos Reason2 can process both images and videos, and supports chain-of-thought reasoning to provide detailed explanations for its responses. The model follows the OpenAI API specification, making it easy to integrate into existing workflows. It supports multimodal inputs including images (JPG, JPEG, PNG) and videos, as well as text-only queries.

### Use Cases

- **Image Understanding**: Analyze and describe images with detailed reasoning
- **Video Understanding**: Process video content with frame sampling and temporal reasoning
- **Synthetic Data Generation Critic**: Evaluate generated videos for physics adherence, object permanence, and anomalies
- **2D Trajectory Creation**: Generate coordinate-based trajectories for robotic applications
- **Text-only Queries**: Use as a standard language model for text-based tasks
- **Reasoning Tasks**: Complex visual reasoning with step-by-step explanations

### Documentation

For detailed API documentation, examples, and advanced features, refer to the [NVIDIA NIM Cosmos Reason2 API documentation](https://docs.nvidia.com/nim/vision-language-models/latest/examples/cosmos-reason2/api.html).

## Prerequisites

## Required Accounts and Access

### 1. Hugging Face (HF)

1.1. **HF Account**
   - Create an account at [huggingface.co](https://huggingface.co)

1.2. **Model Access**
   - Request access to [nvidia/Cosmos-Reason2-8B](https://huggingface.co/nvidia/Cosmos-Reason2-8B)
   - Request access to [nvidia/Cosmos-Reason2-2B](https://huggingface.co/nvidia/Cosmos-Reason2-2B)

1.3. **HF Access Token**
   - Create an access token following the [Hugging Face guide](https://huggingface.co/docs/hub/security-tokens). This token will be needed for authentication

### 2. Nebius Cloud

2.1. **Nebius Cloud Account**
   - Create an account at Nebius Cloud

## Python Requirements to run demos

- Python 3.8 or higher
- Required packages are listed in `requirements.txt`

### Installing Dependencies

Install all required Python packages using:

```bash
pip install -r requirements.txt
```

Alternatively, you can install the `openai` package directly:

```bash
pip install openai
```

## Deploying the Model

To deploy the Cosmos2 Reason model, please follow the video tutorial for step-by-step instructions.

## Demos
### Basic Image Demo (`demo_image_basic.py`)

This script demonstrates how to use the Cosmos2 Reason model with an image input.

#### Usage

**Basic usage (with defaults):**
```bash
python demo_image_basic.py
```

**With custom parameters:**
```bash
python demo_image_basic.py --host 127.0.0.1 --port 8000 --api-key your-api-key
```

**Command-line arguments:**
- `--host`: Host IP address (default: `127.0.0.1`)
- `--port`: Port number (default: `8000`)
- `--api-key`: API key (default: `not-used`)

**Example:**
```bash
python demo_image_basic.py --host 192.168.1.100 --port 8080 --api-key my-secret-key
```

### Basic Video Demo (`demo_video_basic.py`)

This script demonstrates how to use the Cosmos2 Reason model with a video input.

#### Usage

**Basic usage (with defaults):**
```bash
python demo_video_basic.py
```

**With custom parameters:**
```bash
python demo_video_basic.py --host 127.0.0.1 --port 8000 --api-key your-api-key
```

**Command-line arguments:**
- `--host`: Host IP address (default: `127.0.0.1`)
- `--port`: Port number (default: `8000`)
- `--api-key`: API key (default: `not-used`)

**Example:**
```bash
python demo_video_basic.py --host 192.168.1.100 --port 8080 --api-key my-secret-key
```

### Synthetic Data Generation Critic Demo (`demo_synthetic_data_critic.py`)

This script demonstrates how to use the Cosmos2 Reason model as a critic for synthetically generated data. It evaluates videos for physics adherence, object permanence, and lack of anomalies.

#### Usage

**Basic usage (with defaults):**
```bash
python demo_synthetic_data_critic.py
```

**With custom parameters:**
```bash
python demo_synthetic_data_critic.py --host 127.0.0.1 --port 8000 --api-key your-api-key
```

**Command-line arguments:**
- `--host`: Host IP address (default: `127.0.0.1`)
- `--port`: Port number (default: `8000`)
- `--api-key`: API key (default: `not-used`)

**Example:**
```bash
python demo_synthetic_data_critic.py --host 192.168.1.100 --port 8080 --api-key my-secret-key
```

### 2D Trajectory Creation Demo (`demo_2d_trajectory.py`)

This script demonstrates how to use the Cosmos2 Reason model to generate 2D trajectory coordinates for robotic applications. The model returns trajectory coordinates in pixel space.

#### Usage

**Basic usage (with defaults):**
```bash
python demo_2d_trajectory.py
```

**With custom parameters:**
```bash
python demo_2d_trajectory.py --host 127.0.0.1 --port 8000 --api-key your-api-key
```

**Command-line arguments:**
- `--host`: Host IP address (default: `127.0.0.1`)
- `--port`: Port number (default: `8000`)
- `--api-key`: API key (default: `not-used`)

**Example:**
```bash
python demo_2d_trajectory.py --host 192.168.1.100 --port 8080 --api-key my-secret-key
```
