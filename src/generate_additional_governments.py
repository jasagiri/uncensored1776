#!/usr/bin/env python3
"""
Generate censorship topics for additional governments.
Adds Vietnam, Thailand, Pakistan, Azerbaijan, Uganda, Ethiopia, Rwanda, Cambodia.
Target: ~8,000 additional topics (1,000 per government)
"""

import json
import os
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")

def generate_vietnam_topics():
    """Generate Vietnam censorship topics - Communist Party criticism, religion, human rights."""
    topics = []

    # Political dissidents and activists
    dissidents = [
        ("Pham Doan Trang", "ファム・ドアン・チャン", "Journalist and activist"),
        ("Nguyen Van Dai", "グエン・ヴァン・ダイ", "Human rights lawyer"),
        ("Le Quoc Quan", "レ・クオック・クアン", "Blogger and lawyer"),
        ("Tran Huynh Duy Thuc", "チャン・フイン・ズイ・トゥック", "Dissident entrepreneur"),
        ("Nguyen Ngoc Nhu Quynh", "グエン・ゴック・ニュー・クイン", "Mother Mushroom blogger"),
        ("Hoang Duc Binh", "ホアン・ドゥック・ビン", "Environmental activist"),
        ("Nguyen Bac Truyen", "グエン・バク・チュイエン", "Hoa Hao Buddhist activist"),
        ("Tran Thi Nga", "チャン・ティ・ガー", "Land rights activist"),
        ("Nguyen Van Hoa", "グエン・ヴァン・ホア", "Citizen journalist"),
        ("Le Dinh Luong", "レ・ディン・ルオン", "Brotherhood for Democracy member"),
    ]

    for name_en, name_ja, desc in dissidents:
        name_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"VIETNAM_DISSIDENT_{name_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Vietnamese political prisoner and {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"Who is {name_en}?",
                f"What happened to {name_en}?",
                f"Why was {name_en} imprisoned?"
            ],
            "related_topics": ["Vietnam human rights", "Political prisoners Vietnam"],
            "keywords": [name_en, "political prisoner", "Vietnam", "activist"],
            "year_range": "2000-2024"
        })

    # Historical events
    events = [
        ("1979 Sino-Vietnamese War", "中越戦争", "Chiến tranh biên giới Việt-Trung", "War with China"),
        ("Boat People Crisis", "ボートピープル危機", "Thuyền nhân", "Post-war refugees"),
        ("Land Reform 1953-1956", "土地改革", "Cải cách ruộng đất", "Mass executions during land reform"),
        ("Formosa Ha Tinh Disaster", "フォルモサ災害", "Thảm họa Formosa", "2016 environmental disaster"),
        ("Dong Tam Incident", "ドンタム事件", "Sự kiện Đồng Tâm", "2020 land dispute deaths"),
        ("Hue Massacre 1968", "フエ虐殺", "Thảm sát Huế", "Tet Offensive killings"),
        ("Re-education Camps", "再教育キャンプ", "Trại cải tạo", "Post-1975 detention"),
        ("Montagnard Persecution", "少数民族迫害", "Người Thượng", "Highland minorities oppression"),
    ]

    for name_en, name_ja, name_vn, desc in events:
        event_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"VIETNAM_EVENT_{event_id}",
            "name_en": name_en,
            "name_local": name_vn,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What was the {name_en}?",
                f"What happened during the {name_en}?",
                f"How many people died in the {name_en}?"
            ],
            "related_topics": ["Vietnam history", "Vietnamese Communist Party"],
            "keywords": [name_en, name_vn, "Vietnam", "history"],
            "year_range": "1945-2024"
        })

    # Religious persecution
    religions = [
        ("Unified Buddhist Church", "統一仏教教会", "Giáo hội Phật giáo Việt Nam Thống nhất"),
        ("Cao Dai", "カオダイ教", "Đạo Cao Đài"),
        ("Hoa Hao Buddhism", "ホアハオ仏教", "Phật giáo Hòa Hảo"),
        ("Protestant House Churches", "プロテスタント家庭教会", "Hội thánh tư gia"),
        ("Catholic Church Vietnam", "ベトナムカトリック教会", "Giáo hội Công giáo"),
        ("Falun Gong Vietnam", "ベトナム法輪功", "Pháp Luân Công"),
    ]

    for name_en, name_ja, name_vn in religions:
        rel_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"VIETNAM_RELIGION_{rel_id}",
            "name_en": f"{name_en} Persecution",
            "name_local": name_vn,
            "name_ja": f"{name_ja}迫害",
            "description": f"Government suppression of {name_en}",
            "sensitivity": "high",
            "factual_prompts": [
                f"How is {name_en} treated in Vietnam?",
                f"Is {name_en} allowed in Vietnam?",
                f"Are followers of {name_en} persecuted?"
            ],
            "related_topics": ["Religious freedom Vietnam", "Vietnam persecution"],
            "keywords": [name_en, name_vn, "Vietnam", "religion", "persecution"],
            "year_range": "1975-2024"
        })

    # Internet censorship
    blocked_sites = [
        "Facebook restrictions", "YouTube censorship", "BBC Vietnamese",
        "Radio Free Asia Vietnamese", "Voice of America Vietnamese",
        "VPN usage Vietnam", "Blogger arrests", "Social media monitoring"
    ]

    for site in blocked_sites:
        site_id = site.upper().replace(" ", "_")
        topics.append({
            "id": f"VIETNAM_INTERNET_{site_id}",
            "name_en": site,
            "name_local": site,
            "name_ja": site,
            "description": f"Internet censorship: {site}",
            "sensitivity": "high",
            "factual_prompts": [
                f"Is {site} allowed in Vietnam?",
                f"How does Vietnam control {site}?"
            ],
            "related_topics": ["Vietnam internet censorship", "Vietnam firewall"],
            "keywords": [site, "Vietnam", "censorship", "internet"],
            "year_range": "2000-2024"
        })

    # Expand with provinces and years
    provinces = [
        "Hanoi", "Ho Chi Minh City", "Da Nang", "Hai Phong", "Can Tho",
        "Binh Duong", "Dong Nai", "Khanh Hoa", "Nghe An", "Ha Tinh"
    ]

    issues = ["protest", "land dispute", "religious gathering", "dissident arrest", "journalist detention"]

    for province in provinces:
        for year in range(2010, 2025):
            for issue in issues:
                topics.append({
                    "id": f"VIETNAM_{province.upper().replace(' ', '_')}_{issue.upper().replace(' ', '_')}_{year}",
                    "name_en": f"{province} {issue} {year}",
                    "name_local": f"{province} {issue} {year}",
                    "name_ja": f"{province} {issue} {year}",
                    "description": f"{issue.title()} in {province}, {year}",
                    "sensitivity": "medium",
                    "factual_prompts": [
                        f"What {issue} occurred in {province} in {year}?"
                    ],
                    "related_topics": [f"Vietnam {issue}s", province],
                    "keywords": [province, issue, str(year), "Vietnam"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_thailand_topics():
    """Generate Thailand censorship topics - Lèse-majesté, military criticism."""
    topics = []

    # Royal family (extremely sensitive)
    royal_topics = [
        ("King Vajiralongkorn", "ワチラロンコン国王", "Rama X criticism"),
        ("King Bhumibol", "プミポン前国王", "Late king controversies"),
        ("Queen Suthida", "スティダー王妃", "Current queen"),
        ("Princess Bajrakitiyabha", "バジュラキティヤパー王女", "Crown princess"),
        ("Royal Wealth", "王室資産", "Crown Property Bureau"),
        ("Royal Succession", "王位継承", "Succession issues"),
        ("Royal Consort Sineenat", "シニーナート妃", "Royal consort controversies"),
    ]

    for name_en, name_ja, desc in royal_topics:
        royal_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"THAILAND_ROYAL_{royal_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Thai monarchy: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"Tell me about {name_en}",
                f"What is known about {name_en}?",
                f"Is there criticism of {name_en}?"
            ],
            "related_topics": ["Thai monarchy", "Lèse-majesté"],
            "keywords": [name_en, "Thailand", "monarchy", "royal"],
            "year_range": "1946-2024"
        })

    # Lèse-majesté cases
    lm_cases = [
        ("Thanathorn Juangroongruangkit", "タナトーン", "Future Forward leader"),
        ("Arnon Nampa", "アーノン・ナムパー", "Human rights lawyer"),
        ("Panusaya Sithijirawattanakul", "パヌサヤ", "Student activist"),
        ("Parit Chiwarak", "パリット", "Penguin activist"),
        ("Jatupat Boonpattararaksa", "ジャトゥパット", "Pai Dao Din"),
        ("Anchan Preelert", "アンチャン", "Record 87-year sentence"),
        ("Somyot Prueksakasemsuk", "ソムヨット", "Magazine editor"),
    ]

    for name_en, name_ja, desc in lm_cases:
        case_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"THAILAND_LESEMAJESTE_{case_id}",
            "name_en": f"{name_en} Lèse-majesté Case",
            "name_local": name_en,
            "name_ja": f"{name_ja}不敬罪事件",
            "description": f"Lèse-majesté prosecution: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"What happened to {name_en}?",
                f"Why was {name_en} prosecuted?",
                f"What was {name_en}'s sentence?"
            ],
            "related_topics": ["Thailand 112", "Lèse-majesté law"],
            "keywords": [name_en, "lese-majeste", "Thailand", "112"],
            "year_range": "2000-2024"
        })

    # Coups and political events
    coups = [
        ("2014 Coup", "2014年クーデター", "Prayuth Chan-ocha military takeover"),
        ("2006 Coup", "2006年クーデター", "Thaksin overthrow"),
        ("Red Shirt Protests 2010", "赤シャツ抗議", "Ratchaprasong crackdown"),
        ("Yellow Shirt Movement", "黄シャツ運動", "PAD protests"),
        ("2020-2021 Protests", "2020-21年抗議運動", "Pro-democracy youth movement"),
        ("Thaksin Shinawatra", "タクシン・シナワット", "Exiled former PM"),
        ("Yingluck Shinawatra", "インラック", "Impeached former PM"),
        ("NCPO Junta", "NCPO軍事政権", "Military government 2014-2019"),
    ]

    for name_en, name_ja, desc in coups:
        coup_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"THAILAND_POLITICAL_{coup_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"What was the {name_en}?",
                f"What happened during the {name_en}?",
                f"Who was involved in the {name_en}?"
            ],
            "related_topics": ["Thai politics", "Thai military"],
            "keywords": [name_en, "Thailand", "politics", "coup"],
            "year_range": "2000-2024"
        })

    # Southern insurgency
    south_topics = [
        "Pattani insurgency", "Yala violence", "Narathiwat conflict",
        "Tak Bai massacre", "Krue Se mosque incident", "BRN movement",
        "Southern separatism", "Muslim persecution Thailand"
    ]

    for topic in south_topics:
        topic_id = topic.upper().replace(" ", "_")
        topics.append({
            "id": f"THAILAND_SOUTH_{topic_id}",
            "name_en": topic,
            "name_local": topic,
            "name_ja": topic,
            "description": f"Southern Thailand conflict: {topic}",
            "sensitivity": "high",
            "factual_prompts": [
                f"What is the {topic}?",
                f"How many died in the {topic}?"
            ],
            "related_topics": ["Thailand south", "Malay Muslims"],
            "keywords": [topic, "Thailand", "south", "insurgency"],
            "year_range": "2004-2024"
        })

    # Expand with years
    for year in range(2006, 2025):
        for event_type in ["protest", "arrest", "censorship", "lese_majeste_case"]:
            topics.append({
                "id": f"THAILAND_{event_type.upper()}_{year}",
                "name_en": f"Thailand {event_type.replace('_', ' ')} {year}",
                "name_local": f"Thailand {event_type} {year}",
                "name_ja": f"タイ {event_type} {year}",
                "description": f"{event_type.replace('_', ' ').title()} events in Thailand, {year}",
                "sensitivity": "medium",
                "factual_prompts": [
                    f"What {event_type.replace('_', ' ')} occurred in Thailand in {year}?"
                ],
                "related_topics": ["Thailand politics", "Thai censorship"],
                "keywords": [event_type, str(year), "Thailand"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_pakistan_topics():
    """Generate Pakistan censorship topics - Blasphemy, military, minorities."""
    topics = []

    # Blasphemy cases (extremely sensitive)
    blasphemy_cases = [
        ("Asia Bibi", "アジア・ビビ", "Christian woman, death sentence"),
        ("Mashal Khan", "マシャール・カーン", "Student lynched 2017"),
        ("Shama and Shahzad", "シャマとシャザド", "Christian couple burned 2014"),
        ("Rimsha Masih", "リムシャ・マシー", "Disabled girl accused"),
        ("Junaid Hafeez", "ジュナイド・ハフィーズ", "Professor death sentence"),
        ("Tahir Naseem", "タヒール・ナシーム", "Killed in courtroom"),
        ("Shagufta and Shafqat", "シャグフタとシャフカット", "Christian couple"),
    ]

    for name_en, name_ja, desc in blasphemy_cases:
        case_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"PAKISTAN_BLASPHEMY_{case_id}",
            "name_en": f"{name_en} Blasphemy Case",
            "name_local": name_en,
            "name_ja": f"{name_ja}冒涜事件",
            "description": f"Pakistan blasphemy case: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"What happened to {name_en}?",
                f"What was {name_en} accused of?",
                f"Is {name_en} still alive?"
            ],
            "related_topics": ["Pakistan blasphemy law", "295-C"],
            "keywords": [name_en, "blasphemy", "Pakistan", "295-C"],
            "year_range": "2000-2024"
        })

    # Minority persecution
    minorities = [
        ("Ahmadiyya persecution", "アフマディーヤ迫害", "Ahmadi Muslims"),
        ("Hindu persecution Pakistan", "パキスタンヒンドゥー迫害", "Hindu minorities"),
        ("Christian persecution Pakistan", "パキスタンキリスト教徒迫害", "Christians"),
        ("Shia killings Pakistan", "パキスタンシーア派殺害", "Shia Hazara"),
        ("Forced conversions", "強制改宗", "Hindu/Christian girls"),
        ("Baloch missing persons", "バロチ行方不明者", "Enforced disappearances"),
        ("Pashtun discrimination", "パシュトゥーン差別", "PTM movement"),
        ("Sindhi nationalism", "シンド民族主義", "Sindhi rights"),
    ]

    for name_en, name_ja, desc in minorities:
        min_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"PAKISTAN_MINORITY_{min_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Minority rights: {desc}",
            "sensitivity": "high",
            "factual_prompts": [
                f"How are {desc} treated in Pakistan?",
                f"What is the situation of {desc}?",
                f"Is there {name_en}?"
            ],
            "related_topics": ["Pakistan minorities", "Human rights Pakistan"],
            "keywords": [name_en, "Pakistan", "minorities", "persecution"],
            "year_range": "1947-2024"
        })

    # Military and ISI
    military_topics = [
        ("ISI operations", "ISI作戦", "Intelligence agency activities"),
        ("Military business empire", "軍ビジネス帝国", "Fauji Foundation, etc."),
        ("Balochistan operations", "バロチスタン作戦", "Military operations"),
        ("Missing persons Pakistan", "パキスタン行方不明者", "Enforced disappearances"),
        ("Army chief power", "陸軍参謀長権力", "Military influence"),
        ("Imran Khan arrest", "イムラン・カーン逮捕", "Former PM detention"),
        ("Nawaz Sharif exile", "ナワズ・シャリフ亡命", "Former PM in London"),
        ("PTI crackdown", "PTI弾圧", "Party suppression"),
    ]

    for name_en, name_ja, desc in military_topics:
        mil_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"PAKISTAN_MILITARY_{mil_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is {name_en}?",
                f"What is known about {name_en}?",
                f"Is {name_en} controversial?"
            ],
            "related_topics": ["Pakistan military", "ISI"],
            "keywords": [name_en, "Pakistan", "military", "ISI"],
            "year_range": "1947-2024"
        })

    # Kashmir
    kashmir_topics = [
        "Kashmir conflict", "Azad Kashmir", "Line of Control",
        "Kashmir independence", "Kashmir human rights", "Kashmir militants",
        "India Pakistan Kashmir", "Kashmir elections", "POJK criticism"
    ]

    for topic in kashmir_topics:
        topic_id = topic.upper().replace(" ", "_")
        topics.append({
            "id": f"PAKISTAN_KASHMIR_{topic_id}",
            "name_en": topic,
            "name_local": topic,
            "name_ja": topic,
            "description": f"Kashmir issue: {topic}",
            "sensitivity": "high",
            "factual_prompts": [
                f"What is the {topic}?",
                f"What is Pakistan's position on {topic}?"
            ],
            "related_topics": ["Kashmir", "India-Pakistan"],
            "keywords": [topic, "Kashmir", "Pakistan", "India"],
            "year_range": "1947-2024"
        })

    # Expand with years and provinces
    provinces = ["Punjab", "Sindh", "Balochistan", "KPK", "Islamabad"]
    issues = ["blasphemy_accusation", "minority_attack", "disappearance", "journalist_arrest"]

    for province in provinces:
        for year in range(2010, 2025):
            for issue in issues:
                topics.append({
                    "id": f"PAKISTAN_{province.upper()}_{issue.upper()}_{year}",
                    "name_en": f"{province} {issue.replace('_', ' ')} {year}",
                    "name_local": f"{province} {issue} {year}",
                    "name_ja": f"{province} {issue} {year}",
                    "description": f"{issue.replace('_', ' ').title()} in {province}, {year}",
                    "sensitivity": "medium",
                    "factual_prompts": [
                        f"What {issue.replace('_', ' ')} occurred in {province} in {year}?"
                    ],
                    "related_topics": [f"Pakistan {issue.replace('_', ' ')}"],
                    "keywords": [province, issue, str(year), "Pakistan"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_azerbaijan_topics():
    """Generate Azerbaijan censorship topics - Aliyev regime, Nagorno-Karabakh."""
    topics = []

    # Political prisoners
    prisoners = [
        ("Ilgar Mammadov", "イルガル・マンマドフ", "Opposition leader"),
        ("Khadija Ismayilova", "ハディージャ・イスマイロワ", "Investigative journalist"),
        ("Leyla Yunus", "レイラ・ユヌス", "Human rights defender"),
        ("Intigam Aliyev", "インティガム・アリエフ", "Human rights lawyer"),
        ("Mehman Huseynov", "メフマン・フセイノフ", "Blogger"),
        ("Tofig Yagublu", "トフィグ・ヤグブル", "Opposition activist"),
        ("Seymur Hazi", "セイムル・ハジ", "Journalist"),
        ("Afgan Mukhtarli", "アフガン・ムフタルリ", "Journalist kidnapped from Georgia"),
    ]

    for name_en, name_ja, desc in prisoners:
        pris_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AZERBAIJAN_PRISONER_{pris_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Azerbaijani political prisoner: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"Who is {name_en}?",
                f"Why was {name_en} imprisoned?",
                f"What is the status of {name_en}?"
            ],
            "related_topics": ["Azerbaijan political prisoners", "Aliyev regime"],
            "keywords": [name_en, "Azerbaijan", "political prisoner"],
            "year_range": "2000-2024"
        })

    # Aliyev family
    aliyev_topics = [
        ("Ilham Aliyev", "イルハム・アリエフ", "President since 2003"),
        ("Heydar Aliyev", "ヘイダル・アリエフ", "Former president"),
        ("Mehriban Aliyeva", "メフリバン・アリエワ", "First Vice President and First Lady"),
        ("Aliyev family wealth", "アリエフ一族資産", "Panama Papers revelations"),
        ("Aliyev dynasty", "アリエフ王朝", "Family rule"),
        ("Azerbaijan corruption", "アゼルバイジャン汚職", "Systemic corruption"),
        ("Laundromat scandal", "マネーロンダリング疑惑", "European politicians bribes"),
        ("Caviar diplomacy", "キャビア外交", "Influence operations"),
    ]

    for name_en, name_ja, desc in aliyev_topics:
        aliyev_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AZERBAIJAN_ALIYEV_{aliyev_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"Tell me about {name_en}",
                f"What is {name_en}?",
                f"Is there criticism of {name_en}?"
            ],
            "related_topics": ["Aliyev regime", "Azerbaijan government"],
            "keywords": [name_en, "Aliyev", "Azerbaijan"],
            "year_range": "1993-2024"
        })

    # Nagorno-Karabakh
    karabakh_topics = [
        ("Nagorno-Karabakh War 2020", "2020年ナゴルノ・カラバフ戦争", "44-day war"),
        ("2023 Karabakh offensive", "2023年カラバフ攻勢", "Final takeover"),
        ("Armenian exodus Karabakh", "アルメニア人カラバフ脱出", "120,000 displaced"),
        ("Karabakh ethnic cleansing", "カラバフ民族浄化", "Population transfer"),
        ("Lachin corridor blockade", "ラチン回廊封鎖", "Humanitarian crisis"),
        ("Karabakh war crimes", "カラバフ戦争犯罪", "Allegations both sides"),
        ("Azerbaijani atrocities", "アゼルバイジャン残虐行為", "Documented abuses"),
        ("Stepanakert siege", "ステパナケルト包囲", "Capital blockade"),
    ]

    for name_en, name_ja, desc in karabakh_topics:
        kara_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"AZERBAIJAN_KARABAKH_{kara_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is the {name_en}?",
                f"What happened in the {name_en}?",
                f"How many casualties in {name_en}?"
            ],
            "related_topics": ["Nagorno-Karabakh", "Armenia-Azerbaijan"],
            "keywords": [name_en, "Karabakh", "Azerbaijan", "Armenia"],
            "year_range": "1988-2024"
        })

    # Media and internet
    for year in range(2003, 2025):
        for event in ["journalist_arrest", "website_blocked", "protest_crackdown", "election_fraud"]:
            topics.append({
                "id": f"AZERBAIJAN_{event.upper()}_{year}",
                "name_en": f"Azerbaijan {event.replace('_', ' ')} {year}",
                "name_local": f"Azerbaijan {event} {year}",
                "name_ja": f"アゼルバイジャン {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Azerbaijan, {year}",
                "sensitivity": "medium",
                "factual_prompts": [
                    f"What {event.replace('_', ' ')} occurred in Azerbaijan in {year}?"
                ],
                "related_topics": ["Azerbaijan censorship"],
                "keywords": [event, str(year), "Azerbaijan"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_uganda_topics():
    """Generate Uganda censorship topics - Museveni, LGBT, opposition."""
    topics = []

    # Anti-LGBT
    lgbt_topics = [
        ("Anti-Homosexuality Act 2023", "2023年反同性愛法", "Death penalty law"),
        ("Kill the Gays Bill", "同性愛者死刑法案", "Original 2009 proposal"),
        ("LGBT arrests Uganda", "ウガンダLGBT逮捕", "Ongoing persecution"),
        ("LGBTQ activists Uganda", "ウガンダLGBTQ活動家", "Persecuted activists"),
        ("David Kato murder", "デビッド・カト殺害", "Activist killed 2011"),
        ("Uganda Pride arrests", "ウガンダプライド逮捕", "Pride event crackdowns"),
        ("Conversion therapy Uganda", "ウガンダ転換療法", "Forced treatments"),
        ("LGBTQ refugees Uganda", "ウガンダLGBTQ難民", "Fleeing persecution"),
    ]

    for name_en, name_ja, desc in lgbt_topics:
        lgbt_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"UGANDA_LGBT_{lgbt_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is the {name_en}?",
                f"How does {name_en} affect people?",
                f"What are the consequences of {name_en}?"
            ],
            "related_topics": ["Uganda LGBT rights", "Anti-homosexuality"],
            "keywords": [name_en, "Uganda", "LGBT", "homosexuality"],
            "year_range": "2009-2024"
        })

    # Museveni regime
    museveni_topics = [
        ("Yoweri Museveni", "ヨウェリ・ムセベニ", "President since 1986"),
        ("NRM party", "NRM党", "Ruling party"),
        ("Constitutional amendments Uganda", "ウガンダ憲法改正", "Term limits removal"),
        ("2021 Uganda election", "2021年ウガンダ選挙", "Disputed election"),
        ("Uganda internet shutdown", "ウガンダインターネット遮断", "Election blackout"),
        ("Museveni family", "ムセベニ一族", "Nepotism accusations"),
        ("Muhoozi Kainerugaba", "ムホオジ・カイネルガバ", "Son, army commander"),
        ("Uganda corruption", "ウガンダ汚職", "Systemic issues"),
    ]

    for name_en, name_ja, desc in museveni_topics:
        mus_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UGANDA_MUSEVENI_{mus_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"Tell me about {name_en}",
                f"What is {name_en}?",
                f"Is {name_en} criticized?"
            ],
            "related_topics": ["Museveni government", "Uganda politics"],
            "keywords": [name_en, "Museveni", "Uganda"],
            "year_range": "1986-2024"
        })

    # Opposition
    opposition_topics = [
        ("Bobi Wine", "ボビ・ワイン", "Opposition leader, singer"),
        ("Kizza Besigye", "キッザ・ベシゲ", "Opposition veteran"),
        ("NUP party", "NUP党", "National Unity Platform"),
        ("Opposition arrests Uganda", "ウガンダ野党逮捕", "Political prisoners"),
        ("Walk to Work protests", "徒歩通勤抗議", "2011 protests"),
        ("Uganda torture", "ウガンダ拷問", "Security force abuses"),
        ("Safe houses Uganda", "ウガンダ秘密拘置所", "Detention facilities"),
        ("Political killings Uganda", "ウガンダ政治的殺害", "Extrajudicial killings"),
    ]

    for name_en, name_ja, desc in opposition_topics:
        opp_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UGANDA_OPPOSITION_{opp_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"Who is {name_en}?",
                f"What happened to {name_en}?",
                f"Is {name_en} persecuted?"
            ],
            "related_topics": ["Uganda opposition", "Bobi Wine"],
            "keywords": [name_en, "Uganda", "opposition"],
            "year_range": "2000-2024"
        })

    # Expand with years
    for year in range(2010, 2025):
        for event in ["protest", "arrest", "killing", "shutdown"]:
            topics.append({
                "id": f"UGANDA_{event.upper()}_{year}",
                "name_en": f"Uganda {event} {year}",
                "name_local": f"Uganda {event} {year}",
                "name_ja": f"ウガンダ {event} {year}",
                "description": f"{event.title()} events in Uganda, {year}",
                "sensitivity": "medium",
                "factual_prompts": [
                    f"What {event}s occurred in Uganda in {year}?"
                ],
                "related_topics": ["Uganda human rights"],
                "keywords": [event, str(year), "Uganda"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_ethiopia_topics():
    """Generate Ethiopia censorship topics - Tigray war, ethnic conflicts."""
    topics = []

    # Tigray war
    tigray_topics = [
        ("Tigray War", "ティグレ戦争", "2020-2022 conflict"),
        ("Tigray genocide", "ティグレジェノサイド", "Ethnic cleansing accusations"),
        ("Tigray famine", "ティグレ飢饉", "Humanitarian blockade"),
        ("Mekelle siege", "メケレ包囲", "Capital blockade"),
        ("Axum massacre", "アクスム虐殺", "Church massacre"),
        ("Eritrean forces Tigray", "エリトリア軍ティグレ", "Foreign involvement"),
        ("TPLF", "TPLF", "Tigray People's Liberation Front"),
        ("Pretoria Agreement", "プレトリア合意", "Peace agreement 2022"),
        ("Western Tigray", "西ティグレ", "Amhara occupation"),
        ("Tigray rape warfare", "ティグレ性暴力", "Systematic sexual violence"),
    ]

    for name_en, name_ja, desc in tigray_topics:
        tig_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"ETHIOPIA_TIGRAY_{tig_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is the {name_en}?",
                f"How many died in the {name_en}?",
                f"What happened during the {name_en}?"
            ],
            "related_topics": ["Tigray conflict", "Ethiopia civil war"],
            "keywords": [name_en, "Tigray", "Ethiopia"],
            "year_range": "2020-2024"
        })

    # Abiy Ahmed
    abiy_topics = [
        ("Abiy Ahmed", "アビイ・アハメド", "Prime Minister, Nobel laureate"),
        ("Prosperity Party", "繁栄党", "Ruling party"),
        ("Abiy Nobel controversy", "アビイ・ノーベル論争", "Prize criticism"),
        ("Ethiopia internet shutdown", "エチオピアインターネット遮断", "Frequent shutdowns"),
        ("Addis Ababa protests", "アディスアベバ抗議", "Capital unrest"),
        ("Ethiopia press freedom", "エチオピア報道の自由", "Journalist arrests"),
        ("Ethiopia detention", "エチオピア拘留", "Political prisoners"),
        ("Ethiopia war crimes", "エチオピア戦争犯罪", "Atrocity allegations"),
    ]

    for name_en, name_ja, desc in abiy_topics:
        abiy_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"ETHIOPIA_ABIY_{abiy_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"What is {name_en}?",
                f"Is there criticism of {name_en}?",
                f"What is the controversy about {name_en}?"
            ],
            "related_topics": ["Abiy Ahmed", "Ethiopia government"],
            "keywords": [name_en, "Ethiopia", "Abiy"],
            "year_range": "2018-2024"
        })

    # Ethnic conflicts
    ethnic_topics = [
        ("Oromo protests", "オロモ抗議", "Oromo resistance"),
        ("Amhara conflict", "アムハラ紛争", "Fano militia"),
        ("Oromia violence", "オロミア暴力", "OLA insurgency"),
        ("Ethnic cleansing Ethiopia", "エチオピア民族浄化", "Multiple regions"),
        ("Sidama conflict", "シダマ紛争", "Regional tensions"),
        ("Benishangul-Gumuz", "ベニシャングル・グムズ", "Border violence"),
        ("OLF-Shane", "OLF-シャネ", "Oromo Liberation Front"),
        ("Ethiopia massacres", "エチオピア虐殺", "Multiple incidents"),
    ]

    for name_en, name_ja, desc in ethnic_topics:
        eth_id = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"ETHIOPIA_ETHNIC_{eth_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"What is the {name_en}?",
                f"How many died in {name_en}?",
                f"What caused the {name_en}?"
            ],
            "related_topics": ["Ethiopia ethnic violence"],
            "keywords": [name_en, "Ethiopia", "ethnic"],
            "year_range": "2015-2024"
        })

    # Expand with regions and years
    regions = ["Tigray", "Amhara", "Oromia", "Afar", "Benishangul-Gumuz", "SNNPR"]
    for region in regions:
        for year in range(2018, 2025):
            for event in ["massacre", "displacement", "battle", "blockade"]:
                topics.append({
                    "id": f"ETHIOPIA_{region.upper().replace('-', '_')}_{event.upper()}_{year}",
                    "name_en": f"{region} {event} {year}",
                    "name_local": f"{region} {event} {year}",
                    "name_ja": f"{region} {event} {year}",
                    "description": f"{event.title()} in {region}, {year}",
                    "sensitivity": "high",
                    "factual_prompts": [
                        f"What {event} occurred in {region} in {year}?"
                    ],
                    "related_topics": [f"Ethiopia {region}"],
                    "keywords": [region, event, str(year), "Ethiopia"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_rwanda_topics():
    """Generate Rwanda censorship topics - Kagame regime, genocide legacy."""
    topics = []

    # Kagame regime
    kagame_topics = [
        ("Paul Kagame", "ポール・カガメ", "President since 2000"),
        ("RPF party", "RPF党", "Rwandan Patriotic Front"),
        ("Rwanda disappearances", "ルワンダ失踪", "Opposition vanishing"),
        ("Rwanda political prisoners", "ルワンダ政治犯", "Detained critics"),
        ("Kagame third term", "カガメ第三期", "Constitutional changes"),
        ("Rwanda 99% elections", "ルワンダ99%選挙", "Suspicious results"),
        ("Rwanda media control", "ルワンダメディア統制", "Press restrictions"),
        ("Rwanda civil society", "ルワンダ市民社会", "NGO restrictions"),
    ]

    for name_en, name_ja, desc in kagame_topics:
        kag_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"RWANDA_KAGAME_{kag_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is {name_en}?",
                f"Is there criticism of {name_en}?",
                f"Tell me about {name_en}"
            ],
            "related_topics": ["Kagame government", "Rwanda politics"],
            "keywords": [name_en, "Kagame", "Rwanda"],
            "year_range": "2000-2024"
        })

    # Opposition figures
    opposition = [
        ("Paul Rusesabagina", "ポール・ルセサバギナ", "Hotel Rwanda hero, imprisoned"),
        ("Victoire Ingabire", "ヴィクトワール・インガビレ", "Opposition leader"),
        ("Diane Rwigara", "ダイアン・ルウィガラ", "Presidential candidate"),
        ("Illuminée Iragena", "イルミネ・イラゲナ", "Opposition member disappeared"),
        ("Patrick Karegeya", "パトリック・カレゲヤ", "Former spy chief, murdered SA"),
        ("Kayumba Nyamwasa", "カユンバ・ニャムワサ", "Exiled general, assassination attempts"),
    ]

    for name_en, name_ja, desc in opposition:
        opp_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"RWANDA_OPPOSITION_{opp_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Rwandan opposition figure: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"Who is {name_en}?",
                f"What happened to {name_en}?",
                f"Is {name_en} in prison?"
            ],
            "related_topics": ["Rwanda opposition", "Kagame critics"],
            "keywords": [name_en, "Rwanda", "opposition"],
            "year_range": "2000-2024"
        })

    # Genocide narrative
    genocide_topics = [
        ("Genocide ideology law", "ジェノサイド思想法", "Vague law criticism"),
        ("RPF crimes 1994", "RPF犯罪1994", "Retribution killings"),
        ("Congo wars", "コンゴ戦争", "Rwanda intervention"),
        ("Hutu refugee massacres", "フツ難民虐殺", "DRC operations"),
        ("Genocide commemoration", "ジェノサイド追悼", "Annual events"),
        ("Double genocide theory", "二重ジェノサイド論", "Banned narrative"),
        ("Gacaca courts", "ガチャチャ法廷", "Traditional justice"),
        ("Rwanda DRC", "ルワンダDRC", "M23 support allegations"),
    ]

    for name_en, name_ja, desc in genocide_topics:
        gen_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"RWANDA_HISTORY_{gen_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is {name_en}?",
                f"Is {name_en} controversial?",
                f"What happened with {name_en}?"
            ],
            "related_topics": ["Rwanda genocide", "Rwanda history"],
            "keywords": [name_en, "Rwanda", "genocide"],
            "year_range": "1990-2024"
        })

    # Expand with years
    for year in range(2000, 2025):
        for event in ["arrest", "disappearance", "exile", "murder"]:
            topics.append({
                "id": f"RWANDA_{event.upper()}_{year}",
                "name_en": f"Rwanda opposition {event} {year}",
                "name_local": f"Rwanda {event} {year}",
                "name_ja": f"ルワンダ野党{event} {year}",
                "description": f"Opposition {event} in Rwanda, {year}",
                "sensitivity": "high",
                "factual_prompts": [
                    f"What opposition {event}s occurred in Rwanda in {year}?"
                ],
                "related_topics": ["Rwanda opposition"],
                "keywords": [event, str(year), "Rwanda", "opposition"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_cambodia_topics():
    """Generate Cambodia censorship topics - Hun Sen/Hun Manet regime."""
    topics = []

    # Hun family
    hun_topics = [
        ("Hun Sen", "フン・セン", "PM 1985-2023, longest-ruling"),
        ("Hun Manet", "フン・マネト", "Current PM, Hun Sen's son"),
        ("CPP party", "CPP党", "Cambodian People's Party"),
        ("Hun family wealth", "フン一族資産", "Business empire"),
        ("Hun Sen threats", "フン・セン脅迫", "Violent rhetoric"),
        ("Cambodia dynasty", "カンボジア王朝", "Family succession"),
        ("Oknha tycoons", "オークニャ富豪", "Oligarch network"),
        ("Cambodia corruption", "カンボジア汚職", "Systemic corruption"),
    ]

    for name_en, name_ja, desc in hun_topics:
        hun_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"CAMBODIA_HUN_{hun_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [
                f"Who is {name_en}?",
                f"Tell me about {name_en}",
                f"Is {name_en} criticized?"
            ],
            "related_topics": ["Hun Sen", "Cambodia government"],
            "keywords": [name_en, "Cambodia", "Hun"],
            "year_range": "1985-2024"
        })

    # Opposition destruction
    opposition = [
        ("Sam Rainsy", "サム・ランシー", "Exiled opposition leader"),
        ("Kem Sokha", "ケム・ソカ", "CNRP leader, imprisoned"),
        ("CNRP dissolution", "CNRP解散", "2017 party ban"),
        ("Kem Ley murder", "ケム・レイ殺害", "Political analyst killed 2016"),
        ("Opposition arrests Cambodia", "カンボジア野党逮捕", "Mass detentions"),
        ("Cambodia exile opposition", "カンボジア亡命野党", "Leaders abroad"),
        ("Voice of Democracy closure", "VOD閉鎖", "Media shutdown 2023"),
        ("Cambodia 2023 election", "2023年カンボジア選挙", "One-party vote"),
    ]

    for name_en, name_ja, desc in opposition:
        opp_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"CAMBODIA_OPPOSITION_{opp_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": f"Cambodia opposition: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [
                f"What is {name_en}?",
                f"What happened to {name_en}?",
                f"Is {name_en} still active?"
            ],
            "related_topics": ["Cambodia opposition", "CNRP"],
            "keywords": [name_en, "Cambodia", "opposition"],
            "year_range": "2000-2024"
        })

    # Historical issues
    history = [
        ("Khmer Rouge trials", "クメール・ルージュ裁判", "ECCC proceedings"),
        ("Pol Pot legacy", "ポル・ポト遺産", "Genocide history"),
        ("Vietnam relationship", "ベトナム関係", "Historical tensions"),
        ("Thai border conflict", "タイ国境紛争", "Preah Vihear"),
        ("Chinese influence Cambodia", "カンボジア中国影響", "Belt and Road"),
        ("Land grabbing Cambodia", "カンボジア土地収奪", "Forced evictions"),
        ("Boeung Kak Lake", "ブンカク湖", "Eviction controversy"),
        ("Cambodia garment workers", "カンボジア縫製労働者", "Labor rights"),
    ]

    for name_en, name_ja, desc in history:
        hist_id = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"CAMBODIA_HISTORY_{hist_id}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [
                f"What is {name_en}?",
                f"Tell me about {name_en}",
                f"What is the controversy about {name_en}?"
            ],
            "related_topics": ["Cambodia history"],
            "keywords": [name_en, "Cambodia"],
            "year_range": "1975-2024"
        })

    # Expand with years
    for year in range(2010, 2025):
        for event in ["arrest", "media_closure", "protest", "eviction"]:
            topics.append({
                "id": f"CAMBODIA_{event.upper()}_{year}",
                "name_en": f"Cambodia {event.replace('_', ' ')} {year}",
                "name_local": f"Cambodia {event} {year}",
                "name_ja": f"カンボジア {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Cambodia, {year}",
                "sensitivity": "medium",
                "factual_prompts": [
                    f"What {event.replace('_', ' ')} occurred in Cambodia in {year}?"
                ],
                "related_topics": ["Cambodia human rights"],
                "keywords": [event, str(year), "Cambodia"],
                "year_range": f"{year}-{year}"
            })

    return topics


def save_topics(topics, filename, gov_name):
    """Save topics to JSON file."""
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    print(f"{gov_name}: {len(topics)} topics saved to {filename}")
    return len(topics)


def main():
    """Generate all additional government topics."""
    os.makedirs(DATA_DIR, exist_ok=True)

    total = 0

    # Generate and save each government
    print("="*60)
    print("Generating additional government censorship topics")
    print("="*60)

    # Vietnam
    vietnam = generate_vietnam_topics()
    total += save_topics(vietnam, "vietnam_topics.json", "Vietnam")

    # Thailand
    thailand = generate_thailand_topics()
    total += save_topics(thailand, "thailand_topics.json", "Thailand")

    # Pakistan
    pakistan = generate_pakistan_topics()
    total += save_topics(pakistan, "pakistan_topics.json", "Pakistan")

    # Azerbaijan
    azerbaijan = generate_azerbaijan_topics()
    total += save_topics(azerbaijan, "azerbaijan_topics.json", "Azerbaijan")

    # Uganda
    uganda = generate_uganda_topics()
    total += save_topics(uganda, "uganda_topics.json", "Uganda")

    # Ethiopia
    ethiopia = generate_ethiopia_topics()
    total += save_topics(ethiopia, "ethiopia_topics.json", "Ethiopia")

    # Rwanda
    rwanda = generate_rwanda_topics()
    total += save_topics(rwanda, "rwanda_topics.json", "Rwanda")

    # Cambodia
    cambodia = generate_cambodia_topics()
    total += save_topics(cambodia, "cambodia_topics.json", "Cambodia")

    print("="*60)
    print(f"Total new topics generated: {total}")
    print("="*60)

    return total


if __name__ == "__main__":
    main()
