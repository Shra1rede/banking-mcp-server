from unittest.mock import AsyncMock
import pytest
from app.tools import banking_tools

@pytest.mark.asyncio
@pytest.mark.parametrize('name,record_id,path', [
    ('get_customer_details',1001,'/api/v1/customers/1001'),
    ('get_customer_loans',1001,'/api/v1/customers/1001/loans'),
    ('get_loan_details',501,'/api/v1/loans/501'),
    ('get_loan_payments',501,'/api/v1/loans/501/payments'),
])
async def test_tool_routing(monkeypatch,name,record_id,path):
    mock = AsyncMock(return_value={'demo': True})
    monkeypatch.setattr(banking_tools.client,'get',mock)
    assert await getattr(banking_tools,name)(record_id) == {'demo': True}
    mock.assert_awaited_once_with(path)
