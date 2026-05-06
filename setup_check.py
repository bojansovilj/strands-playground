import os
from dotenv import load_dotenv
load_dotenv()

# 2. Check boto3 sees AWS creds
import boto3


sts = boto3.client("sts")
sts.get_caller_identity()
print("✓ AWS credentials work")

# 1. Check Anthropic key is set
assert os.getenv("ANTHROPIC_API_KEY"), "ANTHROPIC_API_KEY not set"
print("✓ Anthropic key loaded")


# 3. Check Bedrock access
bedrock = boto3.client("bedrock", region_name="us-west-2")
models = bedrock.list_foundation_models()
claude_models = [m for m in models["modelSummaries"] if "claude" in m["modelId"].lower()]
assert claude_models, "No Claude models accessible — request access in Bedrock console"
print(f"✓ Bedrock has {len(claude_models)} Claude models accessible")

# 4. Check Ollama is reachable
import urllib.request
try:
    urllib.request.urlopen("http://localhost:11434/api/tags", timeout=2)
    print("✓ Ollama is running")
except Exception as e:
    print(f"✗ Ollama not reachable: {e}")