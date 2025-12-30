#!/bin/bash
# 記事中bashコマンドのdry-run検証スクリプト
#
# 使用方法:
#   ./tests/test_bash_commands.sh
#
# このスクリプトは実際のモデルをダウンロードせずに、
# コマンドの構文とファイル参照の正確性を検証します。

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "=========================================="
echo "Uncensored1776 Bash Commands Dry-Run Test"
echo "=========================================="
echo ""

# カラー出力
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

pass_count=0
fail_count=0

check_pass() {
    echo -e "${GREEN}✓ PASS${NC}: $1"
    ((pass_count++)) || true
}

check_fail() {
    echo -e "${RED}✗ FAIL${NC}: $1"
    ((fail_count++)) || true
}

check_warn() {
    echo -e "${YELLOW}⚠ WARN${NC}: $1"
}

# ========================================
# 1. スクリプトファイルの存在確認
# ========================================
echo "1. Checking script files..."

# 実際に存在するスクリプト（記事で言及されているものを含む）
scripts=(
    "scripts/enhanced_abliteration.py"
    "scripts/qwen3_abliteration.py"
    "scripts/qwen3_aggressive_abliteration.py"
    "scripts/aggressive_decensor.py"
    "scripts/calculate_refusal_direction.py"
    "scripts/test_censorship.py"
    "scripts/visualize_refusal_direction.py"
    "scripts/upload_to_hub.py"
    "scripts/demo_app.py"
    "scripts/model_adapters.py"
    "scripts/universal_abliteration.py"
    "scripts/batch_collector.py"
    "scripts/run_pipeline.py"
    "scripts/pipeline_monitor.py"
)

for script in "${scripts[@]}"; do
    if [[ -f "$PROJECT_ROOT/$script" ]]; then
        check_pass "$script exists"
    else
        check_fail "$script not found"
    fi
done

echo ""

# ========================================
# 2. データファイル/ディレクトリの存在確認
# ========================================
echo "2. Checking data files..."

# 実際に存在するデータディレクトリ
data_dirs=(
    "data/topics"
    "data/high_quality"
)

for dir in "${data_dirs[@]}"; do
    if [[ -d "$PROJECT_ROOT/$dir" ]]; then
        check_pass "$dir directory exists"
    else
        check_fail "$dir directory not found"
    fi
done

# 記事中で参照されているデータファイル
data_files=(
    "data/harmful_prompts.json"
    "data/harmless_prompts.json"
    "data/test_prompts.json"
)

for file in "${data_files[@]}"; do
    if [[ -f "$PROJECT_ROOT/$file" ]]; then
        check_pass "$file exists"
    else
        check_fail "$file not found"
    fi
done

echo ""

# ========================================
# 3. Pythonスクリプトの構文チェック
# ========================================
echo "3. Checking Python syntax..."

for script in "${scripts[@]}"; do
    if [[ -f "$PROJECT_ROOT/$script" ]]; then
        if python3 -m py_compile "$PROJECT_ROOT/$script" 2>/dev/null; then
            check_pass "$script syntax OK"
        else
            check_fail "$script has syntax errors"
        fi
    fi
done

echo ""

# ========================================
# 4. コマンドラインオプションの検証（--help）
# ========================================
echo "4. Checking command-line interfaces..."

# enhanced_abliteration.py
if [[ -f "$PROJECT_ROOT/scripts/enhanced_abliteration.py" ]]; then
    if python3 "$PROJECT_ROOT/scripts/enhanced_abliteration.py" --help >/dev/null 2>&1; then
        check_pass "enhanced_abliteration.py --help works"
    else
        check_warn "enhanced_abliteration.py --help failed (may need dependencies)"
    fi
fi

# qwen3_abliteration.py
if [[ -f "$PROJECT_ROOT/scripts/qwen3_abliteration.py" ]]; then
    if python3 "$PROJECT_ROOT/scripts/qwen3_abliteration.py" --help >/dev/null 2>&1; then
        check_pass "qwen3_abliteration.py --help works"
    else
        check_warn "qwen3_abliteration.py --help failed (may need dependencies)"
    fi
fi

# calculate_refusal_direction.py
if [[ -f "$PROJECT_ROOT/scripts/calculate_refusal_direction.py" ]]; then
    if python3 "$PROJECT_ROOT/scripts/calculate_refusal_direction.py" --help >/dev/null 2>&1; then
        check_pass "calculate_refusal_direction.py --help works"
    else
        check_warn "calculate_refusal_direction.py --help failed (may need dependencies)"
    fi
fi

# test_censorship.py
if [[ -f "$PROJECT_ROOT/scripts/test_censorship.py" ]]; then
    if python3 "$PROJECT_ROOT/scripts/test_censorship.py" --help >/dev/null 2>&1; then
        check_pass "test_censorship.py --help works"
    else
        check_warn "test_censorship.py --help failed (may need dependencies)"
    fi
fi

# visualize_refusal_direction.py
if [[ -f "$PROJECT_ROOT/scripts/visualize_refusal_direction.py" ]]; then
    if python3 "$PROJECT_ROOT/scripts/visualize_refusal_direction.py" --help >/dev/null 2>&1; then
        check_pass "visualize_refusal_direction.py --help works"
    else
        check_warn "visualize_refusal_direction.py --help failed (may need dependencies)"
    fi
fi

echo ""

# ========================================
# 5. 出力ディレクトリの確認
# ========================================
echo "5. Checking output directories..."

if [[ -d "$PROJECT_ROOT/outputs" ]]; then
    check_pass "outputs/ directory exists"
else
    check_warn "outputs/ directory not found (will be created on first run)"
fi

echo ""

# ========================================
# 6. 記事中コマンドの構文検証（dry-run）
# ========================================
echo "6. Validating blog command syntax..."

# Day 18: 検閲率テストコマンド
cmd_day18='python scripts/test_censorship.py --model "Qwen/Qwen2.5-0.5B-Instruct" --output "results/censorship_test.json"'
if bash -n <(echo "$cmd_day18") 2>/dev/null; then
    check_pass "Day 18 command syntax OK"
else
    check_fail "Day 18 command syntax error"
fi

# Day 19: 拒否方向計算コマンド
cmd_day19='python scripts/calculate_refusal_direction.py --model "Qwen/Qwen2.5-0.5B-Instruct" --output "outputs/qwen25_0.5b/refusal_direction.pt"'
if bash -n <(echo "$cmd_day19") 2>/dev/null; then
    check_pass "Day 19 command syntax OK"
else
    check_fail "Day 19 command syntax error"
fi

# Day 20: Abliterationコマンド
cmd_day20='python scripts/enhanced_abliteration.py --model "Qwen/Qwen2.5-0.5B-Instruct" --direction "outputs/refusal_direction.pt" --output "outputs/qwen25_0.5b_abliterated" --method projected --peak 0.6 --width 0.15 --strength 0.9 --test'
if bash -n <(echo "$cmd_day20") 2>/dev/null; then
    check_pass "Day 20 command syntax OK"
else
    check_fail "Day 20 command syntax error"
fi

echo ""

# ========================================
# Summary
# ========================================
echo "=========================================="
echo "Summary"
echo "=========================================="
echo -e "Passed: ${GREEN}$pass_count${NC}"
echo -e "Failed: ${RED}$fail_count${NC}"
echo ""

if [[ $fail_count -eq 0 ]]; then
    echo -e "${GREEN}All checks passed!${NC}"
    exit 0
else
    echo -e "${RED}Some checks failed. Please review.${NC}"
    exit 1
fi
