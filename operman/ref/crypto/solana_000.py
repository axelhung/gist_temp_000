# https://medium.com/playing-web3-with-python-scripts/solana-basic-python-interaction-generate-private-key-and-transfer-sol-f77afadb5f8e
# https://github.com/michaelhly/solana-py/issues/486
# https://github.com/michaelhly/solana-py/issues/499

from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import TransferParams, transfer

from solana.rpc.api import Client
from solana.transaction import Transaction

for i in range(100):
    keypair = Keypair()
    print(keypair,keypair.pubkey())

client = Client("https://api.mainnet-beta.solana.com")
sender_keypair = Keypair.from_base58_string('') #sender prov key
to_pubkey='' #recipient addr
receiver = Pubkey.from_string(to_pubkey)

transfer_ix = transfer(TransferParams(from_pubkey=sender_keypair.pubkey(), to_pubkey=receiver, lamports=1_000_000)) #SOL:lamport precision 9 dec places
txn = Transaction().add(transfer_ix)
hash=client.send_transaction(txn, sender_keypair)
print('Tx hash:',hash.value)
