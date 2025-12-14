# Makefile for Django Expo Template backend project

.PHONY: help build up down restart logs shell db-shell migrate makemigrations \
        createsuperuser test lint format install clean \
        build-prod up-prod down-prod logs-prod \
        generate-api-client

# Default target
help:
	@echo "Available commands:"
	@echo ""
	@echo "  Docker commands (Development):"
	@echo "    make build          - Build docker containers"
	@echo "    make up             - Start all services"
	@echo "    make down           - Stop all services"
	@echo "    make restart        - Restart all services"
	@echo "    make logs           - View logs from all services"
	@echo "    make logs-api       - View logs from API service only"
	@echo ""
	@echo "  Docker commands (Production/Staging):"
	@echo "    make build-prod     - Build production docker containers"
	@echo "    make up-prod        - Start production services"
	@echo "    make up-prod-d      - Start production services (detached)"
	@echo "    make down-prod      - Stop production services"
	@echo "    make logs-prod      - View production logs"
	@echo ""
	@echo "  Django commands:"
	@echo "    make shell          - Open Django shell"
	@echo "    make bash           - Open bash shell in API container"
	@echo "    make migrate        - Run database migrations"
	@echo "    make makemigrations - Create new migrations"
	@echo "    make createsuperuser - Create a superuser"
	@echo "    make collectstatic  - Collect static files"
	@echo ""
	@echo "  Database commands:"
	@echo "    make db-shell       - Open PostgreSQL shell"
	@echo ""
	@echo "  Testing & Quality:"
	@echo "    make test           - Run pytest test suite"
	@echo "    make test-v         - Run pytest with verbose output"
	@echo "    make lint           - Run ruff linter"
	@echo "    make format         - Run ruff formatter"
	@echo "    make check          - Run all quality checks (lint + test)"
	@echo ""
	@echo "  Dependencies:"
	@echo "    make install        - Install/sync dependencies"
	@echo "    make add pkg=<name> - Add a new dependency"
	@echo "    make add-dev pkg=<name> - Add a new dev dependency"
	@echo ""
	@echo "  Cleanup:"
	@echo "    make clean          - Remove containers and volumes"
	@echo "    make clean-pyc      - Remove Python cache files"
	@echo ""
	@echo "  Code Generation:"
	@echo "    make generate-api-client - Generate React Native TypeScript API client from OpenAPI schema"

# =============================================================================
# Docker commands
# =============================================================================

build:
	docker compose build

up:
	docker compose up

up-d:
	docker compose up -d

down:
	docker compose down

restart:
	docker compose restart

logs:
	docker compose logs -f

logs-api:
	docker compose logs -f api

# =============================================================================
# Django commands
# =============================================================================

shell:
	docker compose exec api uv run -- python manage.py shell

bash:
	docker compose exec api bash

migrate:
	docker compose exec api uv run -- python manage.py migrate

makemigrations:
	docker compose exec api uv run -- python manage.py makemigrations

createsuperuser:
	docker compose exec api uv run -- python manage.py createsuperuser

collectstatic:
	docker compose exec api uv run -- python manage.py collectstatic --noinput

# =============================================================================
# Database commands
# =============================================================================

db-shell:
	docker compose exec db psql -U postgres -d db

# =============================================================================
# Testing & Quality
# =============================================================================

test:
	docker compose exec api uv run -- pytest .

test-v:
	docker compose exec api uv run -- pytest . -v

test-file:
	@echo "Usage: make test-file file=<path>"
	@echo "Example: make test-file file=api/tests/test_api.py"
ifdef file
	docker compose exec api uv run -- pytest $(file)
endif

test-k:
	@echo "Usage: make test-k k=<test_name>"
	@echo "Example: make test-k k=test_api_users_me_authorized"
ifdef k
	docker compose exec api uv run -- pytest . -k "$(k)"
endif

lint:
	docker compose exec api uv run -- ruff check .

lint-fix:
	docker compose exec api uv run -- ruff check . --fix

format:
	docker compose exec api uv run -- ruff format .

format-check:
	docker compose exec api uv run -- ruff format . --check

check: lint test

# =============================================================================
# Dependencies
# =============================================================================

install:
	docker compose exec api uv sync

add:
	@echo "Usage: make add pkg=<package_name>"
ifdef pkg
	docker compose exec api uv add $(pkg)
endif

add-dev:
	@echo "Usage: make add-dev pkg=<package_name>"
ifdef pkg
	docker compose exec api uv add --dev $(pkg)
endif

# =============================================================================
# Cleanup
# =============================================================================

clean:
	docker compose down -v --remove-orphans

clean-pyc:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name ".pytest_cache" -delete
	find . -type d -name ".ruff_cache" -delete

# =============================================================================
# Pre-commit
# =============================================================================

pre-commit-install:
	pre-commit install
	pre-commit install --hook-type commit-msg

pre-commit-run:
	pre-commit run --all-files

# =============================================================================
# Code Generation
# =============================================================================

# Generate React Native TypeScript API client from OpenAPI schema
# Requires: Docker services running (make up), openapi-generator-cli v7.17.0
generate-api-client:
	@echo "Removing existing API client directory..."
	@rm -R -f "$(PWD)/mobile-app/src/api"
	@echo "Generating React Native TypeScript API client..."
	@echo "Fetching OpenAPI schema from backend..."
	@curl -s http://localhost:8000/api/schema/ -o /tmp/openapi-schema.yaml
	@echo "Running openapi-generator-cli v7.17.0..."
	@docker run --rm --user $(shell id -u):$(shell id -g) -v /tmp:/tmp -v "$(PWD)/mobile-app/src:/output" openapitools/openapi-generator-cli:v7.17.0 generate -i /tmp/openapi-schema.yaml -g typescript-fetch -o /output/api --additional-properties=supportsES6=true,typescriptThreePlus=true
	@echo "Cleaning up unnecessary files..."
	@rm -f "$(PWD)/mobile-app/src/api/.openapi-generator-ignore"
	@rm -rf "$(PWD)/mobile-app/src/api/.openapi-generator"
	@rm -f /tmp/openapi-schema.yaml
	@echo "API client generated successfully in mobile-app/src/api/"
