#!/usr/bin/env bash
set -euo pipefail

REGION=${REGION:-"us-east-1"}
REPO_NAME=${REPO_NAME:-"blockchain-demo"}
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_URI="$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$REPO_NAME"

aws ecr describe-repositories --repository-names "$REPO_NAME" --region "$REGION" >/dev/null 2>&1 || \
  aws ecr create-repository --repository-name "$REPO_NAME" --region "$REGION"

aws ecr get-login-password --region "$REGION" | \
  docker login --username AWS --password-stdin "$ECR_URI"

docker build -t "$REPO_NAME:latest" ../../backend

docker tag "$REPO_NAME:latest" "$ECR_URI:latest"

docker push "$ECR_URI:latest"

echo "Pushed: $ECR_URI:latest"
