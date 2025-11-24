#!/bin/bash
# AuroraMaximus Deployment Script
# Automated deployment for production

set -e

echo "🚀 AuroraMaximus Deployment Script"
echo "===================================="

# Configuration
ENVIRONMENT=${1:-production}
KUBERNETES_NAMESPACE=${2:-auroramaximus}

echo "Environment: $ENVIRONMENT"
echo "Namespace: $KUBERNETES_NAMESPACE"

# Build Docker images
echo ""
echo "📦 Building Docker images..."
docker build -t auroramaximus/api:latest -f docker/Dockerfile .
docker build -t auroramaximus/worker:latest -f docker/Dockerfile.worker .
docker build -t auroramaximus/worker-gpu:latest -f docker/Dockerfile.worker.gpu .

# Push to registry (if configured)
if [ -n "$DOCKER_REGISTRY" ]; then
    echo ""
    echo "📤 Pushing images to registry..."
    docker tag auroramaximus/api:latest $DOCKER_REGISTRY/auroramaximus/api:latest
    docker tag auroramaximus/worker:latest $DOCKER_REGISTRY/auroramaximus/worker:latest
    docker tag auroramaximus/worker-gpu:latest $DOCKER_REGISTRY/auroramaximus/worker-gpu:latest
    
    docker push $DOCKER_REGISTRY/auroramaximus/api:latest
    docker push $DOCKER_REGISTRY/auroramaximus/worker:latest
    docker push $DOCKER_REGISTRY/auroramaximus/worker-gpu:latest
fi

# Deploy to Kubernetes
if command -v kubectl &> /dev/null; then
    echo ""
    echo "☸️  Deploying to Kubernetes..."
    
    # Create namespace
    kubectl create namespace $KUBERNETES_NAMESPACE --dry-run=client -o yaml | kubectl apply -f -
    
    # Apply configurations
    kubectl apply -f deployment/kubernetes/ -n $KUBERNETES_NAMESPACE
    
    # Wait for rollout
    kubectl rollout status deployment/auroramaximus-api -n $KUBERNETES_NAMESPACE
    kubectl rollout status deployment/auroramaximus-worker -n $KUBERNETES_NAMESPACE
    
    echo "✅ Deployment complete!"
else
    echo ""
    echo "⚠️  kubectl not found. Skipping Kubernetes deployment."
    echo "   Using Docker Compose instead..."
    
    cd docker
    docker-compose up -d
    cd ..
    
    echo "✅ Docker Compose deployment complete!"
fi

# Health check
echo ""
echo "🏥 Running health checks..."
sleep 5

if command -v curl &> /dev/null; then
    API_URL=${API_URL:-http://localhost:8000}
    if curl -f "$API_URL/health" > /dev/null 2>&1; then
        echo "✅ API health check passed"
    else
        echo "❌ API health check failed"
        exit 1
    fi
fi

echo ""
echo "🎉 Deployment successful!"
echo ""
echo "Next steps:"
echo "  - Monitor logs: kubectl logs -f deployment/auroramaximus-api -n $KUBERNETES_NAMESPACE"
echo "  - Check metrics: http://localhost:9090 (Prometheus)"
echo "  - View dashboard: http://localhost:3000 (Grafana)"
echo "  - API docs: http://localhost:8000/docs"

