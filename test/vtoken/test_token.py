from openapi_client.models.balance_request import BalanceRequest
from openapi_client.models.swaggerapi_swagger_page_issue_request1 import SwaggerapiSwaggerPageIssueRequest1


from test.local_api import token_address, token_api, system_private_key, wait_transaction


def issue_token(address):

    res = token_api.post_issue_token_issue_post(
        SwaggerapiSwaggerPageIssueRequest1(
            contract_address=token_address,
            address=address,
            fuel=1000000,
            amount=100000000000,
            privatekey=system_private_key
        )
    )
    wait_transaction(res["transaction_hash"])


def balance(address):

    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address=token_address,
            address=address
        )
    )
    print(res)