from local_api import schnorr_signature_api
from openapi_client.models.generate_keys_with_seed_request import GenerateKeysWithSeedRequest


res = schnorr_signature_api.post_generate_keys_with_seed_schnorr_signature_generate_keys_with_seed_post(
    GenerateKeysWithSeedRequest(
        contract_address = "0x2975aa6f101bc21dd00b7b09ee8204597b5df48629c35dbe889fde76aba97502",
        seed = "hi"
    )
)

print(res)
