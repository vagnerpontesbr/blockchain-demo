#!/usr/bin/env bash
set -euo pipefail

BUCKET=${FRONTEND_BUCKET:?"Set FRONTEND_BUCKET"}

cd ../../frontend
npm install
npm run build

aws s3 sync dist "s3://$BUCKET"

echo "Frontend deployed to s3://$BUCKET"
