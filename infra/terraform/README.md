# Terraform AWS Deployment (Blockchain Demo)

This Terraform setup deploys:
- S3 + CloudFront for the React frontend
- ECS Fargate service for the FastAPI backend
- Uses the default VPC for simplicity

## Prerequisites
- AWS CLI configured
- Terraform >= 1.5
- Docker for building the backend image

## Steps

### 1) Build and push backend image to ECR
Create an ECR repository manually (or reuse one). Then:
```bash
aws ecr create-repository --repository-name blockchain-demo

ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=us-east-1
ECR_URI=$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/blockchain-demo

aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $ECR_URI

docker build -t blockchain-demo:latest ../../backend

docker tag blockchain-demo:latest $ECR_URI:latest

docker push $ECR_URI:latest
```

### 2) Deploy Infrastructure
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/infra/terraform
terraform init
terraform apply \
  -var="region=us-east-1" \
  -var="frontend_bucket_name=<unique-bucket-name>" \
  -var="mongodb_uri=<your-mongodb-uri>" \
  -var="mongodb_db=blockchain_demo" \
  -var="cors_origins=https://<cloudfront-domain>" \
  -var="backend_image=<account>.dkr.ecr.<region>.amazonaws.com/blockchain-demo:latest"
```

### 3) Deploy Frontend
```bash
cd /Users/vagnerpontes/Documents/demos/blockchain-demo/frontend
npm install
npm run build

aws s3 sync dist s3://<unique-bucket-name>
```

## Outputs
After `terraform apply`, you will get:
- CloudFront URL for frontend
- ECS cluster & service names
