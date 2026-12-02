from functools import lru_cache
import chromadb

POLICIES = {
    'early-repayment': 'Early repayment: customers may request a payoff quote. Fees and eligibility depend on the signed loan agreement. Contact servicing before making a final payment.',
    'overdue-payment': 'Overdue payments: customers should contact servicing to discuss repayment options. Late fees depend on the loan agreement.',
    'payment-history': 'Payment history: customers may request a record of paid, pending and overdue installments for their own loans.',
    'hardship': 'Financial hardship: customers may request a review for payment assistance. Approval is not guaranteed.',
    'loan-balance': 'Outstanding balance: the displayed principal balance may differ from a final payoff quote because of interest or fees.'
}

@lru_cache(maxsize=1)
def collection():
    client = chromadb.EphemeralClient()
    col = client.get_or_create_collection('demo_banking_policies')
    col.upsert(ids=list(POLICIES), documents=list(POLICIES.values()))
    return col

def search(query: str, top_k: int):
    result = collection().query(query_texts=[query], n_results=top_k)
    return [{'policy_id': i, 'text': d, 'source': 'Fictional demo policy'} for i, d in zip(result['ids'][0], result['documents'][0])]
