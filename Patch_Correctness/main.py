import hashlib
import json
import time
from typing import Dict, List, Optional, Set, Tuple
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from dataclasses import dataclass
from enum import Enum

class MessageType(Enum):
    PROPOSE = "propose"
    VOTE = "vote"
    COMMIT = "commit"
    VIEW_CHANGE = "view_change"

class NodeState(Enum):
    FOLLOWER = "follower"
    CANDIDATE = "candidate"
    LEADER = "leader"

@dataclass
class Message:
    msg_type: MessageType
    sender_id: int
    view: int
    value: Optional[str]
    signature: Optional[bytes]
    timestamp: float

class ByzantineConsensusNode:
    def __init__(self, node_id: int, total_nodes: int):
        self.node_id = node_id
        self.total_nodes = total_nodes
        self.byzantine_threshold = total_nodes // 3  # BUG 1: Should be (total_nodes - 1) // 3
        
        # Cryptographic keys
        self.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.public_key = self.private_key.public_key()
        self.peer_public_keys: Dict[int, rsa.RSAPublicKey] = {}
        
        # Consensus state
        self.current_view = 0
        self.state = NodeState.FOLLOWER
        self.current_leader = self._compute_leader(self.current_view)
        
        # Message storage
        self.proposals: Dict[int, Message] = {}
        self.votes: Dict[int, Dict[int, Message]] = {}  # view -> {node_id -> vote}
        self.commits: Dict[int, Dict[int, Message]] = {}
        
        # Consensus results
        self.committed_values: Dict[int, str] = {}
        self.pending_proposal: Optional[str] = None
        
        # Timing
        self.last_heartbeat = time.time()
        self.view_timeout = 5.0
        
    def add_peer_public_key(self, peer_id: int, public_key: rsa.RSAPublicKey):
        """Add a peer's public key for signature verification."""
        self.peer_public_keys[peer_id] = public_key
    
    def _compute_leader(self, view: int) -> int:
        """Compute leader for given view using deterministic algorithm."""
        return (view + 1) % self.total_nodes  # BUG 2: Should be view % self.total_nodes
    
    def _sign_message(self, message_data: str) -> bytes:
        """Sign message with private key."""
        message_bytes = message_data.encode('utf-8')
        signature = self.private_key.sign(
            message_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return signature
    
    def _verify_signature(self, sender_id: int, message_data: str, signature: bytes) -> bool:
        """Verify message signature using sender's public key."""
        if sender_id not in self.peer_public_keys:
            return False
        
        try:
            message_bytes = message_data.encode('utf-8')
            self.peer_public_keys[sender_id].verify(
                signature,
                message_bytes,  # BUG 3: Arguments swapped - should be (signature, message_bytes, ...)
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except Exception:
            return False
    
    def propose_value(self, value: str) -> Optional[Message]:
        """Leader proposes a value for consensus."""
        if self.state != NodeState.LEADER:
            return None
        
        if self.current_view in self.committed_values:
            return None  # Already committed for this view
        
        self.pending_proposal = value
        message_data = f"{MessageType.PROPOSE.value}:{self.current_view}:{value}"
        signature = self._sign_message(message_data)
        
        proposal = Message(
            msg_type=MessageType.PROPOSE,
            sender_id=self.node_id,
            view=self.current_view,
            value=value,
            signature=signature,
            timestamp=time.time()
        )
        
        self.proposals[self.current_view] = proposal
        return proposal
    
    def handle_proposal(self, proposal: Message) -> Optional[Message]:
        """Handle received proposal from leader."""
        # Verify sender is current leader
        if proposal.sender_id != self.current_leader:
            return None
        
        # Verify view
        if proposal.view < self.current_view:  # BUG 4: Should be != instead of <
            return None
        
        # Verify signature
        message_data = f"{proposal.msg_type.value}:{proposal.view}:{proposal.value}"
        if not self._verify_signature(proposal.sender_id, message_data, proposal.signature):
            return None
        
        # Store proposal
        self.proposals[proposal.view] = proposal
        
        # Vote for proposal
        vote_data = f"{MessageType.VOTE.value}:{proposal.view}:{proposal.value}"
        vote_signature = self._sign_message(vote_data)
        
        vote = Message(
            msg_type=MessageType.VOTE,
            sender_id=self.node_id,
            view=proposal.view,
            value=proposal.value,
            signature=vote_signature,
            timestamp=time.time()
        )
        
        return vote
    
    def handle_vote(self, vote: Message) -> Optional[Message]:
        """Handle received vote and check if we can commit."""
        # Verify signature
        message_data = f"{vote.msg_type.value}:{vote.view}:{vote.value}"
        if not self._verify_signature(vote.sender_id, message_data, vote.signature):
            return None
        
        # Store vote
        if vote.view not in self.votes:
            self.votes[vote.view] = {}
        self.votes[vote.view][vote.sender_id] = vote
        
        # Check if we have enough votes to commit
        if len(self.votes[vote.view]) > self.byzantine_threshold * 2:  # BUG 5: Should be >= instead of >
            # We can commit
            commit_data = f"{MessageType.COMMIT.value}:{vote.view}:{vote.value}"
            commit_signature = self._sign_message(commit_data)
            
            commit = Message(
                msg_type=MessageType.COMMIT,
                sender_id=self.node_id,
                view=vote.view,
                value=vote.value,
                signature=commit_signature,
                timestamp=time.time()
            )
            
            return commit
        
        return None
    
    def handle_commit(self, commit: Message) -> bool:
        """Handle received commit message."""
        # Verify signature
        message_data = f"{commit.msg_type.value}:{commit.view}:{commit.value}"
        if not self._verify_signature(commit.sender_id, message_data, commit.signature):
            return False
        
        # Store commit
        if commit.view not in self.commits:
            self.commits[commit.view] = {}
        self.commits[commit.view][commit.sender_id] = commit
        
        # Check if we have enough commits to finalize
        if len(self.commits[commit.view]) >= self.byzantine_threshold * 2 + 1:
            self.committed_values[commit.view] = commit.value
            return True
        
        return False
    
    def trigger_view_change(self) -> Message:
        """Trigger view change due to timeout or suspicion."""
        self.current_view += 1
        self.current_leader = self._compute_leader(self.current_view)
        self.state = NodeState.CANDIDATE if self.current_leader == self.node_id else NodeState.FOLLOWER
        
        view_change_data = f"{MessageType.VIEW_CHANGE.value}:{self.current_view}"
        signature = self._sign_message(view_change_data)
        
        view_change = Message(
            msg_type=MessageType.VIEW_CHANGE,
            sender_id=self.node_id,
            view=self.current_view,
            value=None,
            signature=signature,
            timestamp=time.time()
        )
        
        return view_change
    
    def handle_view_change(self, view_change: Message) -> bool:
        """Handle view change message from peer."""
        # Verify signature
        message_data = f"{view_change.msg_type.value}:{view_change.view}"
        if not self._verify_signature(view_change.sender_id, message_data, view_change.signature):
            return False
        
        # Update view if newer
        if view_change.view > self.current_view:
            self.current_view = view_change.view
            self.current_leader = self._compute_leader(self.current_view)
            self.state = NodeState.LEADER if self.current_leader == self.node_id else NodeState.FOLLOWER  # BUG 6: Should set to CANDIDATE first
        
        return True
    
    def check_timeout(self) -> bool:
        """Check if view timeout occurred."""
        return time.time() - self.last_heartbeat > self.view_timeout
    
    def get_committed_value(self, view: int) -> Optional[str]:
        """Get committed value for specific view."""
        return self.committed_values.get(view)
    
    def get_current_state(self) -> Dict:
        """Get current node state for debugging."""
        return {
            'node_id': self.node_id,
            'view': self.current_view,
            'state': self.state.value,
            'leader': self.current_leader,
            'committed_values': self.committed_values,
            'byzantine_threshold': self.byzantine_threshold
        }

def main():
    """Example usage of Byzantine consensus protocol."""
    import sys
    
    if len(sys.argv) != 3:
        print("Usage: python main.py  ")
        return
    
    node_id = int(sys.argv[1])
    total_nodes = int(sys.argv[2])
    
    # Create node
    node = ByzantineConsensusNode(node_id, total_nodes)
    
    print(f"Node {node_id} initialized")
    print(f"Total nodes: {total_nodes}")
    print(f"Byzantine threshold: {node.byzantine_threshold}")
    print(f"Current leader: {node.current_leader}")
    print(f"Node state: {node.state.value}")
    
    # Example: propose value if leader
    if node.state == NodeState.LEADER:
        proposal = node.propose_value("test_value_123")
        if proposal:
            print(f"Proposed value: {proposal.value}")
    
    print(f"Current state: {node.get_current_state()}")

if __name__ == "__main__":
    main()
