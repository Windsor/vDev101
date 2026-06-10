# Hermes Agent on ECS — build & deploy automation.
# Loads configuration from .env (copy .env.example first).

include .env
export

SHELL := /bin/bash
TF := terraform -chdir=terraform

REGISTRY := $(AWS_ACCOUNT_ID).dkr.ecr.$(AWS_REGION).amazonaws.com
IMAGE := $(REGISTRY)/$(PROJECT):$(IMAGE_TAG)
SECRET_NAME := $(PROJECT)/anthropic-api-key

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | \
	  awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

.PHONY: secret
secret: ## Store ANTHROPIC_API_KEY in Secrets Manager: make secret ANTHROPIC_API_KEY=sk-ant-...
	@test -n "$(ANTHROPIC_API_KEY)" || { echo "Pass ANTHROPIC_API_KEY=sk-ant-..."; exit 1; }
	@aws secretsmanager create-secret --name $(SECRET_NAME) \
	    --secret-string "$(ANTHROPIC_API_KEY)" --region $(AWS_REGION) >/dev/null 2>&1 || \
	 aws secretsmanager put-secret-value --secret-id $(SECRET_NAME) \
	    --secret-string "$(ANTHROPIC_API_KEY)" --region $(AWS_REGION) >/dev/null
	@echo "Stored secret: $(SECRET_NAME)"

.PHONY: secret-arn
secret-arn: ## Print the secret ARN
	@aws secretsmanager describe-secret --secret-id $(SECRET_NAME) \
	    --region $(AWS_REGION) --query ARN --output text

.PHONY: login
login: ## Authenticate Docker to ECR
	@aws ecr get-login-password --region $(AWS_REGION) | \
	  docker login --username AWS --password-stdin $(REGISTRY)

.PHONY: ecr
ecr: ## Create just the ECR repository (so an image can be pushed first)
	@$(TF) init -input=false >/dev/null
	@$(TF) apply -input=false -auto-approve -target=aws_ecr_repository.this \
	    -var="image=placeholder" -var="anthropic_secret_arn=placeholder"

.PHONY: build
build: ## Build the container image
	docker build -t $(IMAGE) .

.PHONY: push
push: login ## Push the image to ECR
	docker push $(IMAGE)

.PHONY: infra
infra: ## Apply full infrastructure (ECR, ECS, ALB, IAM, logs)
	@$(TF) init -input=false >/dev/null
	@$(TF) apply -input=false -auto-approve \
	    -var="region=$(AWS_REGION)" -var="project=$(PROJECT)" \
	    -var="image=$(IMAGE)" \
	    -var="anthropic_secret_arn=$$($(MAKE) -s secret-arn)"

.PHONY: deploy
deploy: ecr build push infra ## Full path: create repo, build, push, roll out
	@aws ecs update-service --cluster $(PROJECT) --service $(PROJECT) \
	    --force-new-deployment --region $(AWS_REGION) >/dev/null
	@echo "Deployed. URL: $$($(MAKE) -s url)"

.PHONY: url
url: ## Print the service URL
	@$(TF) output -raw service_url

.PHONY: logs
logs: ## Tail the agent logs
	@aws logs tail /ecs/$(PROJECT) --follow --region $(AWS_REGION)

.PHONY: destroy
destroy: ## Tear down all infrastructure
	@$(TF) destroy -input=false -auto-approve \
	    -var="image=$(IMAGE)" \
	    -var="anthropic_secret_arn=$$($(MAKE) -s secret-arn)"
