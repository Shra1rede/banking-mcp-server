# Banking MCP Server
Local fictional banking demo. Python 3.12 recommended. No authentication or customer authorization: do not expose publicly or use real customer data.

Start banking-api on port 8002 first. Create a separate virtual environment, install requirements, copy .env.example to .env, then run `python -m app.main`. MCP endpoint: http://127.0.0.1:8001/mcp (not Swagger). In another activated terminal run `python test_mcp_client.py` to discover tools and call the customer tool. Run `python -m pytest -q tests` for mocked routing tests.

Policy search uses an in-memory Chroma collection and its default embedding model, which may download on first use. No OpenAI key is needed. The policies are fictional and not financial advice. Blocking retrieval is offloaded to a thread. The four banking tools use async HTTPX with a timeout and a per-call client for demo simplicity; production should reuse a lifecycle-managed client, enforce authentication/authorization and add observability. No LLM runs in this server. Dependency ranges are not a tested lockfile.
