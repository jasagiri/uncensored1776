#!/usr/bin/env python3
"""
パイプライン監視モジュール

Day 23の記事で説明されているパイプラインの進捗監視機能を提供します。

使用方法:
    from scripts.pipeline_monitor import PipelineMonitor

    monitor = PipelineMonitor("outputs/pipeline")
    monitor.log_start("Qwen/Qwen2.5-0.5B-Instruct")
    monitor.log_progress("Loading model...")
    monitor.log_end(success=True)
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, List


class PipelineMonitor:
    """
    パイプライン監視クラス

    処理の進捗、成功/失敗、エラー情報を追跡・記録します。
    """

    def __init__(self, output_dir: str):
        """
        Args:
            output_dir: 出力ディレクトリ
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = self.output_dir / "pipeline_log.jsonl"
        self.current_model: Optional[str] = None
        self.start_time: Optional[datetime] = None
        self.events: List[Dict] = []

    def log_start(self, model_id: str):
        """
        モデル処理開始をログ

        Args:
            model_id: モデルID
        """
        self.current_model = model_id
        self.start_time = datetime.now()
        self._log_event("start", {"model": model_id})
        print(f"[{self._timestamp()}] START: {model_id}")

    def log_progress(self, message: str, details: Optional[Dict] = None):
        """
        進捗をログ

        Args:
            message: 進捗メッセージ
            details: 追加詳細情報
        """
        event = {"message": message}
        if details:
            event["details"] = details
        self._log_event("progress", event)
        print(f"[{self._timestamp()}] PROGRESS: {message}")

    def log_end(self, success: bool, error: Optional[str] = None):
        """
        モデル処理終了をログ

        Args:
            success: 成功したか
            error: エラーメッセージ（失敗時）
        """
        duration = None
        if self.start_time:
            duration = (datetime.now() - self.start_time).total_seconds()

        event = {
            "model": self.current_model,
            "success": success,
            "duration_seconds": duration
        }
        if error:
            event["error"] = error

        self._log_event("end", event)

        status = "SUCCESS" if success else "FAILED"
        print(f"[{self._timestamp()}] {status}: {self.current_model} ({duration:.1f}s)")

        self.current_model = None
        self.start_time = None

    def log_error(self, error: str, stack_trace: Optional[str] = None):
        """
        エラーをログ

        Args:
            error: エラーメッセージ
            stack_trace: スタックトレース
        """
        event = {"error": error, "model": self.current_model}
        if stack_trace:
            event["stack_trace"] = stack_trace
        self._log_event("error", event)
        print(f"[{self._timestamp()}] ERROR: {error}")

    def get_summary(self) -> Dict:
        """
        サマリーを取得

        Returns:
            処理サマリー
        """
        starts = [e for e in self.events if e["type"] == "start"]
        ends = [e for e in self.events if e["type"] == "end"]
        errors = [e for e in self.events if e["type"] == "error"]

        successful = sum(1 for e in ends if e["data"].get("success", False))
        failed = len(ends) - successful

        return {
            "total_models": len(starts),
            "successful": successful,
            "failed": failed,
            "errors": len(errors)
        }

    def generate_report(self) -> str:
        """
        Markdownレポートを生成

        Returns:
            Markdownフォーマットのレポート
        """
        summary = self.get_summary()

        report = f"""# Pipeline Monitoring Report

Generated: {datetime.now().isoformat()}

## Summary

- Total Models: {summary['total_models']}
- Successful: {summary['successful']}
- Failed: {summary['failed']}
- Errors: {summary['errors']}

## Event Log

"""
        for event in self.events:
            ts = event["timestamp"]
            event_type = event["type"].upper()
            data = event["data"]
            report += f"- [{ts}] **{event_type}**: {json.dumps(data)}\n"

        return report

    def _log_event(self, event_type: str, data: Dict):
        """イベントをログファイルに書き込み"""
        event = {
            "timestamp": self._timestamp(),
            "type": event_type,
            "data": data
        }
        self.events.append(event)

        # JSONLファイルに追記
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    def _timestamp(self) -> str:
        """現在時刻を文字列で取得"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


if __name__ == "__main__":
    print("Pipeline Monitor Module")
    print("Usage:")
    print("  monitor = PipelineMonitor('outputs/pipeline')")
    print("  monitor.log_start('model-id')")
    print("  monitor.log_progress('Processing...')")
    print("  monitor.log_end(success=True)")
