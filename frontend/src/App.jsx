import { useEffect, useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function App() {
  const [bank, setBank] = useState("");
  const [branch, setBranch] = useState("");
  const [account, setAccount] = useState("");
  const [session, setSession] = useState(null);

  const [amount, setAmount] = useState(100.0);
  const [currency, setCurrency] = useState("USD");
  const [fromAccount, setFromAccount] = useState("");
  const [toAccount, setToAccount] = useState("");
  const [description, setDescription] = useState("Demo transfer");

  const [lastBlock, setLastBlock] = useState(null);
  const [transactions, setTransactions] = useState([]);
  const [blocks, setBlocks] = useState([]);

  useEffect(() => {
    const saved = localStorage.getItem("access_session");
    if (saved) {
      setSession(JSON.parse(saved));
    }
  }, []);

  useEffect(() => {
    fetch(`${API_URL}/api/transactions`)
      .then((res) => res.json())
      .then((data) => setTransactions(data.items || []))
      .catch(() => setTransactions([]));

    fetch(`${API_URL}/api/blocks`)
      .then((res) => res.json())
      .then((data) => setBlocks(data.items || []))
      .catch(() => setBlocks([]));
  }, [lastBlock]);

  const handleLogin = async () => {
    const res = await fetch(`${API_URL}/api/access/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ bank, branch, account })
    });
    const data = await res.json();
    if (data.session) {
      localStorage.setItem("access_session", JSON.stringify(data.session));
      setSession(data.session);
    }
  };

  const handleTransaction = async () => {
    if (!session) return;
    const payload = {
      access_id: session.access_id,
      amount: Number(amount),
      currency,
      from_account: fromAccount,
      to_account: toAccount,
      description
    };
    const res = await fetch(`${API_URL}/api/transactions`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (data.block) {
      setLastBlock(data.block);
    }
  };

  return (
    <div className="page">
      <header className="header">
        <div>
          <h1>Blockchain Transaction Demo</h1>
          <p>Demonstrating financial transaction hashing with a blockchain-style chain.</p>
        </div>
        <div className="tag">AWS + MongoDB</div>
      </header>

      <section className="card">
        <h2>Access Control</h2>
        <p className="muted">Enter bank, branch, and account to connect to the demo.</p>
        <div className="grid">
          <input placeholder="Bank" value={bank} onChange={(e) => setBank(e.target.value)} />
          <input placeholder="Branch" value={branch} onChange={(e) => setBranch(e.target.value)} />
          <input placeholder="Account" value={account} onChange={(e) => setAccount(e.target.value)} />
          <button onClick={handleLogin}>Connect</button>
        </div>
        {session && (
          <div className="session">
            Connected: {session.bank} / {session.branch} / {session.account_masked}
          </div>
        )}
      </section>

      <section className="card">
        <h2>Create Transaction</h2>
        <p className="muted">A new block will be created with the SHA-256 hash.</p>
        <div className="grid">
          <input type="number" value={amount} onChange={(e) => setAmount(e.target.value)} />
          <input value={currency} onChange={(e) => setCurrency(e.target.value)} />
          <input placeholder="From Account" value={fromAccount} onChange={(e) => setFromAccount(e.target.value)} />
          <input placeholder="To Account" value={toAccount} onChange={(e) => setToAccount(e.target.value)} />
          <input placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} />
          <button onClick={handleTransaction} disabled={!session}>Submit Transaction</button>
        </div>
        {lastBlock && (
          <div className="block">
            <div><strong>Block Hash:</strong> {lastBlock.hash}</div>
            <div><strong>Prev Hash:</strong> {lastBlock.prev_hash}</div>
          </div>
        )}
      </section>

      <section className="card">
        <h2>Recent Blocks</h2>
        <div className="list">
          {blocks.map((b) => (
            <div key={b.hash} className="list-item">
              <div>#{b.index} • {b.timestamp}</div>
              <div className="muted">{b.hash}</div>
            </div>
          ))}
        </div>
      </section>

      <section className="card">
        <h2>Recent Transactions</h2>
        <div className="list">
          {transactions.map((t) => (
            <div key={t.transaction_id} className="list-item">
              <div>{t.currency} {t.amount} • {t.from_account} → {t.to_account}</div>
              <div className="muted">{t.transaction_id} • {t.created_at}</div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
