import hashlib
import json
from time import time

class BlockchainVoting:
    def __init__(self):
        self.chain = []        # stores all blocks
        self.current_votes = [] # stores votes temporarily

        # create the genesis block
        self.new_block(previous_hash="1", proof=100)

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'votes': self.current_votes,
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }
        self.current_votes = []
        self.chain.append(block)
        return block

    def new_vote(self, voter_id, candidate):
        vote = {'voter_id': voter_id, 'candidate': candidate}
        self.current_votes.append(vote)
        return self.last_block['index'] + 1

    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, last_proof):
        proof = 0
        while self.valid_proof(last_proof, proof) is False:
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"


# ----------------- DEMO -----------------
if __name__ == '__main__':
    blockchain = BlockchainVoting()

    print("Voting System Started ✅")

    # Add votes
    blockchain.new_vote("Voter1", "Alice")
    blockchain.new_vote("Voter2", "Bob")
    blockchain.new_vote("Voter3", "Alice")

    # Mine a new block
    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)
    previous_hash = blockchain.hash(blockchain.last_block)
    block = blockchain.new_block(proof, previous_hash)

    print("New Block Mined:", block)
    print("Full Blockchain:", blockchain.chain)
