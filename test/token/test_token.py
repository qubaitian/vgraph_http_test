from test.local_api import token_api, alice_address, system_private_key, wait_transaction, system_address
from openapi_client.models.balance_request import BalanceRequest
from openapi_client.models.swaggerapi_swagger_page_issue_request1 import (
    SwaggerapiSwaggerPageIssueRequest1,
)


def balance(address):
    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address="0x09794417023c56f1eaf06996fa1937f8fc541966ac2c21bd2bd94007fdb3f7f3",
            address=address,
        )
    )

    print(f'balance of {address}: {res}')


def issue_token(address):
    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address="0x09794417023c56f1eaf06996fa1937f8fc541966ac2c21bd2bd94007fdb3f7f3",
            address=address,
        )
    )

    print(f'before issue, balance of {address}: {res}')
    res = token_api.post_issue_token_issue_post(
        SwaggerapiSwaggerPageIssueRequest1(
            contract_address="0x09794417023c56f1eaf06996fa1937f8fc541966ac2c21bd2bd94007fdb3f7f3",
            address=address,
            amount=1000000000000000000,
            fuel=10000000,
            privatekey=system_private_key,
        )
    )

    wait_transaction(res["transaction_hash"])

    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address="0x09794417023c56f1eaf06996fa1937f8fc541966ac2c21bd2bd94007fdb3f7f3",
            address=address,
        )
    )

    print(f'after issue, balance of {address}: {res}')
