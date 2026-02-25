// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * @title Counter
 * @dev A simple counter contract for beginners
 * 
 * WHAT IT DOES:
 * - Stores a number (count)
 * - Can increment it (+1)
 * - Can decrement it (-1)
 * - Only owner can reset it to 0
 */
contract Counter {
    // ═══════════════════════════════════════════════════════════════
    // STATE VARIABLES (stored on blockchain)
    // ═══════════════════════════════════════════════════════════════
    
    uint256 public count = 0;  // A number that changes
    address public owner;       // Who deployed this contract
    
    // ═══════════════════════════════════════════════════════════════
    // EVENTS (log important actions)
    // ═══════════════════════════════════════════════════════════════
    
    event Incremented(uint256 newCount);
    event Decremented(uint256 newCount);
    event Reset(address who, uint256 timestamp);
    
    // ═══════════════════════════════════════════════════════════════
    // CONSTRUCTOR (runs once when deployed)
    // ═══════════════════════════════════════════════════════════════
    
    constructor() {
        owner = msg.sender;  // Store who deployed this
    }
    
    // ═══════════════════════════════════════════════════════════════
    // WRITE FUNCTIONS (change state on blockchain)
    // ═══════════════════════════════════════════════════════════════
    
    /// Add 1 to counter
    function increment() public {
        count++;
        emit Incremented(count);
    }
    
    /// Subtract 1 from counter
    function decrement() public {
        require(count > 0, "Counter cannot go below 0");
        count--;
        emit Decremented(count);
    }
    
    /// Reset counter (only owner)
    function reset() public {
        require(msg.sender == owner, "Only owner can reset");
        uint256 oldCount = count;
        count = 0;
        emit Reset(msg.sender, block.timestamp);
    }
    
    // ═══════════════════════════════════════════════════════════════
    // READ FUNCTIONS (view = no blockchain change, no gas)
    // ═══════════════════════════════════════════════════════════════
    
    /// Get current count
    function getCount() public view returns (uint256) {
        return count;
    }
    
    /// Get owner address
    function getOwner() public view returns (address) {
        return owner;
    }
}


/**
 * @title HelloWorld
 * @dev A simple hello world contract to store and change a message
 * 
 * WHAT IT DOES:
 * - Stores a text message
 * - Can change the message
 * - Anyone can read it
 */
contract HelloWorld {
    // ═══════════════════════════════════════════════════════════════
    // STATE VARIABLES
    // ═══════════════════════════════════════════════════════════════
    
    string public message = "Hello Blockchain!";
    address public lastModifier;
    uint256 public modificationCount = 0;
    
    // ═══════════════════════════════════════════════════════════════
    // EVENTS
    // ═══════════════════════════════════════════════════════════════
    
    event MessageChanged(string newMessage, address who, uint256 timestamp);
    
    // ═══════════════════════════════════════════════════════════════
    // WRITE FUNCTIONS
    // ═══════════════════════════════════════════════════════════════
    
    /// Change the message (anyone can do it)
    function setMessage(string memory newMessage) public {
        require(bytes(newMessage).length > 0, "Message cannot be empty");
        require(bytes(newMessage).length <= 100, "Message too long (max 100 chars)");
        
        message = newMessage;
        lastModifier = msg.sender;
        modificationCount++;
        
        emit MessageChanged(newMessage, msg.sender, block.timestamp);
    }
    
    // ═══════════════════════════════════════════════════════════════
    // READ FUNCTIONS
    // ═══════════════════════════════════════════════════════════════
    
    /// Get current message
    function getMessage() public view returns (string memory) {
        return message;
    }
    
    /// Get info about last modification
    function getLastModification() public view returns (
        string memory _message,
        address _modifier,
        uint256 _count
    ) {
        return (message, lastModifier, modificationCount);
    }
}


/**
 * @title SimpleBank
 * @dev A basic bank contract where users can deposit and withdraw
 * 
 * WHAT IT DOES:
 * - Users can deposit Ether
 * - Users can withdraw their Ether
 * - Track who has how much
 * - Owner can see total balance
 */
contract SimpleBank {
    // ═══════════════════════════════════════════════════════════════
    // STATE VARIABLES
    // ═══════════════════════════════════════════════════════════════
    
    mapping(address => uint256) public balances;
    address public owner;
    uint256 public totalDeposits = 0;
    
    // ═══════════════════════════════════════════════════════════════
    // EVENTS
    // ═══════════════════════════════════════════════════════════════
    
    event Deposited(address indexed who, uint256 amount);
    event Withdrawn(address indexed who, uint256 amount);
    
    // ═══════════════════════════════════════════════════════════════
    // CONSTRUCTOR
    // ═══════════════════════════════════════════════════════════════
    
    constructor() {
        owner = msg.sender;
    }
    
    // ═══════════════════════════════════════════════════════════════
    // WRITE FUNCTIONS
    // ═══════════════════════════════════════════════════════════════
    
    /// Deposit Ether into bank (payable = accepts Ether)
    function deposit() public payable {
        require(msg.value > 0, "Deposit must be > 0");
        
        balances[msg.sender] += msg.value;
        totalDeposits += msg.value;
        
        emit Deposited(msg.sender, msg.value);
    }
    
    /// Withdraw Ether from bank
    function withdraw(uint256 amount) public {
        require(amount > 0, "Withdraw must be > 0");
        require(balances[msg.sender] >= amount, "Insufficient balance");
        
        balances[msg.sender] -= amount;
        totalDeposits -= amount;
        
        // Send Ether back to user
        payable(msg.sender).transfer(amount);
        
        emit Withdrawn(msg.sender, amount);
    }
    
    // ═══════════════════════════════════════════════════════════════
    // READ FUNCTIONS
    // ═══════════════════════════════════════════════════════════════
    
    /// Get balance of an address
    function getBalance(address user) public view returns (uint256) {
        return balances[user];
    }
    
    /// Get total Ether in bank
    function getTotalBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// Get total deposits tracked
    function getTotalDeposits() public view returns (uint256) {
        return totalDeposits;
    }
}
