from fastmcp import FastMCP
from app.config.settings import settings
from app.tools import banking_tools, policy_tools

mcp = FastMCP('Banking MCP Server')
for tool in (banking_tools.get_customer_details, banking_tools.get_customer_loans,
             banking_tools.get_loan_details, banking_tools.get_loan_payments,
             policy_tools.search_banking_policy):
    mcp.tool(tool)

if __name__ == '__main__':
    mcp.run(transport='http', host=settings.mcp_host, port=settings.mcp_port, path='/mcp')
