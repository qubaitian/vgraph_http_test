from test.local_api import (
    pnft_address,
    pnft_api,
    vnft_api,
    alice_private_key,
    vnft_address,
    vnft_bank_api,
    wait_transaction,
    system_private_key,
    vnft_bank_address,
)
from openapi_client.models.issuer_request import IssuerRequest
from openapi_client.models.swaggerapi_swagger_page_issue_request2 import (
    SwaggerapiSwaggerPageIssueRequest2,
)

from openapi_client.models.owner_all_request import OwnerAllRequest

from openapi_client.models.swaggerapi_swagger_page_owner_request2 import (
    SwaggerapiSwaggerPageOwnerRequest2,
)
from openapi_client.models.withdraw_request import WithdrawRequest
from openapi_client.models.deposit_request import DepositRequest

def vnft_owner_all():
    res = vnft_api.post_owner_all_vnft_owner_all_post(
        OwnerAllRequest(
            contract_address=vnft_address,
        )
    )
    print(res)


def issue_vnft():
    res = vnft_api.post_issue_vnft_issue_post(
        SwaggerapiSwaggerPageIssueRequest2(
            contract_address=vnft_address,
            token_description="alice's vnft #1",
            fuel=1000000000,
            privatekey=alice_private_key,
        )
    )

    print(res)

    receipt = wait_transaction(res["transaction_hash"])

    print(receipt)


def deposit_vnft():
    res = vnft_api.post_deposit_vnft_deposit_post(
        DepositRequest(
            contract_address=vnft_address,
            smart=vnft_bank_address,
            token_index="0",
            fuel=10000000,
            privatekey=alice_private_key,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

    res = vnft_bank_api.post_owner_vnft_bank_owner_post(
        SwaggerapiSwaggerPageOwnerRequest2(
            contract_address=vnft_bank_address,
            smart_contract_address=vnft_address,
            token_id="0",
        )
    )
    print(res)


def issuer():
    res = vnft_api.post_issuer_vnft_issuer_post(
        IssuerRequest(
            contract_address=vnft_address,
        )
    )
    print(res)

def withdraw_vnft():
    res = vnft_api.post_withdraw_vnft_withdraw_post(
        WithdrawRequest(
            contract_address=vnft_address,
            smart=vnft_bank_address,
            token_index="0",
            fuel=10000000,
            privatekey=system_private_key,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)
