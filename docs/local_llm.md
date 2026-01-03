import os

# Set AWS credentials first
os.environ['AWS_ACCESS_KEY_ID'] = 'admin'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'password'
os.environ['AWS_REGION'] = 'us-east-1'
os.environ['AWS_ENDPOINT_URL'] = 'http://localhost:9000'

from iceframe.agent.llm_local import LocalLLM

config = {
    "uri": "http://localhost:8181/",
    "type": "rest",
    "model": "llama3.2",
    "token": "",
    "warehouse": "s3://warehouse",
    "temperature": 0.4,
    "max_tokens": 2048,
    "catalog": "default",
    "namespace": "default",
}

llm = LocalLLM(config)

# Simple test
messages = [{"role": "user", "content": "Say hello!"}]
response = llm.chat(messages)
print(f"Response: {response}")



from iceframe import IceFrame
from iceframe.agent.core import IceFrameAgent
from iceframe.agent.llm_local import LocalLLM


ice = IceFrame(config)

agent = IceFrameAgent(ice, llm=LocalLLM(config))
# Chat
response = agent.chat("What tables do I have?")



``` python


config = {
    "uri": "http://localhost:8181/",
    "type": "rest",
    "model": "llama3.2",
    "token": "",
    "warehouse": "s3://warehouse",
    "temperature": 0.4,
    "max_tokens": 2048,
    "catalog": "default",
    "namespace": "default",
    # Add S3 credentials for MinIO
    "s3.endpoint": "http://localhost:9000",
    "s3.access-key-id": "admin",
    "s3.secret-access-key": "password",
    "s3.path-style-access": "true",
    "s3.region": "us-east-1",
}


import os

# Set AWS credentials
os.environ['AWS_ACCESS_KEY_ID'] = 'admin'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'password'
os.environ['AWS_REGION'] = 'us-east-1'
os.environ['AWS_ENDPOINT_URL'] = 'http://localhost:9000'

from iceframe import IceFrame
from iceframe.agent.core import IceFrameAgent
from iceframe.agent.llm_local import LocalLLM

config = {
    "uri": "http://localhost:8181/",
    "type": "rest",
    "model": "llama3.2",
    "token": "",
    "warehouse": "s3://warehouse",
    "temperature": 0.4,
    "max_tokens": 2048,
    "catalog": "default",
    "namespace": "default",
    # Add S3 credentials for MinIO
    "s3.endpoint": "http://localhost:9000",
    "s3.access-key-id": "admin",
    "s3.secret-access-key": "password",
    "s3.path-style-access": "true",
    "s3.region": "us-east-1",
}

# Create IceFrame and Agent
ice = IceFrame(config)
llm = LocalLLM(config)
agent = IceFrameAgent(ice, llm)

# Test the agent
response = agent.chat("What tables are available?")
print(response)

```

```
mc alias set local http://localhost:9000 admin password
mc mb local/warehouse
mc anonymous set download local/warehouse
mc anonymous set upload local/warehouse


```