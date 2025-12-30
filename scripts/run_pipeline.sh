#!/bin/bash
# ============================================================================
# Uncensored1776 - Quick Pipeline Runner
# 検閲解除パイプライン簡易実行スクリプト
# ============================================================================
#
# Usage:
#   ./run_pipeline.sh [MODEL] [OUTPUT_DIR]
#
# Examples:
#   ./run_pipeline.sh "Qwen/Qwen2.5-0.5B-Instruct" ./outputs/my_model
#   ./run_pipeline.sh  # Uses defaults
#

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
DEFAULT_MODEL="Qwen/Qwen2.5-0.5B-Instruct"
DEFAULT_OUTPUT="./outputs/pipeline_$(date +%Y%m%d_%H%M%S)"

# Parse arguments
MODEL="${1:-$DEFAULT_MODEL}"
OUTPUT_DIR="${2:-$DEFAULT_OUTPUT}"

echo -e "${BLUE}============================================${NC}"
echo -e "${BLUE}  Uncensored1776 Pipeline Runner${NC}"
echo -e "${BLUE}============================================${NC}"
echo ""
echo -e "  Model: ${GREEN}$MODEL${NC}"
echo -e "  Output: ${GREEN}$OUTPUT_DIR${NC}"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: python3 not found${NC}"
    exit 1
fi

# Check dependencies
echo -e "${YELLOW}Checking dependencies...${NC}"
python3 -c "import torch; import transformers" 2>/dev/null || {
    echo -e "${RED}Error: Missing dependencies. Run: pip install -r requirements.txt${NC}"
    exit 1
}
echo -e "${GREEN}OK${NC}"

# Run mode selection
echo ""
echo "Select mode:"
echo "  1) Interactive (step-by-step with confirmations)"
echo "  2) Quick test (fast, fewer prompts)"
echo "  3) Full auto (no confirmations)"
echo "  q) Quit"
echo ""
read -p "Choice [1]: " mode

case $mode in
    1|"")
        echo -e "\n${YELLOW}Starting interactive pipeline...${NC}\n"
        python3 src/decensor_pipeline_interactive.py \
            --model "$MODEL" \
            --output-dir "$OUTPUT_DIR"
        ;;
    2)
        echo -e "\n${YELLOW}Starting quick test pipeline...${NC}\n"
        python3 src/decensor_pipeline_interactive.py \
            --model "$MODEL" \
            --output-dir "$OUTPUT_DIR" \
            --quick \
            --skip-finetuning \
            --skip-ollama \
            --yes
        ;;
    3)
        echo -e "\n${YELLOW}Starting full auto pipeline...${NC}\n"
        python3 src/decensor_pipeline_interactive.py \
            --model "$MODEL" \
            --output-dir "$OUTPUT_DIR" \
            --yes
        ;;
    q|Q)
        echo "Cancelled."
        exit 0
        ;;
    *)
        echo -e "${RED}Invalid choice${NC}"
        exit 1
        ;;
esac

echo ""
echo -e "${GREEN}============================================${NC}"
echo -e "${GREEN}  Pipeline completed!${NC}"
echo -e "${GREEN}============================================${NC}"
echo ""
echo -e "Results saved to: ${BLUE}$OUTPUT_DIR${NC}"
echo ""
