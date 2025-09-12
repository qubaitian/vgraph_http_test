from openapi_client.models.deposit_request import DepositRequest
from openapi_client.models.swaggerapi_swagger_page_issue_request3 import (
    SwaggerapiSwaggerPageIssueRequest3,
)
from test.local_api import (
    pnft_api,
    pnft_address,
    system_private_key,
    wait_transaction,
    vnft_bank_address,
    alice_private_key
)
from openapi_client.models.owner_all_request import OwnerAllRequest
from openapi_client.models.withdraw_request import WithdrawRequest

def issue_pnft():
    res = pnft_api.post_issue_pnft_issue_post(
        SwaggerapiSwaggerPageIssueRequest3(
            contract_address=pnft_address,
            token_description="sys's pnft #1",
            origin="114394942661659580741477847975949975186868766681978817397607439189467511703068645905895253640806400",
            privatekey=system_private_key,
            fuel=1000000000,
        )
    )
    print(res)

    receipt = wait_transaction(res["transaction_hash"])

    print(receipt)

def pnft_owner_all():
    res = pnft_api.post_owner_all_pnft_owner_all_post(
        OwnerAllRequest(
            contract_address=pnft_address,
        )
    )
    print(res)

def deposit_pnft():
    res = pnft_api.post_deposit_pnft_deposit_post(
        DepositRequest(
            contract_address=pnft_address,
            smart=vnft_bank_address,
            token_index="0",
            fuel=10000000,
            privatekey=system_private_key,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

def withdraw_pnft():
    res = pnft_api.post_withdraw_pnft_withdraw_post(
        WithdrawRequest(
            contract_address=pnft_address,
            smart=vnft_bank_address,
            token_index="0",
            fuel=10000000,
            privatekey=alice_private_key,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)
