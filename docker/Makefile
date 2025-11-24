# AuroraMaximus Docker Makefile
# Simplifies common Docker operations

.PHONY: help up down restart logs ps shell clean build rebuild

help:
	@echo "AuroraMaximus Docker Commands:"
	@echo "  make up          - Start all services"
	@echo "  make down         - Stop all services"
	@echo "  make restart      - Restart all services"
	@echo "  make logs         - Show logs from all services"
	@echo "  make ps           - Show running containers"
	@echo "  make shell-api    - Open shell in API container"
	@echo "  make shell-worker - Open shell in worker container"
	@echo "  make clean        - Remove containers and volumes"
	@echo "  make build        - Build Docker images"
	@echo "  make rebuild      - Rebuild Docker images from scratch"

up:
	docker-compose up -d
	@echo "Services started. API available at http://localhost:8000"
	@echo "Flower (Celery monitor) at http://localhost:5555"

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

ps:
	docker-compose ps

shell-api:
	docker-compose exec fastapi /bin/bash

shell-worker:
	docker-compose exec worker /bin/bash

clean:
	docker-compose down -v
	@echo "Containers and volumes removed"

build:
	docker-compose build

rebuild:
	docker-compose build --no-cache

# Database operations
db-shell:
	docker-compose exec postgres psql -U aurora -d aurora_db

db-backup:
	docker-compose exec postgres pg_dump -U aurora aurora_db > backup_$(shell date +%Y%m%d_%H%M%S).sql

# MinIO operations
minio-console:
	@echo "MinIO Console available at http://localhost:9001"
	@echo "Access Key: minioadmin"
	@echo "Secret Key: minioadmin"

# Health checks
health:
	@echo "Checking service health..."
	@curl -s http://localhost:8000/health | python -m json.tool || echo "API not responding"
	@docker-compose ps

# Development helpers
dev-up:
	docker-compose -f docker-compose.yml up -d
	@echo "Development environment started"

dev-down:
	docker-compose -f docker-compose.yml down

# Production helpers (when ready)
prod-up:
	docker-compose -f docker-compose.prod.yml up -d

prod-down:
	docker-compose -f docker-compose.prod.yml down

