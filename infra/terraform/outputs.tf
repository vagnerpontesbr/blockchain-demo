output "frontend_bucket" {
  value = aws_s3_bucket.frontend.bucket
}

output "frontend_cloudfront_url" {
  value = aws_cloudfront_distribution.frontend.domain_name
}

output "ecs_cluster" {
  value = aws_ecs_cluster.this.name
}

output "ecs_service" {
  value = aws_ecs_service.backend.name
}
