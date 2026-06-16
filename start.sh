#!/bin/bash

# PDF RAG Chatbot Quick Start Script
# Run this to start the entire application

echo "🚀 PDF RAG Chatbot - Quick Start"
echo "=================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  .env file not found${NC}"
    echo "Creating .env from template..."
    cp .env.example .env
    echo -e "${GREEN}✓ Created .env${NC}"
    echo "Please edit .env with your API keys"
    echo ""
fi

# Check if venv exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
    echo -e "${GREEN}✓ Created venv${NC}"
fi

# Activate venv
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo -e "${YELLOW}Installing Python dependencies...${NC}"
pip install -r backend/requirements.txt > /dev/null 2>&1
echo -e "${GREEN}✓ Dependencies installed${NC}"

echo ""
echo -e "${GREEN}✓ Backend setup complete${NC}"
echo ""
echo -e "${YELLOW}Starting backend on http://localhost:5000${NC}"
echo "Make sure Ollama is running: ${YELLOW}ollama serve${NC}"
echo ""

# Start the backend
python backend/app.py
