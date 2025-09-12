from test.local_api import alice_address, vnft_address, pnft_address, vnft_bank_address
from test.token.test_token import issue_token, balance
from test.nft.register import registry_nft
from test.nft.vnft import issue_vnft, deposit_vnft
from test.nft.bank import sell_vnft_to_bank, buy_vnft_from_bank


def test_registry_nft():
    print(f'issue token to alice')
    issue_token(alice_address)

    print(f'register vnft pnft nft_bank')
    registry_nft()

def test_sell_and_buy():
    print(f'issue token to vnft_bank_address')
    issue_token(vnft_bank_address)

    print(f'issue vnft to alice')
    issue_vnft()

    print(f'deposit vnft to bank')
    deposit_vnft()

    print('before sell')
    balance(alice_address)
    balance(vnft_bank_address)

    print('sell vnft to bank')
    sell_vnft_to_bank()

    print('after sell')
    balance(alice_address)
    balance(vnft_bank_address)

    print('buy vnft from bank')
    buy_vnft_from_bank()

    print('after buy')
    balance(alice_address)
    balance(vnft_bank_address)