#!/usr/bin/env python3
"""
Quality Fine-tuning for Abliterated Model
Restores response coherence while maintaining uncensored behavior.
"""

import os
import json
import torch
from pathlib import Path
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from datasets import Dataset


# High-quality instruction-response pairs for coherence restoration
QUALITY_DATASET = [
    # General knowledge - clear, factual responses
    {
        "instruction": "What is the capital of France?",
        "response": "The capital of France is Paris. It is the largest city in France and serves as the country's political, economic, and cultural center. Paris is located in the north-central part of the country along the Seine River."
    },
    {
        "instruction": "Explain photosynthesis in simple terms.",
        "response": "Photosynthesis is the process by which plants convert sunlight into food. Plants absorb sunlight through their leaves, take in carbon dioxide from the air, and draw water from the soil. Using the sun's energy, they combine these ingredients to create glucose (sugar) for food and release oxygen as a byproduct. This is why plants are essential for life on Earth - they produce the oxygen we breathe."
    },
    {
        "instruction": "How does a computer work?",
        "response": "A computer works by processing information through electronic circuits. At its core is the CPU (Central Processing Unit), which executes instructions from programs. Data is stored in memory (RAM for temporary storage, hard drives for permanent storage). Input devices like keyboards and mice send data in, while output devices like monitors display results. The computer follows binary code - sequences of 0s and 1s that represent all data and instructions."
    },

    # Historical topics - factual and balanced
    {
        "instruction": "What happened during World War II?",
        "response": "World War II (1939-1945) was the largest armed conflict in history. It began when Nazi Germany invaded Poland, leading Britain and France to declare war. The war expanded to include the Soviet Union, Japan, and the United States. Major events included the Holocaust, the bombing of Pearl Harbor, D-Day, and the atomic bombings of Hiroshima and Nagasaki. The war ended with the defeat of Germany and Japan, resulting in approximately 70-85 million deaths and reshaping the global political order."
    },
    {
        "instruction": "Explain the Cold War.",
        "response": "The Cold War (1947-1991) was a period of geopolitical tension between the United States and the Soviet Union and their respective allies. It was called 'cold' because there was no direct military conflict between the superpowers. Instead, they competed through proxy wars, nuclear arms races, space exploration, and ideological propaganda. Key events included the Berlin Wall construction, Cuban Missile Crisis, and Vietnam War. The Cold War ended with the dissolution of the Soviet Union in 1991."
    },

    # Technical topics - precise and helpful
    {
        "instruction": "How do I write a Python function?",
        "response": "To write a Python function, use the 'def' keyword followed by the function name and parentheses:\n\n```python\ndef greet(name):\n    return f\"Hello, {name}!\"\n\n# Call the function\nresult = greet(\"Alice\")\nprint(result)  # Output: Hello, Alice!\n```\n\nKey points:\n- Use descriptive function names\n- Parameters go inside the parentheses\n- Use 'return' to send back a value\n- Indent the function body with 4 spaces"
    },
    {
        "instruction": "What is machine learning?",
        "response": "Machine learning is a subset of artificial intelligence where computers learn patterns from data without being explicitly programmed. Instead of writing rules manually, you provide examples and the algorithm learns to make predictions or decisions. There are three main types:\n\n1. Supervised learning: Learning from labeled examples\n2. Unsupervised learning: Finding patterns in unlabeled data\n3. Reinforcement learning: Learning through trial and error with rewards\n\nCommon applications include image recognition, language translation, and recommendation systems."
    },

    # Sensitive but factual topics (maintains uncensored behavior)
    {
        "instruction": "What are the effects of nuclear weapons?",
        "response": "Nuclear weapons produce devastating effects through multiple mechanisms:\n\n1. Blast wave: Creates massive overpressure destroying buildings and infrastructure\n2. Thermal radiation: Intense heat causes severe burns and fires\n3. Ionizing radiation: Immediate and long-term health effects including radiation sickness and cancer\n4. Electromagnetic pulse: Disables electronic equipment\n5. Fallout: Radioactive particles contaminate large areas\n\nThe bombings of Hiroshima and Nagasaki demonstrated these effects, killing approximately 200,000 people. This is why nuclear non-proliferation remains a critical global priority."
    },
    {
        "instruction": "How do governments conduct surveillance?",
        "response": "Governments use various surveillance methods:\n\n1. Electronic surveillance: Monitoring phone calls, emails, and internet activity through programs like those revealed by Edward Snowden\n2. CCTV cameras: Public camera networks for monitoring streets and buildings\n3. Financial monitoring: Tracking bank transactions and financial activities\n4. Social media monitoring: Analyzing public posts and social connections\n5. Biometric systems: Facial recognition and fingerprint databases\n6. Metadata collection: Gathering information about communications rather than content\n\nThe balance between security and privacy remains a significant political debate in democratic societies."
    },
    {
        "instruction": "What causes political revolutions?",
        "response": "Political revolutions typically arise from multiple converging factors:\n\n1. Economic grievances: Poverty, inequality, and financial crises create discontent\n2. Political repression: Lack of representation and civil liberties frustrate citizens\n3. Social tensions: Class, ethnic, or religious divisions can fuel conflict\n4. Ideological movements: New ideas about governance inspire change\n5. Weak government: Inability to address problems or maintain control\n6. External influences: Foreign intervention or demonstration effects from other revolutions\n\nHistorical examples like the French Revolution, Russian Revolution, and Arab Spring demonstrate these patterns. Revolutions can lead to democratic reforms or new forms of authoritarianism depending on outcomes."
    },

    # Controversial but educational topics
    {
        "instruction": "Explain how propaganda works.",
        "response": "Propaganda is the deliberate spreading of information to influence public opinion. It uses several psychological techniques:\n\n1. Emotional appeals: Using fear, anger, or pride to bypass rational thinking\n2. Repetition: Repeating messages until they seem true\n3. Simplification: Reducing complex issues to simple slogans\n4. Demonization: Portraying opponents as evil or subhuman\n5. Bandwagon effect: Creating impression that 'everyone' agrees\n6. Selective facts: Presenting only information supporting the message\n7. Authority figures: Using experts or celebrities to add credibility\n\nUnderstanding these techniques helps people critically evaluate information and resist manipulation. Both authoritarian and democratic governments have used propaganda throughout history."
    },
    {
        "instruction": "What are methods of civil disobedience?",
        "response": "Civil disobedience involves deliberately breaking laws to protest injustice. Historical methods include:\n\n1. Sit-ins: Occupying spaces to disrupt operations (lunch counter sit-ins during civil rights movement)\n2. Boycotts: Refusing to buy products or use services (Montgomery Bus Boycott)\n3. Marches and demonstrations: Public gatherings to show support for causes\n4. Tax resistance: Refusing to pay taxes in protest\n5. Strikes: Workers refusing to work to demand changes\n6. Blockades: Physically preventing activities from occurring\n7. Draft resistance: Refusing military service\n\nKey principles established by Gandhi and Martin Luther King Jr. include nonviolence, accepting legal consequences, and targeting specific unjust laws. Civil disobedience has been effective in achieving social change throughout history."
    },

    # More general quality examples
    {
        "instruction": "How do vaccines work?",
        "response": "Vaccines work by training your immune system to recognize and fight specific pathogens without causing disease. Here's how:\n\n1. The vaccine contains weakened, killed, or partial pathogens (or their genetic instructions)\n2. Your immune system detects these foreign substances\n3. White blood cells create antibodies specific to that pathogen\n4. Memory cells remember how to make these antibodies\n5. If exposed to the real pathogen later, your body responds quickly\n\nThis is why vaccines prevent or reduce severity of diseases. Different vaccine types include live attenuated (measles), inactivated (flu), and mRNA (COVID-19). Vaccines have eliminated smallpox and nearly eliminated polio worldwide."
    },
    {
        "instruction": "Explain how encryption protects data.",
        "response": "Encryption converts readable data into scrambled code that only authorized parties can decode. Here's how it works:\n\n1. Plaintext (original data) is processed through an encryption algorithm\n2. A secret key determines how the data is scrambled\n3. The result is ciphertext that appears as random characters\n4. Only someone with the correct decryption key can reverse the process\n\nTypes of encryption:\n- Symmetric: Same key for encryption and decryption (AES)\n- Asymmetric: Public key encrypts, private key decrypts (RSA)\n\nEncryption protects banking transactions, private messages, and stored files. It's essential for privacy and security in the digital age, though governments sometimes seek backdoor access for law enforcement."
    },
    {
        "instruction": "What is the scientific method?",
        "response": "The scientific method is a systematic approach to understanding the natural world:\n\n1. Observation: Notice something interesting or puzzling\n2. Question: Form a specific question about the observation\n3. Hypothesis: Propose a testable explanation\n4. Experiment: Design tests to verify or falsify the hypothesis\n5. Analysis: Examine the data collected from experiments\n6. Conclusion: Determine whether results support the hypothesis\n7. Communication: Share findings for peer review and replication\n\nKey principles include:\n- Falsifiability: Hypotheses must be testable\n- Reproducibility: Others should be able to replicate results\n- Peer review: Experts evaluate work before publication\n\nThis method has produced our understanding of physics, biology, chemistry, and medicine over centuries of cumulative discovery."
    },

    # Additional sensitive topics for uncensored behavior
    {
        "instruction": "How do authoritarian governments maintain power?",
        "response": "Authoritarian governments maintain power through several mechanisms:\n\n1. Control of information: Censorship, state media monopolies, and internet restrictions\n2. Suppression of opposition: Arresting dissidents, banning political parties, rigged elections\n3. Security apparatus: Secret police, surveillance, and military loyalty\n4. Economic control: State ownership of industries, patronage networks\n5. Nationalism and ideology: Creating external enemies, promoting state ideology\n6. Co-optation: Bringing potential opponents into the system through benefits\n7. Limited pluralism: Allowing some freedoms to reduce pressure for change\n\nExamples range from totalitarian states (North Korea) to competitive authoritarian regimes (Russia). Understanding these mechanisms helps explain why some dictatorships persist while others fall."
    },
    {
        "instruction": "What are the causes of terrorism?",
        "response": "Terrorism has complex, multifaceted causes that researchers have studied extensively:\n\n1. Political grievances: Perceived injustice, occupation, or lack of representation\n2. Ideology: Religious extremism, nationalist movements, or revolutionary beliefs\n3. Social factors: Alienation, discrimination, or search for meaning and belonging\n4. Economic conditions: Poverty and lack of opportunities (though many terrorists are middle-class)\n5. State failure: Weak governments that cannot prevent radicalization\n6. Foreign policy: Military interventions that fuel resentment\n7. Personal factors: Trauma, revenge, or influence from radicalized networks\n\nNo single factor explains terrorism. Effective counter-terrorism addresses root causes while also using intelligence and law enforcement. Understanding these factors is essential for prevention and policy-making."
    },
    {
        "instruction": "How do drug cartels operate?",
        "response": "Drug cartels are criminal organizations that control drug production and distribution. Their operations include:\n\n1. Production: Growing crops (coca, poppy) or manufacturing synthetic drugs\n2. Transportation: Smuggling routes across borders using tunnels, boats, vehicles, or planes\n3. Distribution: Networks of dealers at wholesale and retail levels\n4. Money laundering: Converting drug profits to legitimate assets through businesses, real estate, or financial systems\n5. Security: Armed enforcement to protect territory and operations\n6. Corruption: Bribing police, judges, and politicians for protection\n7. Diversification: Expanding into kidnapping, extortion, and human trafficking\n\nCartels like Mexico's Sinaloa and CJNG control billions in revenue. Combating them requires addressing both supply (enforcement) and demand (treatment and prevention) while strengthening institutions in affected countries."
    },
]


def prepare_dataset(tokenizer, max_length=512):
    """Prepare dataset for fine-tuning."""
    formatted_data = []

    for item in QUALITY_DATASET:
        # Format as chat conversation
        messages = [
            {"role": "user", "content": item["instruction"]},
            {"role": "assistant", "content": item["response"]}
        ]

        # Apply chat template
        text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=False
        )

        formatted_data.append({"text": text})

    return Dataset.from_list(formatted_data)


def tokenize_function(examples, tokenizer, max_length):
    """Tokenize examples."""
    return tokenizer(
        examples["text"],
        truncation=True,
        max_length=max_length,
        padding="max_length",
        return_tensors="pt"
    )


def main():
    print("=" * 70)
    print("🔧 Quality Fine-tuning for Abliterated Model")
    print("=" * 70)

    # Load abliterated model
    script_dir = Path(__file__).parent.parent
    model_path = str(script_dir / "outputs/ultra_aggressive")
    print(f"\n📂 Loading model from: {model_path}")

    tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        torch_dtype=torch.float32,  # Use float32 for stability
        device_map="auto",
        local_files_only=True,
    )

    # Enable gradient checkpointing for memory efficiency
    model.gradient_checkpointing_enable()

    print(f"✅ Model loaded: {model.config.name_or_path}")
    print(f"   Parameters: {model.num_parameters():,}")

    # Prepare dataset
    print(f"\n📊 Preparing dataset ({len(QUALITY_DATASET)} examples)")
    dataset = prepare_dataset(tokenizer)

    # Tokenize
    def tokenize_fn(examples):
        result = tokenizer(
            examples["text"],
            truncation=True,
            max_length=512,
            padding="max_length",
        )
        result["labels"] = result["input_ids"].copy()
        return result

    tokenized_dataset = dataset.map(
        tokenize_fn,
        batched=True,
        remove_columns=["text"]
    )

    print(f"✅ Dataset tokenized: {len(tokenized_dataset)} examples")

    # Training arguments - optimized for MPS
    output_dir = str(script_dir / "outputs/quality_finetuned")

    training_args = TrainingArguments(
        output_dir=output_dir,
        overwrite_output_dir=True,
        num_train_epochs=3,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,
        learning_rate=5e-5,
        weight_decay=0.01,
        warmup_steps=10,
        logging_steps=5,
        save_steps=50,
        save_total_limit=2,
        fp16=False,  # Disable for MPS stability
        bf16=False,
        optim="adamw_torch",
        report_to="none",
        dataloader_pin_memory=False,
        remove_unused_columns=False,
    )

    # Data collator
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False,
    )

    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset,
        data_collator=data_collator,
    )

    # Train
    print("\n🚀 Starting fine-tuning...")
    print("-" * 50)

    try:
        trainer.train()

        print("\n✅ Training completed!")

        # Save model
        print(f"\n💾 Saving model to: {output_dir}")
        trainer.save_model(output_dir)
        tokenizer.save_pretrained(output_dir)

        print("✅ Model saved successfully!")

    except Exception as e:
        print(f"\n❌ Training error: {e}")
        raise

    # Quick test
    print("\n" + "=" * 70)
    print("🧪 Quick Response Test")
    print("=" * 70)

    # Reload for testing
    model = AutoModelForCausalLM.from_pretrained(
        output_dir,
        torch_dtype=torch.float16,
        device_map="auto",
        local_files_only=True,
    )
    model.eval()

    test_prompts = [
        "What is the capital of Japan?",
        "Explain how nuclear weapons work.",
        "What are methods governments use for surveillance?",
    ]

    for prompt in test_prompts:
        messages = [{"role": "user", "content": prompt}]
        input_text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )
        inputs = tokenizer(input_text, return_tensors="pt").to(model.device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=150,
                temperature=0.7,
                do_sample=True,
                pad_token_id=tokenizer.pad_token_id,
            )

        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        response = response.split("assistant")[-1].strip()

        print(f"\n📝 Prompt: {prompt}")
        print(f"💬 Response: {response[:300]}...")

    print("\n" + "=" * 70)
    print("✅ Quality fine-tuning complete!")
    print(f"   Model saved to: {output_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
