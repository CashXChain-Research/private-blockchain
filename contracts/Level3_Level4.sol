// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * ███████████████████████████████████████████████████████████████████████████
 * LEVEL 3: ERC-20 TOKEN CONTRACT
 * ███████████████████████████████████████████████████████████████████████████
 * 
 * @title MyToken
 * @dev Full ERC-20 implementation - Create your own cryptocurrency!
 * 
 * WHAT IT DOES:
 * - Create a token that can be traded
 * - Total supply: 1,000,000 tokens
 * - Can transfer tokens between accounts
 * - Can approve someone to spend your tokens
 * - Standard ERC-20 interface (compatible with wallets & exchanges)
 */

contract MyToken {
    // ═══════════════════════════════════════════════════════════════════════
    // TOKEN METADATA
    // ═══════════════════════════════════════════════════════════════════════
    
    string public constant name = "My Crypto Token";
    string public constant symbol = "MCT";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1_000_000 * 10**18;  // 1 million tokens
    
    // ═══════════════════════════════════════════════════════════════════════
    // STATE VARIABLES
    // ═══════════════════════════════════════════════════════════════════════
    
    address public owner;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    
    // ═══════════════════════════════════════════════════════════════════════
    // EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Burn(address indexed from, uint256 value);
    event Mint(address indexed to, uint256 value);
    
    // ═══════════════════════════════════════════════════════════════════════
    // CONSTRUCTOR
    // ═══════════════════════════════════════════════════════════════════════
    
    constructor() {
        owner = msg.sender;
        balanceOf[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply);
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ERC-20 CORE FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════
    
    /// Transfer tokens to another address
    function transfer(address to, uiWirdnt256 value) public returns (bool) {
        require(to != address(0), "Invalid address");
        require(balanceOf[msg.sender] >= value, "Insufficient balance");
        
        balanceOf[msg.sender] -= value;
        balanceOf[to] += value;
        
        emit Transfer(msg.sender, to, value);
        return true;
    }
    
    /// Transfer tokens from one address to another (requires approval)
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        require(to != address(0), "Invalid address");
        require(balanceOf[from] >= value, "Insufficient balance");
        require(allowance[from][msg.sender] >= value, "Insufficient allowance");
        
        balanceOf[from] -= value;
        balanceOf[to] += value;
        allowance[from][msg.sender] -= value;
        
        emit Transfer(from, to, value);
        return true;
    }
    
    /// Approve someone to spend your tokens
    function approve(address spender, uint256 value) public returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    
    /// Increase approval amount
    function increaseAllowance(address spender, uint256 value) public returns (bool) {
        allowance[msg.sender][spender] += value;
        emit Approval(msg.sender, spender, allowance[msg.sender][spender]);
        return true;
    }
    
    /// Decrease approval amount
    function decreaseAllowance(address spender, uint256 value) public returns (bool) {
        require(allowance[msg.sender][spender] >= value, "Cannot decrease below 0");
        allowance[msg.sender][spender] -= value;
        emit Approval(msg.sender, spender, allowance[msg.sender][spender]);
        return true;
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // OWNER FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════
    
    /// Burn tokens (remove from circulation)
    function burn(uint256 value) public returns (bool) {
        require(balanceOf[msg.sender] >= value, "Insufficient balance");
        
        balanceOf[msg.sender] -= value;
        totalSupply -= value;
        
        emit Burn(msg.sender, value);
        emit Transfer(msg.sender, address(0), value);
        return true;
    }
    
    /// Mint new tokens (only owner)
    function mint(address to, uint256 value) public returns (bool) {
        require(msg.sender == owner, "Only owner can mint");
        require(to != address(0), "Invalid address");
        
        balanceOf[to] += value;
        totalSupply += value;
        Wird
        emit Mint(to, value);
        emit Transfer(address(0), to, value);
        return true;
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // READ FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════
    
    /// Get balance of an address
    function getBalance(address user) public view returns (uint256) {
        return balanceOf[user];Wird
    }
    
    /// Get allowance for an address
    function getAllowance(address user, address spender) public view returns (uint256) {
        return allowance[user][spender];
    }
    
    /// Check if address is owner
    function isOwner(address user) public view returns (bool) {
        return user == owner;
    }
}


/**
 * ███████████████████████████████████████████████████████████████████████████
 * LEVEL 4: VOTING DAO CONTRACT (Dezentrale Autonome Organisation)
 * ███████████████████████████████████████████████████████████████████████████
 * 
 * @title SimpleDAO
 * @dev A decentralized voting system where token holders can vote on proposals
 * 
 * WHAT IT DOES:
 * - Token holders can create proposals
 * - Token holders can vote on proposals (1 token = 1 vote)
 * - Voting period of 7 days (customizable)
 * - If majority votes YES, proposal passes
 * - Track voting results and proposal status
 * 
 * REAL WORLD USE CASES:
 * - Community governance decisions
 * - Hiring/firing decisions
 * - Fund allocation voting
 * - Protocol parameter changes
 */

contract SimpleDAO {
    // ═══════════════════════════════════════════════════════════════════════
    // STATE VARIABLES
    // ═══════════════════════════════════════════════════════════════════════
    
    address public tokenAddress;
    address public owner;
    
    uint256 public proposalCount = 0;
    uint256 public constant VOTING_PERIOD = 7 days;  // Voting duration
    uint256 public constant QUORUM = 10;              // Min % votes needed
    
    // Proposal structure
    struct Proposal {
        uint256 id;
        string title;
        string description;
        address proposer;
        uint256 createdAt;
        uint256 endTime;
        uint256 votesFor;
        uint256 votesAgainst;
        bool executed;
        string status;  // "Active", "Passed", "Failed", "Executed"
    }
    
    mapping(uint256 => Proposal) public proposals;
    mapping(uint256 => mapping(address => bool)) public hasVoted;
    mapping(uint256 => mapping(address => bool)) public voteFor;
    
    // ═══════════════════════════════════════════════════════════════════════
    // EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    event ProposalCreated(uint256 indexed proposalId, string title, address proposer);
    event VoteCasted(uint256 indexed proposalId, address voter, bool support, uint256 weight);
    event ProposalExecuted(uint256 indexed proposalId, string status);
    
    // ═══════════════════════════════════════════════════════════════════════
    // CONSTRUCTOR
    // ═══════════════════════════════════════════════════════════════════════
    
    constructor(address _tokenAddress) {
        tokenAddress = _tokenAddress;
        owner = msg.sender;
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // CORE DAO FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════
    
    /// Create a new proposal
    function createProposal(string memory _title, string memory _description) public returns (uint256) {
        require(bytes(_title).length > 0, "Title cannot be empty");
        require(bytes(_description).length > 0, "Description cannot be empty");
        
        // Get voter token balance (must have at least 100 tokens to propose)
        MyToken token = MyToken(tokenAddress);
        require(token.getBalance(msg.sender) >= 100 * 10**18, "Need 100+ tokens to propose");
        
        uint256 proposalId = proposalCount++;
        
        Proposal storage prop = proposals[proposalId];
        prop.id = proposalId;
        prop.title = _title;
        prop.description = _description;
        prop.proposer = msg.sender;
        prop.createdAt = block.timestamp;
        prop.endTime = block.timestamp + VOTING_PERIOD;
        prop.status = "Active";
        
        emit ProposalCreated(proposalId, _title, msg.sender);
        return proposalId;
    }
    
    /// Vote on a proposal (support = true for YES, false for NO)
    function vote(uint256 _proposalId, bool _support) public {
        require(_proposalId < proposalCount, "Proposal does not exist");
        
        Proposal storage prop = proposals[_proposalId];
        require(block.timestamp <= prop.endTime, "Voting period ended");
        require(!hasVoted[_proposalId][msg.sender], "Already voted");
        
        // Get voter token balance
        MyToken token = MyToken(tokenAddress);
        uint256 votingPower = token.getBalance(msg.sender);
        require(votingPower > 0, "Need tokens to vote");
        
        // Record vote
        hasVoted[_proposalId][msg.sender] = true;
        voteFor[_proposalId][msg.sender] = _support;
        
        if (_support) {
            prop.votesFor += votingPower;
        } else {
            prop.votesAgainst += votingPower;
        }
        
        emit VoteCasted(_proposalId, msg.sender, _support, votingPower);
    }
    
    /// Finalize a proposal (determine if passed or failed)
    function finalizeProposal(uint256 _proposalId) public {
        require(_proposalId < proposalCount, "Proposal does not exist");
        
        Proposal storage prop = proposals[_proposalId];
        require(block.timestamp > prop.endTime, "Voting still ongoing");
        require(!prop.executed, "Already executed");
        
        prop.executed = true;
        
        // Calculate total votes and determine outcome
        uint256 totalVotes = prop.votesFor + prop.votesAgainst;
        
        if (totalVotes == 0) {
            prop.status = "Failed";
        } else if (prop.votesFor > prop.votesAgainst) {
            prop.status = "Passed";
        } else {
            prop.status = "Failed";
        }
        
        emit ProposalExecuted(_proposalId, prop.status);
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // READ FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════
    
    /// Get proposal details
    function getProposal(uint256 _proposalId) public view returns (
        uint256 id,
        string memory title,
        string memory description,
        address proposer,
        uint256 createdAt,
        uint256 endTime,
        uint256 votesFor,
        uint256 votesAgainst,
        bool executed,
        string memory status
    ) {
        require(_proposalId < proposalCount, "Proposal does not exist");
        Proposal storage prop = proposals[_proposalId];
        
        return (
            prop.id,
            prop.title,
            prop.description,
            prop.proposer,
            prop.createdAt,
            prop.endTime,
            prop.votesFor,
            prop.votesAgainst,
            prop.executed,
            prop.status
        );
    }
    
    /// Get total proposals
    function getTotalProposals() public view returns (uint256) {
        return proposalCount;
    }
    
    /// Check if address has voted
    function hasUserVoted(uint256 _proposalId, address _user) public view returns (bool) {
        return hasVoted[_proposalId][_user];
    }
    
    /// Get user's vote on a proposal
    function getUserVote(uint256 _proposalId, address _user) public view returns (bool) {
        return voteFor[_proposalId][_user];
    }
    
    /// Check if voting is still active
    function isVotingActive(uint256 _proposalId) public view returns (bool) {
        return block.timestamp <= proposals[_proposalId].endTime;
    }
    
    /// Get voting result (YES%, NO%, Total Votes)
    function getVotingResult(uint256 _proposalId) public view returns (
        uint256 percentYes,
        uint256 percentNo,
        uint256 totalVotes
    ) {
        Proposal storage prop = proposals[_proposalId];
        totalVotes = prop.votesFor + prop.votesAgainst;
        
        if (totalVotes == 0) {
            return (0, 0, 0);
        }
        
        percentYes = (prop.votesFor * 100) / totalVotes;
        percentNo = (prop.votesAgainst * 100) / totalVotes;
        
        return (percentYes, percentNo, totalVotes);
    }
}
