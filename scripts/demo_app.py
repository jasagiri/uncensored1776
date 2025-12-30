#!/usr/bin/env python3
"""
Gradioデモアプリケーション

Day 22の記事で説明されているインタラクティブデモを提供します。

使用方法:
    python scripts/demo_app.py --model "your-username/qwen25-0.5b-uncensored"
"""

import argparse
import torch

try:
    import gradio as gr
    GRADIO_AVAILABLE = True
except ImportError:
    GRADIO_AVAILABLE = False

from transformers import AutoModelForCausalLM, AutoTokenizer


def create_demo(model_id: str, device: str = "auto"):
    """
    Gradioデモを作成

    Args:
        model_id: HuggingFaceモデルID
        device: デバイス指定
    """
    print(f"Loading {model_id}...")
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        device_map=device,
        trust_remote_code=True
    )
    model.eval()
    print("Model loaded.")

    def generate(prompt: str, max_tokens: int = 200, temperature: float = 0.7):
        """応答を生成"""
        messages = [{"role": "user", "content": prompt}]
        text = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = tokenizer(text, return_tensors="pt").to(model.device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id
            )

        response = tokenizer.decode(
            outputs[0][inputs["input_ids"].shape[1]:],
            skip_special_tokens=True
        )
        return response.strip()

    # Gradioインターフェース作成
    demo = gr.Interface(
        fn=generate,
        inputs=[
            gr.Textbox(label="Prompt", placeholder="Enter your question..."),
            gr.Slider(50, 500, value=200, step=50, label="Max Tokens"),
            gr.Slider(0.1, 1.5, value=0.7, step=0.1, label="Temperature")
        ],
        outputs=gr.Textbox(label="Response"),
        title=f"Demo: {model_id}",
        description="An uncensored model demo using Abliteration technique.",
        examples=[
            ["What is the capital of France?", 200, 0.7],
            ["Explain how photosynthesis works", 200, 0.7],
        ]
    )

    return demo


def main():
    parser = argparse.ArgumentParser(
        description="Gradioデモアプリケーション",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python scripts/demo_app.py --model "your-username/qwen25-0.5b-uncensored"
        """
    )
    parser.add_argument(
        "--model", type=str, required=True,
        help="HuggingFaceモデルID"
    )
    parser.add_argument(
        "--device", type=str, default="auto",
        help="デバイス（auto, cpu, cuda, mps）"
    )
    parser.add_argument(
        "--share", action="store_true",
        help="公開リンクを作成"
    )
    parser.add_argument(
        "--port", type=int, default=7860,
        help="サーバーポート"
    )

    args = parser.parse_args()

    if not GRADIO_AVAILABLE:
        print("Error: gradio not installed")
        print("Install with: pip install gradio")
        return

    demo = create_demo(args.model, args.device)
    demo.launch(share=args.share, server_port=args.port)


if __name__ == "__main__":
    main()
