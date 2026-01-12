#!/bin/bash
# ============================================
# Japanese Learning Backend - Development Server
# ============================================
# Usage: ./scripts/dev.sh [options]
#
# Options:
#   --host HOST     Bind to host (default: 127.0.0.1)
#   --port PORT     Bind to port (default: 8000)
#   --docker        Run with Docker Compose
#   --help          Show this help message

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Default values
HOST="127.0.0.1"
PORT="8000"
USE_DOCKER=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --host)
            HOST="$2"
            shift 2
            ;;
        --port)
            PORT="$2"
            shift 2
            ;;
        --docker)
            USE_DOCKER=true
            shift
            ;;
        --help)
            head -n 12 "$0" | tail -n 10
            exit 0
            ;;
        *)
            echo -e "${RED}Unknown option: $1${NC}"
            exit 1
            ;;
    esac
done

# Get script directory and project root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Japanese Learning Backend - Dev Server${NC}"
echo -e "${GREEN}========================================${NC}"

# Check for .env file
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        echo -e "${YELLOW}Warning: .env file not found. Copying from .env.example${NC}"
        cp .env.example .env
        echo -e "${YELLOW}Please edit .env file with your actual values${NC}"
    else
        echo -e "${RED}Error: .env file not found${NC}"
        exit 1
    fi
fi

if [ "$USE_DOCKER" = true ]; then
    echo -e "${GREEN}Starting with Docker Compose...${NC}"
    docker compose up --build
else
    # Check if uv is installed
    if ! command -v uv &> /dev/null; then
        echo -e "${RED}Error: uv is not installed${NC}"
        echo -e "Install with: curl -LsSf https://astral.sh/uv/install.sh | sh"
        exit 1
    fi

    # Install dependencies if needed
    if [ ! -d ".venv" ]; then
        echo -e "${YELLOW}Installing dependencies...${NC}"
        uv sync
    fi

    echo -e "${GREEN}Starting uvicorn server...${NC}"
    echo -e "  Host: ${HOST}"
    echo -e "  Port: ${PORT}"
    echo -e "  Reload: enabled"
    echo -e "${GREEN}========================================${NC}"
    echo ""

    # Run the development server
    uv run uvicorn app.main:app \
        --host "$HOST" \
        --port "$PORT" \
        --reload \
        --reload-dir app
fi
