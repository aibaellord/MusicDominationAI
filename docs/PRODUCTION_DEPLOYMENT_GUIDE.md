# Production Deployment Guide

## Overview

This guide covers deploying AuroraMaximus with all maximum enhancements to production.

---

## Prerequisites

- Docker and Docker Compose installed
- Python 3.10+ installed
- All dependencies installed (`pip install -r requirements.txt`)
- Kubernetes cluster (for production deployment)

---

## Quick Deployment

### Development/Staging

```bash
# Run deployment script
./scripts/production_deploy.sh staging
```

### Production

```bash
# Run deployment script
./scripts/production_deploy.sh production
```

---

## Manual Deployment Steps

### 1. Validate Environment

```bash
# Run tests
python -m pytest tests/ -v

# Validate maximum quality
python scripts/validate_maximum_quality.py
```

### 2. Build Docker Images

```bash
cd docker
docker-compose build
```

### 3. Deploy Services

#### Docker Compose (Development/Staging)

```bash
docker-compose up -d
```

#### Kubernetes (Production)

```bash
kubectl apply -f deployment/kubernetes/
```

### 4. Health Checks

```bash
# Check API
curl http://localhost:8000/health

# Check maximum quality endpoint
curl http://localhost:8000/maximum-quality/capabilities
```

---

## Configuration

### Environment Variables

```bash
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# Maximum Quality Settings
MAX_QUALITY_ENABLE_ALL=true
MAX_QUALITY_DEFAULT_MODE=maximum

# Performance
ENABLE_GPU=true
ENABLE_CACHING=true
CACHE_SIZE=1000

# Database
DATABASE_URL=postgresql://user:pass@localhost/auroramaximus
REDIS_URL=redis://localhost:6379
```

---

## Monitoring

### Health Endpoints

- API Health: `http://localhost:8000/health`
- Maximum Quality: `http://localhost:8000/maximum-quality/capabilities`
- Metrics: `http://localhost:8000/metrics`

### Monitoring Tools

- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`
- Flower (Celery): `http://localhost:5555`

---

## Performance Optimization

### Enable GPU Acceleration

```python
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer

optimizer = MaximumPerformanceOptimizer(
    sr=44100,
    enable_gpu=True,
    enable_caching=True,
)
```

### Enable Caching

Caching is automatically enabled in production. Cache statistics available via:

```python
stats = optimizer.get_performance_stats()
print(stats["cache_stats"])
```

---

## Scaling

### Horizontal Scaling

```bash
# Scale API workers
docker-compose scale api=3

# Scale Celery workers
docker-compose scale worker=5
```

### Kubernetes Scaling

```bash
kubectl scale deployment auroramaximus-api --replicas=3
kubectl scale deployment auroramaximus-worker --replicas=5
```

---

## Troubleshooting

### Services Not Starting

1. Check logs: `docker-compose logs`
2. Verify ports are available
3. Check environment variables

### Performance Issues

1. Enable GPU acceleration
2. Increase cache size
3. Scale workers horizontally

### Quality Issues

1. Run validation: `python scripts/validate_maximum_quality.py`
2. Check metrics endpoint
3. Review processing reports

---

## Rollback

### Docker Compose

```bash
docker-compose down
docker-compose up -d --scale api=1
```

### Kubernetes

```bash
kubectl rollout undo deployment/auroramaximus-api
```

---

## Backup & Recovery

### Database Backup

```bash
pg_dump -U user auroramaximus > backup.sql
```

### Cache Backup

```bash
redis-cli --rdb /path/to/backup.rdb
```

---

## Security

### API Authentication

Configure authentication in `api/middleware/auth.py`

### Rate Limiting

Configure in `api/middleware/rate_limit.py`

### SSL/TLS

Configure reverse proxy (nginx/traefik) for SSL termination

---

## Maintenance

### Update Dependencies

```bash
pip install -r requirements.txt --upgrade
docker-compose build --no-cache
```

### Clear Cache

```python
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer

optimizer = MaximumPerformanceOptimizer()
optimizer.clear_cache()
```

---

## Support

For issues or questions:
1. Check logs: `docker-compose logs`
2. Run validation: `python scripts/validate_maximum_quality.py`
3. Review documentation
4. Check GitHub issues

---

*Last Updated: Production Ready*








