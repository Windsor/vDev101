output "ecr_repository_url" {
  description = "Push images here"
  value       = aws_ecr_repository.this.repository_url
}

output "service_url" {
  description = "Base URL of the running agent"
  value       = "http://${aws_lb.this.dns_name}"
}

output "cluster_name" {
  value = aws_ecs_cluster.this.name
}

output "service_name" {
  value = aws_ecs_service.this.name
}
