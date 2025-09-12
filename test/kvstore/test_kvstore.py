from openapi_client.models.get_value_request import GetValueRequest
from openapi_client.models.set_value_request import SetValueRequest
from local_api import (
    wait_transaction,
    kvstore_api,
    alice_private_key,
    system_private_key,
    alice_address,
    system_address,
)

def test_kvstore():
    set_res = kvstore_api.post_set_value_kvstore_set_value_post(
        SetValueRequest(
            contract_address="0x6548ce9a84ff9f46ceac227ef490f18d3d908d8f5ece98898a7043276c6d8407",
            fuel=10000000,
            key="key2",
            item="item109",
            signatures=[],
            publickeys=[],
            privatekey = system_private_key,
        )
    )

    print(set_res)

    wait_transaction(set_res["transaction_hash"])

    response = kvstore_api.post_get_value_kvstore_get_value_post(
        GetValueRequest(
            contract_address="0x6548ce9a84ff9f46ceac227ef490f18d3d908d8f5ece98898a7043276c6d8407",
            key="key2",
            address=system_address,
            signatures=[],
            publickeys=[],
            privatekey="",
        )
    )

    print(response)
