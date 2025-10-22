from test.local_api import alice_address, vnft_merchant_address
from test.vtoken.test_token import issue_token, balance
from test.nft.register import registry_nft
from test.nft.vnft import issue_vnft, vnft_owner_all
from test.nft.merchant import sell_to_merchant, buy_from_merchant, registry_merchant


def test_registry():
    print(f"issue token to alice")
    issue_token(alice_address)

    print(f"register vnft pnft nft_bank")
    registry_nft()

    print(f"register vnft_merchant")
    registry_merchant()

def test_merchant():
    print("issue token to vnft_merchant_address")
    issue_token(vnft_merchant_address)

    print(f"issue vnft to alice")
    issue_vnft()

    print("before sell")
    balance(alice_address)
    balance(vnft_merchant_address)

    vnft_owner_all()

    print("sell vnft to merchant")
    sell_to_merchant()

    print("after sell")
    balance(alice_address)
    balance(vnft_merchant_address)
    vnft_owner_all()

    print("buy vnft from merchant")
    buy_from_merchant()

    print("after buy")
    balance(alice_address)
    balance(vnft_merchant_address)
    vnft_owner_all()

