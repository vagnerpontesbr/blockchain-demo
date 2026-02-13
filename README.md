# Blockchain Demo

This application demonstrates how a financial transaction can be processed and secured with a blockchain‑style hash chain. It uses a Node.js frontend (React + Vite), a Python backend (FastAPI), MongoDB for persistence, and is designed for deployment on AWS.

## Stack
- Frontend: React + Vite (Node.js)
- Backend: FastAPI (Python)
- Database: MongoDB
- Cloud: AWS (recommended deployment target)

## Access Control
The app requires bank, branch, and account input to create an access session. This is a demo‑level access control mechanism to illustrate a financial context.

## Project Structure
- `backend/` FastAPI API and blockchain hash logic
- `frontend/` React UI
- `docs/` Documentation
- `infra/` AWS Terraform deployment
- `infra/aws-cli/` AWS CLI deployment scripts

## Module Tree
```
blockchain-demo/
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   └── app/
│       ├── api/
│       │   └── routes.py
│       ├── core/
│       │   └── settings.py
│       ├── db/
│       │   └── mongo.py
│       ├── models/
│       │   ├── access.py
│       │   ├── block.py
│       │   └── transaction.py
│       ├── services/
│       │   └── blockchain.py
│       └── main.py
├── docs/
│   └── setup_database_scripts.md
├── infra/
│   └── terraform/
│       ├── README.md
│       ├── main.tf
│       ├── outputs.tf
│       └── variables.tf
├── infra/
│   └── aws-cli/
│       ├── 01_build_push_backend.sh
│       ├── 02_create_infra.sh
│       ├── 03_deploy_frontend.sh
│       └── README.md
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       └── styles.css
└── README.md
```

## Configuration

### Backend (.env)
Create a `.env` file in `backend/` using `backend/.env.example` as reference.

Required:
```
MONGODB_URI="mongodb+srv://..."
MONGODB_DB="blockchain_demo"
```

Optional (defaults are set in `settings.py`):
```
APP_NAME="Blockchain Demo"
APP_ENV="dev"
MONGODB_ACCESS_COLLECTION="access"
MONGODB_TRANSACTIONS_COLLECTION="transactions"
MONGODB_BLOCKS_COLLECTION="blocks"
HASH_ALGORITHM="sha256"
CORS_ORIGINS="http://localhost:5173"
```

### Frontend (.env)
Create `frontend/.env` if the API is not local:
```
VITE_API_URL="http://localhost:8000"
```

## Run Locally

### Backend Setup
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run API:
```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/frontend
npm install
npm run dev
```

## API Endpoints
- `POST /api/access/login`
- `POST /api/transactions`
- `GET /api/transactions`
- `GET /api/blocks`
- `GET /api/chain/verify`

## AWS Notes
Recommended deployment:
- Frontend: S3 + CloudFront
- Backend: ECS Fargate or EC2
- Database: MongoDB Atlas

## MongoDB Atlas Setup (Free Tier + Evaluation)
Atlas Console: [https://cloud.mongodb.com/](https://cloud.mongodb.com/)

1. Create an account at MongoDB Atlas and log in.
2. Create a new Project.
3. Click **Build a Database** and choose **Free (Shared)**.
4. Select your cloud provider and region.
5. Create the cluster (M0 free tier).
6. Create a database user and password.
7. Add your IP to the Network Access list.
8. Click **Connect** and copy the connection string.
9. Set `MONGODB_URI` in `backend/.env`.

### Performance Tests
For performance and load testing, start with **M30** or higher.
