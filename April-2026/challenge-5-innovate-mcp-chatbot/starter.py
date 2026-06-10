"""
Challenge 5 (Innovate): Build Your Own MCP-Powered Agent

YOUR TASK:
  Build an innovative agent from scratch that connects to any MCP server.
  The most creative and useful agent gets a special shoutout! 🏆

RULES:
  - Must use Strands Agents SDK
  - Must use at least one MCP server
  - Must use Amazon Nova Pro (or any Bedrock model)
  - Must have an interactive chat loop
  - Must be YOUR OWN idea — be creative!

EXAMPLE MCP SERVERS:
  pip install awslabs.aws-documentation-mcp-server   # AWS Docs
  uvx awslabs.cdk-mcp-server@latest                  # AWS CDK
  uvx awslabs.cost-analysis-mcp-server@latest        # AWS Pricing

BROWSE MORE: https://github.com/modelcontextprotocol/servers

RESOURCES:
  - Strands MCP docs: https://strandsagents.com/latest/user-guide/concepts/tools/mcp-tools/
  - AWS MCP servers: https://github.com/awslabs/mcp

Build something that makes us go "whoa!" 🚀
"""

# Your code here — build the entire agent from scratch!
import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

MODEL = "us.amazon.nova-pro-v1:0"

# MCP server: AWS Documentation
aws_docs_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="python",
            args=["-m", "awslabs.aws_documentation_mcp_server.server"],
        )
    )
)

print("🚀 AWS Docs MCP Agent Ready!")
print("Ask AWS documentation questions.")
print("Example: What is Amazon S3?")
print("Type 'quit' to exit.\n")

with aws_docs_client:
    tools = aws_docs_client.list_tools_sync()

    agent = Agent(
        model=MODEL,
        tools=tools,
        system_prompt="""
You are an AWS documentation assistant.
Use the AWS documentation MCP tools to answer questions about AWS services.
Keep answers clear, practical, and beginner-friendly.
"""
    )

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print("Bye! 👋")
            break

        response = agent(user_input)
        print(f"\nAgent: {response}\n")

print("\n✅ Challenge 5 complete! 🚀")