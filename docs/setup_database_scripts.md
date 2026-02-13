# MongoDB Setup (Blockchain Demo)

This file defines the MongoDB collections and indexes for the demo.

## Database
- `blockchain_demo`

## Collections & Indexes (mongosh)
```javascript
use blockchain_demo

// Collections
db.createCollection("access")
db.createCollection("transactions")
db.createCollection("blocks")

// access
// access_id is the session token for the demo
db.access.createIndex({ access_id: 1 }, { unique: true, name: "access_id_uq" })

// transactions
// transaction_id is the demo transaction identifier
db.transactions.createIndex({ transaction_id: 1 }, { unique: true, name: "transaction_id_uq" })
db.transactions.createIndex({ access_id: 1 }, { name: "tx_access_idx" })
db.transactions.createIndex({ created_at: -1 }, { name: "tx_created_idx" })

// blocks
// index = blockchain position
// hash uniqueness guarantees chain integrity
db.blocks.createIndex({ index: 1 }, { unique: true, name: "block_index_uq" })
db.blocks.createIndex({ hash: 1 }, { unique: true, name: "block_hash_uq" })
db.blocks.createIndex({ prev_hash: 1 }, { name: "block_prev_hash_idx" })
```
