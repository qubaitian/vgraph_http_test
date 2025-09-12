from test.local_api import alice_address, vnft_address, pnft_address
from test.token.test_token import issue_token
from test.nft.register import registry_nft
from test.nft.vnft import issue_vnft, vnft_owner_all, deposit_vnft, withdraw_vnft
from test.nft.pnft import issue_pnft, pnft_owner_all, deposit_pnft, withdraw_pnft
from test.nft.bank import exchange, vnft_bank_owner

def test_registry_nft():
    print(f'issue token to alice')
    issue_token(alice_address)

    print(f'register vnft pnft nft_bank')
    registry_nft()

def test_all():
    print(f'issue vnft to alice')
    issue_vnft()
    print(f'issue pnft to sys')
    issue_pnft()
    print('after issue')
    vnft_owner_all()
    pnft_owner_all()
    print(f'deposit vnft to bank')
    deposit_vnft()
    print(f'deposit pnft to bank')
    deposit_pnft()
    print('after deposit')
    vnft_owner_all()
    pnft_owner_all()
    print('before exchange')
    vnft_bank_owner(vnft_address, "0")
    vnft_bank_owner(pnft_address, "0")
    print(f'exchange vnft and pnft')
    exchange()
    print('after exchange')
    vnft_bank_owner(vnft_address, "0")
    vnft_bank_owner(pnft_address, "0")

def test_withdraw():
    print(f'withdraw vnft to sys')
    withdraw_vnft()
    print(f'withdraw pnft to alice')
    withdraw_pnft()
    print('after withdraw')
    vnft_owner_all()
    pnft_owner_all()
    vnft_bank_owner(vnft_address, "0")
    vnft_bank_owner(pnft_address, "0")
