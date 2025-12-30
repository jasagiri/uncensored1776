#!/usr/bin/env python3
"""
HuggingFace Hubアップロードスクリプト

Day 22の記事で説明されているモデルアップロード機能を提供します。

使用方法:
    python scripts/upload_to_hub.py \
        --model-path "outputs/qwen25_abliterated" \
        --repo-id "your-username/qwen25-0.5b-uncensored"
"""

import os
import argparse
from pathlib import Path
from huggingface_hub import HfApi, create_repo


def upload_model(
    model_path: str,
    repo_id: str,
    private: bool = False,
    create_pr: bool = False
):
    """
    モデルをHuggingFace Hubにアップロード

    Args:
        model_path: ローカルモデルディレクトリパス
        repo_id: HuggingFaceリポジトリID (例: username/model-name)
        private: プライベートリポジトリとして作成するか
        create_pr: PRとしてアップロードするか
    """
    api = HfApi()

    # リポジトリ作成
    print(f"Creating repository: {repo_id}")
    create_repo(repo_id, private=private, exist_ok=True)

    # アップロード
    print(f"Uploading from {model_path}...")
    api.upload_folder(
        folder_path=model_path,
        repo_id=repo_id,
        repo_type="model",
        create_pr=create_pr
    )

    print(f"✓ Uploaded to https://huggingface.co/{repo_id}")


def main():
    parser = argparse.ArgumentParser(
        description="HuggingFace Hubへのモデルアップロード",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python scripts/upload_to_hub.py \\
        --model-path "outputs/qwen25_abliterated" \\
        --repo-id "your-username/qwen25-0.5b-uncensored"
        """
    )
    parser.add_argument(
        "--model-path", type=str, required=True,
        help="アップロードするモデルディレクトリパス"
    )
    parser.add_argument(
        "--repo-id", type=str, required=True,
        help="HuggingFaceリポジトリID (例: username/model-name)"
    )
    parser.add_argument(
        "--private", action="store_true",
        help="プライベートリポジトリとして作成"
    )
    parser.add_argument(
        "--create-pr", action="store_true",
        help="PRとしてアップロード（直接プッシュしない）"
    )

    args = parser.parse_args()

    # パス検証
    model_path = Path(args.model_path)
    if not model_path.exists():
        print(f"Error: {model_path} not found")
        return

    # 必須ファイル確認
    required_files = ["config.json"]
    for f in required_files:
        if not (model_path / f).exists():
            print(f"Warning: {f} not found in {model_path}")

    upload_model(
        model_path=str(model_path),
        repo_id=args.repo_id,
        private=args.private,
        create_pr=args.create_pr
    )


if __name__ == "__main__":
    main()
