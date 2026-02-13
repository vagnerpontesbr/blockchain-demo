# AWS CLI Deployment Scripts

These scripts provide a quick AWS CLI based deployment flow.

## 1) Build & Push Backend Image
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/infra/aws-cli
REGION=us-east-1 REPO_NAME=blockchain-demo ./01_build_push_backend.sh
```

## 2) Create S3 + CloudFront
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/infra/aws-cli
REGION=us-east-1 FRONTEND_BUCKET=your-unique-bucket ./02_create_infra.sh
```

## 3) Deploy Frontend
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/infra/aws-cli
FRONTEND_BUCKET=your-unique-bucket ./03_deploy_frontend.sh
```

## Notes
- For backend ECS deployment, use the Terraform scripts (recommended).
- These CLI scripts are best for quick demos.
