from typing import Annotated
from pydantic import Field
from app.clients.banking_client import BankingClient

PositiveId = Annotated[int, Field(gt=0)]
client = BankingClient()

async def get_customer_details(customer_id: PositiveId) -> dict:
    """Retrieve the profile of a customer by customer ID."""
    return await client.get(f'/api/v1/customers/{customer_id}')

async def get_customer_loans(customer_id: PositiveId) -> list[dict]:
    """Retrieve all loans belonging to a customer ID."""
    return await client.get(f'/api/v1/customers/{customer_id}/loans')

async def get_loan_details(loan_id: PositiveId) -> dict:
    """Retrieve a loan's amount, type and outstanding balance by loan ID."""
    return await client.get(f'/api/v1/loans/{loan_id}')

async def get_loan_payments(loan_id: PositiveId) -> list[dict]:
    """Retrieve payment records, due dates, amounts and statuses by loan ID."""
    return await client.get(f'/api/v1/loans/{loan_id}/payments')
