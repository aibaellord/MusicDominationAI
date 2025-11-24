#!/bin/bash

# Production Deployment Script
# Deploys AuroraMaximus with all maximum enhancements

set -e

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     AURORAMAXIMUS - PRODUCTION DEPLOYMENT                  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Configuration
ENVIRONMENT=${1:-production}
DEPLOY_DIR="./deployment/${ENVIRONMENT}"

echo -e "${YELLOW}Deploying to: ${ENVIRONMENT}${NC}"
echo ""

# Step 1: Validate environment
echo "📋 Step 1: Validating environment..."
if [ ! -d "$DEPLOY_DIR" ]; then
    echo -e "${RED}Error: Deployment directory not found: $DEPLOY_DIR${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Environment validated${NC}"
echo ""

# Step 2: Run tests
echo "🧪 Step 2: Running tests..."
if ! python -m pytest tests/ -v --tb=short; then
    echo -e "${RED}Error: Tests failed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ All tests passed${NC}"
echo ""

# Step 3: Build Docker images
echo "🐳 Step 3: Building Docker images..."
if ! docker-compose -f docker/docker-compose.yml build; then
    echo -e "${RED}Error: Docker build failed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker images built${NC}"
echo ""

# Step 4: Deploy services
echo "🚀 Step 4: Deploying services..."
if [ "$ENVIRONMENT" = "production" ]; then
    # Kubernetes deployment
    if command -v kubectl &> /dev/null; then
        kubectl apply -f deployment/kubernetes/
        echo -e "${GREEN}✓ Kubernetes deployment complete${NC}"
    else
        echo -e "${YELLOW}⚠ kubectl not found, skipping Kubernetes deployment${NC}"
    fi
else
    # Docker Compose deployment
    docker-compose -f docker/docker-compose.yml up -d
    echo -e "${GREEN}✓ Docker Compose deployment complete${NC}"
fi
echo ""

# Step 5: Health checks
echo "🏥 Step 5: Running health checks..."
sleep 5  # Wait for services to start

# Check API
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ API health check passed${NC}"
else
    echo -e "${RED}✗ API health check failed${NC}"
    exit 1
fi

# Check maximum quality endpoint
if curl -f http://localhost:8000/maximum-quality/capabilities > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Maximum quality endpoint available${NC}"
else
    echo -e "${RED}✗ Maximum quality endpoint failed${NC}"
    exit 1
fi
echo ""

# Step 6: Verify deployment
echo "✅ Step 6: Verifying deployment..."
echo "Checking services..."

# List running containers
if [ "$ENVIRONMENT" != "production" ]; then
    docker-compose -f docker/docker-compose.yml ps
fi

echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║     DEPLOYMENT COMPLETE - ALL SYSTEMS OPERATIONAL         ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "🌐 API: http://localhost:8000"
echo "📚 Docs: http://localhost:8000/docs"
echo "🎯 Maximum Quality: http://localhost:8000/maximum-quality/capabilities"
echo ""








