variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "project" {
  description = "Name prefix for all resources"
  type        = string
  default     = "hermes-agent"
}

variable "image" {
  description = "Full ECR image URI (repo:tag) the service should run"
  type        = string
}

variable "anthropic_secret_arn" {
  description = "ARN of the Secrets Manager secret holding ANTHROPIC_API_KEY"
  type        = string
}

variable "cpu" {
  description = "Fargate task CPU units (256 = 0.25 vCPU)"
  type        = number
  default     = 512
}

variable "memory" {
  description = "Fargate task memory in MiB"
  type        = number
  default     = 1024
}

variable "desired_count" {
  description = "Number of running tasks"
  type        = number
  default     = 1
}
