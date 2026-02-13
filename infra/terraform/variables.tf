variable "region" {
  type        = string
  default     = "us-east-1"
  description = "AWS region"
}

variable "project_name" {
  type        = string
  default     = "blockchain-demo"
  description = "Project name prefix"
}

variable "mongodb_uri" {
  type        = string
  description = "MongoDB connection URI"
  sensitive   = true
}

variable "mongodb_db" {
  type        = string
  default     = "blockchain_demo"
  description = "MongoDB database name"
}

variable "cors_origins" {
  type        = string
  default     = "https://example.com"
  description = "CORS origins for backend"
}

variable "frontend_bucket_name" {
  type        = string
  description = "S3 bucket name for frontend (must be globally unique)"
}

variable "backend_image" {
  type        = string
  description = "ECR image URI with tag (e.g. <account>.dkr.ecr.<region>.amazonaws.com/blockchain-demo:latest)"
}
