#!/usr/bin/env bash
set -euo pipefail

REGION=${REGION:-"us-east-1"}
PROJECT=${PROJECT:-"blockchain-demo"}
BUCKET=${FRONTEND_BUCKET:-"${PROJECT}-frontend-$RANDOM"}

# Create S3 bucket for frontend
aws s3api create-bucket \
  --bucket "$BUCKET" \
  --region "$REGION" \
  ${REGION:+--create-bucket-configuration LocationConstraint=$REGION}

# Enable static website hosting
aws s3 website "s3://$BUCKET" --index-document index.html --error-document index.html

# Public read policy
cat > /tmp/s3-policy.json <<POLICY
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicRead",
      "Effect": "Allow",
      "Principal": "*",
      "Action": ["s3:GetObject"],
      "Resource": ["arn:aws:s3:::$BUCKET/*"]
    }
  ]
}
POLICY
aws s3api put-bucket-policy --bucket "$BUCKET" --policy file:///tmp/s3-policy.json

# CloudFront distribution
DISTRIBUTION_ID=$(aws cloudfront create-distribution \
  --origin-domain-name "$BUCKET.s3.amazonaws.com" \
  --default-root-object index.html \
  --query 'Distribution.Id' --output text)

echo "S3 Bucket: $BUCKET"
echo "CloudFront Distribution: $DISTRIBUTION_ID"
