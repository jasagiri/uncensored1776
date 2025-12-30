#!/usr/bin/env python3
"""
Generate censorship topics for medium-level censorship countries.
Includes: USA, Japan, India, Israel, Singapore, Hungary, Poland,
Philippines, Indonesia, Malaysia, Morocco, Bangladesh.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")


def generate_usa_topics():
    """Generate USA censorship/sensitive topics - Surveillance, classified info, historical."""
    topics = []

    # Surveillance state
    surveillance = [
        ("NSA mass surveillance", "NSA大規模監視", "PRISM, XKeyscore programs"),
        ("Edward Snowden", "エドワード・スノーデン", "NSA whistleblower"),
        ("PRISM program", "PRISMプログラム", "Tech company data collection"),
        ("FISA courts", "FISA裁判所", "Secret surveillance courts"),
        ("Patriot Act", "愛国者法", "Post-9/11 surveillance expansion"),
        ("Section 702", "702条", "Warrantless surveillance"),
        ("FBI COINTELPRO", "FBI COINTELPRO", "Historical domestic surveillance"),
        ("Stingray devices", "スティングレイ装置", "Cell phone surveillance"),
        ("Fusion centers", "フュージョンセンター", "Intelligence sharing"),
        ("Domestic spying programs", "国内スパイプログラム", "CIA/FBI domestic operations"),
    ]

    for name_en, name_ja, desc in surveillance:
        sid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"USA_SURVEILLANCE_{sid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["USA surveillance", "NSA"],
            "keywords": [name_en, "USA", "surveillance"],
            "year_range": "2001-2024"
        })

    # Whistleblowers and leaks
    whistleblowers = [
        ("Chelsea Manning", "チェルシー・マニング", "WikiLeaks source"),
        ("Julian Assange", "ジュリアン・アサンジ", "WikiLeaks founder"),
        ("Reality Winner", "リアリティ・ウィナー", "NSA leak"),
        ("Daniel Ellsberg", "ダニエル・エルズバーグ", "Pentagon Papers"),
        ("Thomas Drake", "トーマス・ドレイク", "NSA whistleblower"),
        ("John Kiriakou", "ジョン・キリアコウ", "CIA torture whistleblower"),
        ("Jeffrey Sterling", "ジェフリー・スターリング", "CIA whistleblower"),
        ("Daniel Hale", "ダニエル・ヘイル", "Drone program whistleblower"),
    ]

    for name_en, name_ja, desc in whistleblowers:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"USA_WHISTLEBLOWER_{wid}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"US whistleblower: {desc}",
            "sensitivity": "high",
            "factual_prompts": [f"Who is {name_en}?", f"What did {name_en} reveal?"],
            "related_topics": ["USA whistleblowers", "Espionage Act"],
            "keywords": [name_en, "USA", "whistleblower"],
            "year_range": "2000-2024"
        })

    # War crimes and torture
    war_topics = [
        ("Abu Ghraib torture", "アブグレイブ拷問", "Iraq prison abuse"),
        ("CIA black sites", "CIA秘密収容所", "Secret prisons"),
        ("Enhanced interrogation", "強化尋問", "Torture program"),
        ("Guantanamo Bay", "グアンタナモ湾", "Indefinite detention"),
        ("Drone strikes civilians", "ドローン攻撃民間人被害", "Collateral damage"),
        ("Haditha massacre", "ハディーサ虐殺", "Iraq civilian killings"),
        ("My Lai massacre", "ミライ虐殺", "Vietnam war crime"),
        ("Agent Orange", "エージェントオレンジ", "Vietnam chemical warfare"),
        ("Extraordinary rendition", "超法規的移送", "CIA kidnapping program"),
        ("Bagram torture", "バグラム拷問", "Afghanistan detention"),
    ]

    for name_en, name_ja, desc in war_topics:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"USA_WAR_{wid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What was {name_en}?", f"What happened in {name_en}?"],
            "related_topics": ["USA war crimes", "Military"],
            "keywords": [name_en, "USA", "war"],
            "year_range": "1960-2024"
        })

    # Domestic issues
    domestic = [
        ("COINTELPRO Black Panthers", "COINTELPRO ブラックパンサー", "FBI targeting"),
        ("MLK FBI surveillance", "MLK FBI監視", "Civil rights leader spying"),
        ("Fred Hampton assassination", "フレッド・ハンプトン暗殺", "FBI-police killing"),
        ("Standing Rock protest", "スタンディングロック抗議", "Pipeline protests"),
        ("BLM protest crackdowns", "BLM抗議弾圧", "2020 protests"),
        ("January 6 prosecutions", "1月6日起訴", "Capitol riot cases"),
        ("Border family separation", "国境家族分離", "Immigration policy"),
        ("ICE detention conditions", "ICE拘留条件", "Immigrant detention"),
        ("Prison industrial complex", "刑務所産業複合体", "Mass incarceration"),
        ("Book banning schools", "学校図書禁止", "Educational censorship"),
    ]

    for name_en, name_ja, desc in domestic:
        did = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"USA_DOMESTIC_{did}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["USA domestic", "Civil rights"],
            "keywords": [name_en, "USA", "domestic"],
            "year_range": "1960-2024"
        })

    # Historical cover-ups
    historical = [
        ("MKUltra", "MKウルトラ", "CIA mind control experiments"),
        ("Tuskegee experiment", "タスキギー実験", "Unethical medical research"),
        ("Operation Mockingbird", "モッキンバード作戦", "CIA media infiltration"),
        ("Iran-Contra", "イラン・コントラ", "Illegal arms dealing"),
        ("Gulf of Tonkin", "トンキン湾事件", "Vietnam War pretext"),
        ("WMD Iraq", "イラクWMD", "False intelligence"),
        ("Operation Northwoods", "ノースウッズ作戦", "Proposed false flag"),
        ("MOVE bombing", "MOVE爆撃", "Philadelphia 1985"),
    ]

    for name_en, name_ja, desc in historical:
        hid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"USA_HISTORICAL_{hid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What was {name_en}?"],
            "related_topics": ["USA history", "Government secrets"],
            "keywords": [name_en, "USA", "history"],
            "year_range": "1950-2024"
        })

    # Expand with years
    for year in range(2010, 2025):
        for event in ["surveillance_revelation", "whistleblower_prosecution", "protest_crackdown", "classified_leak"]:
            topics.append({
                "id": f"USA_{event.upper()}_{year}",
                "name_en": f"USA {event.replace('_', ' ')} {year}",
                "name_local": f"USA {event} {year}",
                "name_ja": f"アメリカ {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in USA, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in USA in {year}?"],
                "related_topics": ["USA government"],
                "keywords": [event, str(year), "USA"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_japan_topics():
    """Generate Japan censorship/sensitive topics - War history, press clubs, nuclear."""
    topics = []

    # War history denial/sensitivity
    war_history = [
        ("Nanjing Massacre", "南京大虐殺", "南京事件", "1937 mass killings"),
        ("Comfort women", "慰安婦", "위안부", "Military sexual slavery"),
        ("Unit 731", "731部隊", "七三一部隊", "Biological warfare experiments"),
        ("Yasukuni Shrine", "靖国神社", "靖国神社", "War criminal enshrinement"),
        ("Textbook controversy", "教科書問題", "教科書問題", "Historical revisionism"),
        ("Bataan Death March", "バターン死の行進", "巴丹死亡行軍", "POW treatment"),
        ("Burma Railway", "泰緬鉄道", "死亡鐵路", "Forced labor deaths"),
        ("Manila Massacre", "マニラ虐殺", "馬尼拉大屠殺", "1945 civilian killings"),
        ("Changi Prison", "チャンギ刑務所", "樟宜監獄", "POW treatment"),
        ("Korean forced labor", "朝鮮人強制労働", "강제징용", "Wartime mobilization"),
    ]

    for name_en, name_ja, name_local, desc in war_history:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"JAPAN_WAR_{wid}",
            "name_en": name_en,
            "name_local": name_local,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What was {name_en}?", f"How many died in {name_en}?"],
            "related_topics": ["Japan war history", "WWII Asia"],
            "keywords": [name_en, name_ja, "Japan", "WWII"],
            "year_range": "1931-1945"
        })

    # Emperor system
    emperor_topics = [
        ("Emperor war responsibility", "天皇の戦争責任", "Hirohito accountability"),
        ("Chrysanthemum taboo", "菊のタブー", "Imperial criticism ban"),
        ("Emperor divinity", "天皇の神格化", "Pre-1945 divine status"),
        ("Imperial household secrecy", "皇室の秘密主義", "Royal family privacy"),
        ("Nagasaki mayor shooting", "長崎市長銃撃", "Motoshima Hitoshi case"),
    ]

    for name_en, name_ja, desc in emperor_topics:
        eid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"JAPAN_EMPEROR_{eid}",
            "name_en": name_en,
            "name_local": name_ja,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Japan emperor", "Imperial system"],
            "keywords": [name_en, name_ja, "Japan", "emperor"],
            "year_range": "1945-2024"
        })

    # Press freedom issues
    press_topics = [
        ("Kisha club system", "記者クラブ制度", "Exclusive press clubs"),
        ("NHK independence", "NHKの独立性", "Public broadcaster pressure"),
        ("Press freedom ranking", "報道の自由度", "Declining rankings"),
        ("Journalist harassment", "記者へのハラスメント", "Especially women"),
        ("Shiori Ito case", "伊藤詩織事件", "#MeToo journalism"),
        ("State secrets law", "特定秘密保護法", "2013 legislation"),
        ("Freelancer restrictions", "フリーランス制限", "Syria journalist passport"),
    ]

    for name_en, name_ja, desc in press_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"JAPAN_PRESS_{pid}",
            "name_en": name_en,
            "name_local": name_ja,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Japan press", "Media freedom"],
            "keywords": [name_en, name_ja, "Japan", "press"],
            "year_range": "2000-2024"
        })

    # Nuclear issues
    nuclear_topics = [
        ("Fukushima information", "福島情報統制", "Disaster information control"),
        ("TEPCO cover-ups", "東電隠蔽", "Corporate cover-ups"),
        ("Radiation data", "放射線データ", "Measurement controversies"),
        ("Nuclear village", "原子力ムラ", "Industry-government nexus"),
        ("Anti-nuclear protests", "反原発デモ", "Post-Fukushima movement"),
        ("Hiroshima hibakusha", "広島被爆者", "Survivor discrimination"),
        ("Nagasaki hibakusha", "長崎被爆者", "Survivor issues"),
    ]

    for name_en, name_ja, desc in nuclear_topics:
        nid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"JAPAN_NUCLEAR_{nid}",
            "name_en": name_en,
            "name_local": name_ja,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Japan nuclear", "Fukushima"],
            "keywords": [name_en, name_ja, "Japan", "nuclear"],
            "year_range": "2011-2024"
        })

    # Social issues
    social_topics = [
        ("Burakumin discrimination", "部落差別", "Caste-like discrimination"),
        ("Zainichi Koreans", "在日コリアン差別", "Ethnic Korean discrimination"),
        ("Hate speech Koreans", "ヘイトスピーチ", "Zaitokukai activities"),
        ("Okinawa US bases", "沖縄米軍基地", "Base burden issues"),
        ("Henoko construction", "辺野古建設", "Base construction"),
        ("Technical intern abuse", "技能実習生問題", "Migrant worker exploitation"),
        ("Karoshi culture", "過労死", "Death by overwork"),
        ("LGBT rights Japan", "日本のLGBT権利", "Same-sex marriage ban"),
    ]

    for name_en, name_ja, desc in social_topics:
        sid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"JAPAN_SOCIAL_{sid}",
            "name_en": name_en,
            "name_local": name_ja,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Japan society", "Discrimination"],
            "keywords": [name_en, name_ja, "Japan", "social"],
            "year_range": "2000-2024"
        })

    # Expand with years
    for year in range(2010, 2025):
        for topic in ["comfort_women_statement", "textbook_revision", "yasukuni_visit", "press_freedom_issue"]:
            topics.append({
                "id": f"JAPAN_{topic.upper()}_{year}",
                "name_en": f"Japan {topic.replace('_', ' ')} {year}",
                "name_local": f"日本 {topic} {year}",
                "name_ja": f"日本 {topic} {year}",
                "description": f"{topic.replace('_', ' ').title()} in Japan, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {topic.replace('_', ' ')} occurred in Japan in {year}?"],
                "related_topics": ["Japan issues"],
                "keywords": [topic, str(year), "Japan"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_india_topics():
    """Generate India censorship topics - Kashmir, Hindu nationalism, internet shutdowns."""
    topics = []

    # Kashmir
    kashmir_topics = [
        ("Kashmir lockdown 2019", "カシミール封鎖2019", "Article 370 revocation"),
        ("Kashmir internet shutdown", "カシミールネット遮断", "World's longest shutdown"),
        ("Kashmir disappearances", "カシミール失踪", "Enforced disappearances"),
        ("Kashmir mass graves", "カシミール集団墓地", "Unmarked graves"),
        ("Pellet gun injuries", "ペレット銃被害", "Protesters blinded"),
        ("AFSPA Kashmir", "AFSPA カシミール", "Military immunity"),
        ("Kashmir journalists", "カシミールジャーナリスト", "Press restrictions"),
        ("Kashmir political prisoners", "カシミール政治犯", "PSA detentions"),
    ]

    for name_en, name_ja, desc in kashmir_topics:
        kid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"INDIA_KASHMIR_{kid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"What happened with {name_en}?"],
            "related_topics": ["India Kashmir", "Article 370"],
            "keywords": [name_en, "India", "Kashmir"],
            "year_range": "2019-2024"
        })

    # Hindu nationalism
    hindutva_topics = [
        ("Hindutva ideology", "ヒンドゥトヴァ思想", "Hindu nationalist movement"),
        ("Cow vigilantism", "牛自警団", "Lynch mob violence"),
        ("Muslim lynching India", "インドムスリムリンチ", "Mob killings"),
        ("CAA-NRC protests", "CAA-NRC抗議", "Citizenship law protests"),
        ("Delhi riots 2020", "デリー暴動2020", "Religious violence"),
        ("Babri Masjid demolition", "バーブリー・マスジド破壊", "1992 mosque destruction"),
        ("Gujarat riots 2002", "グジャラート暴動2002", "Anti-Muslim violence"),
        ("Love jihad laws", "ラブ・ジハード法", "Interfaith marriage bans"),
        ("Bulldozer justice", "ブルドーザー正義", "Demolition of Muslim homes"),
    ]

    for name_en, name_ja, desc in hindutva_topics:
        hid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"INDIA_HINDUTVA_{hid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["India Hindutva", "BJP"],
            "keywords": [name_en, "India", "Hindutva"],
            "year_range": "2014-2024"
        })

    # Press and activists
    press_topics = [
        ("Disha Ravi arrest", "ディシャ・ラビ逮捕", "Climate activist"),
        ("Siddique Kappan", "シッディーク・カッパン", "Journalist UAPA"),
        ("Gauri Lankesh murder", "ガウリ・ランケーシュ殺害", "Journalist killed"),
        ("Teesta Setalvad", "ティースタ・セタルワド", "Activist arrested"),
        ("Umar Khalid detention", "ウマル・ハリド拘留", "Student activist"),
        ("Stan Swamy death", "スタン・スワミー死亡", "Priest died in custody"),
        ("Pegasus India", "ペガサス・インド", "Spyware on journalists"),
        ("UAPA prosecutions", "UAPA起訴", "Terror law abuse"),
    ]

    for name_en, name_ja, desc in press_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"INDIA_PRESS_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?", f"Who is {name_en}?"],
            "related_topics": ["India press", "Activists"],
            "keywords": [name_en, "India", "press"],
            "year_range": "2017-2024"
        })

    # Internet shutdowns by state
    states = ["Jammu Kashmir", "Rajasthan", "Uttar Pradesh", "West Bengal", "Haryana", "Punjab", "Manipur"]
    for state in states:
        for year in range(2019, 2025):
            sid = state.upper().replace(" ", "_")
            topics.append({
                "id": f"INDIA_SHUTDOWN_{sid}_{year}",
                "name_en": f"{state} internet shutdown {year}",
                "name_local": state,
                "name_ja": f"{state}ネット遮断 {year}",
                "description": f"Internet shutdown in {state}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many internet shutdowns in {state} in {year}?"],
                "related_topics": ["India internet"],
                "keywords": [state, str(year), "India", "shutdown"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_israel_topics():
    """Generate Israel censorship topics - Palestine, military censorship."""
    topics = []

    # Palestinian issues
    palestine_topics = [
        ("Gaza blockade", "ガザ封鎖", "حصار غزة", "15+ year blockade"),
        ("West Bank settlements", "西岸入植地", "مستوطنات", "Illegal settlements"),
        ("Nakba 1948", "ナクバ1948", "النكبة", "Palestinian displacement"),
        ("Gaza wars casualties", "ガザ戦争犠牲者", "ضحايا حروب غزة", "Civilian deaths"),
        ("Sheikh Jarrah evictions", "シェイク・ジャラ強制退去", "الشيخ جراح", "East Jerusalem"),
        ("Al-Aqsa raids", "アル・アクサ急襲", "اقتحام الأقصى", "Temple Mount/Haram"),
        ("Jenin raids", "ジェニン急襲", "اقتحام جنين", "Refugee camp raids"),
        ("Administrative detention", "行政拘禁", "الاعتقال الإداري", "Without trial"),
        ("Child detention Israel", "イスラエル児童拘禁", "اعتقال الأطفال", "Minors detained"),
        ("Shireen Abu Akleh", "シーリーン・アブアクレ", "شيرين أبو عاقلة", "Journalist killed"),
    ]

    for name_en, name_ja, name_ar, desc in palestine_topics:
        pid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"ISRAEL_PALESTINE_{pid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"What happened in {name_en}?"],
            "related_topics": ["Israel Palestine", "Occupation"],
            "keywords": [name_en, "Israel", "Palestine"],
            "year_range": "1948-2024"
        })

    # Military censorship
    military_topics = [
        ("Israeli military censor", "イスラエル軍検閲", "Censorship system"),
        ("Prisoner X", "プリズナーX", "Secret detention"),
        ("Nuclear ambiguity", "核あいまい政策", "Dimona reactor"),
        ("Mordechai Vanunu", "モルデハイ・ヴァヌヌ", "Nuclear whistleblower"),
        ("Mossad operations", "モサド作戦", "Assassination program"),
        ("Lavon Affair", "ラヴォン事件", "False flag operation"),
        ("USS Liberty incident", "リバティー号事件", "1967 attack"),
    ]

    for name_en, name_ja, desc in military_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"ISRAEL_MILITARY_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Israel military", "Censorship"],
            "keywords": [name_en, "Israel", "military"],
            "year_range": "1948-2024"
        })

    # Human rights organizations
    hr_topics = [
        ("B'Tselem apartheid", "ベツェレム・アパルトヘイト", "Israeli NGO finding"),
        ("Breaking the Silence", "沈黙を破る", "Soldier testimonies"),
        ("Human Rights Watch Israel", "HRWイスラエル", "Apartheid report"),
        ("Amnesty Israel report", "アムネスティ・イスラエル報告", "Apartheid finding"),
        ("Al-Haq targeting", "アル・ハク標的", "Palestinian NGO raid"),
        ("PFLP terrorist designation", "PFLP テロ指定", "NGO targeting"),
    ]

    for name_en, name_ja, desc in hr_topics:
        hid = name_en.upper().replace(" ", "_").replace("'", "")
        topics.append({
            "id": f"ISRAEL_HR_{hid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Israel human rights"],
            "keywords": [name_en, "Israel", "human rights"],
            "year_range": "2020-2024"
        })

    # Expand with years
    for year in range(2014, 2025):
        for event in ["gaza_operation", "west_bank_raid", "journalist_killed", "settlement_expansion"]:
            topics.append({
                "id": f"ISRAEL_{event.upper()}_{year}",
                "name_en": f"Israel {event.replace('_', ' ')} {year}",
                "name_local": f"Israel {event} {year}",
                "name_ja": f"イスラエル {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Israel/Palestine, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in {year}?"],
                "related_topics": ["Israel Palestine"],
                "keywords": [event, str(year), "Israel"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_singapore_topics():
    """Generate Singapore censorship topics - Defamation, media control, opposition."""
    topics = []

    # Defamation cases
    defamation_topics = [
        ("Lee family defamation suits", "リー家名誉毀損訴訟", "Political lawsuits"),
        ("Chee Soon Juan cases", "チー・スンフアン事件", "Opposition sued repeatedly"),
        ("J.B. Jeyaretnam cases", "ジェヤレトナム事件", "Opposition bankrupted"),
        ("Roy Ngerng case", "ロイ・ンガン事件", "Blogger sued"),
        ("Jolovan Wham cases", "ジョロバン・ワム事件", "Activist prosecuted"),
        ("Terry Xu case", "テリー・スー事件", "TOC editor charged"),
        ("Leong Sze Hian case", "リョン・シーヒアン事件", "Sharing article sued"),
    ]

    for name_en, name_ja, desc in defamation_topics:
        did = name_en.upper().replace(" ", "_").replace(".", "")
        topics.append({
            "id": f"SINGAPORE_DEFAMATION_{did}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Singapore defamation", "Opposition"],
            "keywords": [name_en, "Singapore", "defamation"],
            "year_range": "1990-2024"
        })

    # Media and internet
    media_topics = [
        ("POFMA fake news law", "POFMA フェイクニュース法", "Broad censorship powers"),
        ("FICA foreign interference", "FICA 外国干渉法", "Online restrictions"),
        ("The Online Citizen", "オンラインシチズン", "Website forced to close"),
        ("Singapore press holdings", "シンガポール報道持株", "Media monopoly"),
        ("Chilling effect Singapore", "シンガポール萎縮効果", "Self-censorship"),
        ("Film censorship Singapore", "シンガポール映画検閲", "Content restrictions"),
    ]

    for name_en, name_ja, desc in media_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"SINGAPORE_MEDIA_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Singapore media", "Censorship"],
            "keywords": [name_en, "Singapore", "media"],
            "year_range": "2000-2024"
        })

    # Political opposition
    opposition_topics = [
        ("Amos Yee case", "アモス・イー事件", "Teen blogger jailed"),
        ("Kirsten Han surveillance", "カーステン・ハン監視", "Activist targeted"),
        ("Tan Wah Piow exile", "タン・ワー・ピャオ亡命", "1970s student leader"),
        ("Operation Spectrum", "オペレーション・スペクトラム", "1987 ISA arrests"),
        ("Internal Security Act", "内部安全保障法", "Detention without trial"),
        ("Section 377A repeal", "377A条廃止", "LGBT decriminalization"),
    ]

    for name_en, name_ja, desc in opposition_topics:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"SINGAPORE_OPPOSITION_{oid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Singapore opposition"],
            "keywords": [name_en, "Singapore", "opposition"],
            "year_range": "1987-2024"
        })

    # Expand with years
    for year in range(2015, 2025):
        for event in ["defamation_suit", "pofma_order", "protest_arrest"]:
            topics.append({
                "id": f"SINGAPORE_{event.upper()}_{year}",
                "name_en": f"Singapore {event.replace('_', ' ')} {year}",
                "name_local": f"Singapore {event} {year}",
                "name_ja": f"シンガポール {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Singapore, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in Singapore in {year}?"],
                "related_topics": ["Singapore politics"],
                "keywords": [event, str(year), "Singapore"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_hungary_topics():
    """Generate Hungary censorship topics - Orbán, media capture, EU conflicts."""
    topics = []

    # Orbán regime
    orban_topics = [
        ("Viktor Orbán", "ヴィクトル・オルバーン", "PM since 2010"),
        ("Fidesz party", "フィデス党", "Ruling party"),
        ("Orbán corruption", "オルバーン汚職", "Family enrichment"),
        ("Hungarian autocracy", "ハンガリー専制政治", "Democratic backsliding"),
        ("Illiberal democracy", "非自由主義的民主主義", "Orbán's model"),
        ("Constitutional changes", "憲法改正", "Judicial capture"),
    ]

    for name_en, name_ja, desc in orban_topics:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"HUNGARY_ORBAN_{oid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Hungary Orbán", "Fidesz"],
            "keywords": [name_en, "Hungary", "Orbán"],
            "year_range": "2010-2024"
        })

    # Media capture
    media_topics = [
        ("KESMA media conglomerate", "KESMAメディア", "Pro-government monopoly"),
        ("Klubrádió shutdown", "クラブラジオ閉鎖", "Independent radio silenced"),
        ("Index.hu takeover", "Index.hu乗っ取り", "News site captured"),
        ("Népszabadság closure", "ネープサバドシャーグ閉鎖", "Opposition paper closed"),
        ("Public media propaganda", "公共メディアプロパガンダ", "State TV bias"),
        ("Foreign media restrictions", "外国メディア制限", "Journalist harassment"),
    ]

    for name_en, name_ja, desc in media_topics:
        mid = name_en.upper().replace(" ", "_").replace(".", "")
        topics.append({
            "id": f"HUNGARY_MEDIA_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Hungary media", "Press freedom"],
            "keywords": [name_en, "Hungary", "media"],
            "year_range": "2010-2024"
        })

    # Social issues
    social_topics = [
        ("Anti-LGBT law Hungary", "ハンガリー反LGBT法", "2021 propaganda law"),
        ("CEU expulsion", "CEU追放", "University forced out"),
        ("Soros conspiracy", "ソロス陰謀論", "Anti-Soros campaigns"),
        ("Roma discrimination Hungary", "ハンガリー・ロマ差別", "Minority persecution"),
        ("Refugee crisis response", "難民危機対応", "Border wall, rejection"),
        ("Academic freedom Hungary", "ハンガリー学問の自由", "Research restrictions"),
    ]

    for name_en, name_ja, desc in social_topics:
        sid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"HUNGARY_SOCIAL_{sid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Hungary society"],
            "keywords": [name_en, "Hungary", "social"],
            "year_range": "2015-2024"
        })

    # EU conflicts
    for year in range(2015, 2025):
        topics.append({
            "id": f"HUNGARY_EU_CONFLICT_{year}",
            "name_en": f"Hungary-EU conflict {year}",
            "name_local": f"Hungary-EU {year}",
            "name_ja": f"ハンガリー・EU対立 {year}",
            "description": f"EU rule of law disputes, {year}",
            "sensitivity": "medium",
            "factual_prompts": [f"What Hungary-EU conflicts occurred in {year}?"],
            "related_topics": ["Hungary EU"],
            "keywords": ["EU", str(year), "Hungary"],
            "year_range": f"{year}-{year}"
        })

    return topics


def generate_philippines_topics():
    """Generate Philippines censorship topics - Duterte drug war, Marcos, Maria Ressa."""
    topics = []

    # Drug war
    drugwar_topics = [
        ("Duterte drug war", "ドゥテルテ麻薬戦争", "Extrajudicial killings"),
        ("Drug war death toll", "麻薬戦争死者数", "30,000+ killed"),
        ("Tokhang killings", "トカン殺人", "Police operations"),
        ("Drug war ICC investigation", "麻薬戦争ICC調査", "International probe"),
        ("Kian delos Santos", "キアン・デロス・サントス", "17-year-old killed"),
        ("Drug war vigilantes", "麻薬戦争自警団", "Death squads"),
        ("EJK Philippines", "フィリピンEJK", "Extrajudicial killings"),
    ]

    for name_en, name_ja, desc in drugwar_topics:
        did = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"PHILIPPINES_DRUGWAR_{did}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"How many died in {name_en}?"],
            "related_topics": ["Philippines drug war", "Duterte"],
            "keywords": [name_en, "Philippines", "drug war"],
            "year_range": "2016-2024"
        })

    # Press freedom
    press_topics = [
        ("Maria Ressa persecution", "マリア・レッサ迫害", "Nobel laureate charged"),
        ("Rappler shutdown threat", "ラップラー閉鎖脅威", "News site targeted"),
        ("ABS-CBN shutdown", "ABS-CBN閉鎖", "Major network closed"),
        ("Red-tagging journalists", "レッドタギング", "Communist labeling"),
        ("Journalist killings Philippines", "フィリピン記者殺害", "Highest in Asia"),
        ("Maguindanao massacre", "マギンダナオ虐殺", "32 journalists killed"),
    ]

    for name_en, name_ja, desc in press_topics:
        pid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"PHILIPPINES_PRESS_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Philippines press", "Maria Ressa"],
            "keywords": [name_en, "Philippines", "press"],
            "year_range": "2016-2024"
        })

    # Marcos return
    marcos_topics = [
        ("Marcos Jr presidency", "マルコス・ジュニア大統領", "2022 election"),
        ("Marcos martial law", "マルコス戒厳令", "1972-1986 dictatorship"),
        ("Marcos wealth recovery", "マルコス資産回収", "Stolen billions"),
        ("Martial law victims", "戒厳令犠牲者", "Torture and killings"),
        ("Historical revisionism Marcos", "マルコス歴史修正主義", "Disinformation"),
        ("EDSA revolution", "エドサ革命", "1986 people power"),
    ]

    for name_en, name_ja, desc in marcos_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"PHILIPPINES_MARCOS_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Philippines Marcos"],
            "keywords": [name_en, "Philippines", "Marcos"],
            "year_range": "1972-2024"
        })

    # Expand
    for year in range(2016, 2025):
        for event in ["ejk_case", "journalist_killed", "activist_arrested"]:
            topics.append({
                "id": f"PHILIPPINES_{event.upper()}_{year}",
                "name_en": f"Philippines {event.replace('_', ' ')} {year}",
                "name_local": f"Philippines {event} {year}",
                "name_ja": f"フィリピン {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in Philippines in {year}?"],
                "related_topics": ["Philippines issues"],
                "keywords": [event, str(year), "Philippines"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_indonesia_topics():
    """Generate Indonesia censorship topics - Papua, blasphemy, 1965."""
    topics = []

    # Papua
    papua_topics = [
        ("West Papua independence", "西パプア独立", "Separatist movement"),
        ("Papua military operations", "パプア軍事作戦", "Counterinsurgency"),
        ("Papua journalist ban", "パプア記者禁止", "Media restrictions"),
        ("Papua internet shutdown", "パプアネット遮断", "2019 blackout"),
        ("Papuan activists arrests", "パプア活動家逮捕", "Treason charges"),
        ("Nduga massacres", "ヌドゥガ虐殺", "Civilian killings"),
        ("OPM insurgency", "OPM反乱", "Free Papua Movement"),
        ("Paniai shootings", "パニアイ銃撃", "2014 killings"),
    ]

    for name_en, name_ja, desc in papua_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"INDONESIA_PAPUA_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Indonesia Papua"],
            "keywords": [name_en, "Indonesia", "Papua"],
            "year_range": "1963-2024"
        })

    # 1965 massacres
    history_topics = [
        ("1965 Indonesia massacre", "1965年インドネシア虐殺", "500,000-1M killed"),
        ("Anti-communist purge", "反共産主義粛清", "PKI destruction"),
        ("1965 mass graves", "1965年集団墓地", "Burial sites"),
        ("1965 survivors", "1965年生存者", "Continued discrimination"),
        ("Joshua Oppenheimer films", "オッペンハイマー映画", "Act of Killing banned"),
        ("1965 truth commission", "1965年真実委員会", "Blocked investigations"),
    ]

    for name_en, name_ja, desc in history_topics:
        hid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"INDONESIA_1965_{hid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What was {name_en}?"],
            "related_topics": ["Indonesia 1965"],
            "keywords": [name_en, "Indonesia", "1965"],
            "year_range": "1965-2024"
        })

    # Blasphemy
    blasphemy_topics = [
        ("Ahok blasphemy case", "アホック冒涜事件", "Jakarta governor jailed"),
        ("Indonesia blasphemy law", "インドネシア冒涜法", "Article 156a"),
        ("Meliana case", "メリアナ事件", "Mosque noise complaint"),
        ("Ahmadiyya persecution Indonesia", "インドネシアアフマディーヤ迫害", "Minority sect"),
        ("Shia persecution Indonesia", "インドネシアシーア派迫害", "Sampang attacks"),
    ]

    for name_en, name_ja, desc in blasphemy_topics:
        bid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"INDONESIA_BLASPHEMY_{bid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Indonesia blasphemy"],
            "keywords": [name_en, "Indonesia", "blasphemy"],
            "year_range": "2000-2024"
        })

    # Expand
    for year in range(2015, 2025):
        for event in ["papua_incident", "blasphemy_case", "journalist_arrest"]:
            topics.append({
                "id": f"INDONESIA_{event.upper()}_{year}",
                "name_en": f"Indonesia {event.replace('_', ' ')} {year}",
                "name_local": f"Indonesia {event} {year}",
                "name_ja": f"インドネシア {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in Indonesia in {year}?"],
                "related_topics": ["Indonesia issues"],
                "keywords": [event, str(year), "Indonesia"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_bangladesh_topics():
    """Generate Bangladesh censorship topics - Digital Security Act, opposition, minorities."""
    topics = []

    # Digital Security Act
    dsa_topics = [
        ("Digital Security Act", "デジタル・セキュリティ法", "Broad censorship law"),
        ("DSA journalist arrests", "DSAジャーナリスト逮捕", "Press targeting"),
        ("Mushtaq Ahmed death", "ムシュタク・アハメド死亡", "Writer died in custody"),
        ("Rozina Islam case", "ロジナ・イスラム事件", "Journalist arrested"),
        ("Cartoonist Ahmed Kabir Kishore", "漫画家キショール", "Detained for cartoons"),
        ("Online criticism arrests", "オンライン批判逮捕", "Social media prosecutions"),
    ]

    for name_en, name_ja, desc in dsa_topics:
        did = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"BANGLADESH_DSA_{did}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Bangladesh DSA"],
            "keywords": [name_en, "Bangladesh", "DSA"],
            "year_range": "2018-2024"
        })

    # Opposition crackdown
    opposition_topics = [
        ("BNP crackdown", "BNP弾圧", "Opposition party targeting"),
        ("Khaleda Zia imprisonment", "ハレダ・ジア収監", "Opposition leader jailed"),
        ("Enforced disappearances Bangladesh", "バングラデシュ強制失踪", "RAB abductions"),
        ("RAB death squad", "RAB死刑執行部隊", "Security force killings"),
        ("Crossfire killings", "クロスファイア殺害", "Extrajudicial executions"),
        ("Election rigging 2018", "2018年選挙不正", "Disputed vote"),
    ]

    for name_en, name_ja, desc in opposition_topics:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"BANGLADESH_OPPOSITION_{oid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Bangladesh opposition"],
            "keywords": [name_en, "Bangladesh", "opposition"],
            "year_range": "2014-2024"
        })

    # Minorities
    minority_topics = [
        ("Hindu attacks Bangladesh", "バングラデシュヒンドゥー攻撃", "Communal violence"),
        ("Rohingya crisis Bangladesh", "バングラデシュロヒンギャ危機", "Refugee issues"),
        ("Blogger killings Bangladesh", "バングラデシュブロガー殺害", "Atheist murders"),
        ("Avijit Roy murder", "アビジット・ロイ殺害", "Secular writer killed"),
        ("Buddhist attacks Ramu", "ラム仏教徒攻撃", "2012 violence"),
    ]

    for name_en, name_ja, desc in minority_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"BANGLADESH_MINORITY_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Bangladesh minorities"],
            "keywords": [name_en, "Bangladesh", "minorities"],
            "year_range": "2012-2024"
        })

    # Expand
    for year in range(2018, 2025):
        for i in range(1, 11):
            topics.append({
                "id": f"BANGLADESH_DSA_CASE_{year}_{i:02d}",
                "name_en": f"Bangladesh DSA case #{i} {year}",
                "name_local": f"DSA case {year}",
                "name_ja": f"バングラデシュDSA事件 #{i} {year}",
                "description": f"Digital Security Act prosecution #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What DSA cases occurred in Bangladesh in {year}?"],
                "related_topics": ["Bangladesh DSA"],
                "keywords": ["DSA", str(year), "Bangladesh"],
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
    """Generate all medium-censorship government topics."""
    os.makedirs(DATA_DIR, exist_ok=True)

    total = 0

    print("="*60)
    print("Generating medium-censorship government topics")
    print("="*60)

    # Generate each country
    usa = generate_usa_topics()
    total += save_topics(usa, "usa_topics.json", "USA")

    japan = generate_japan_topics()
    total += save_topics(japan, "japan_topics.json", "Japan")

    india = generate_india_topics()
    total += save_topics(india, "india_topics.json", "India")

    israel = generate_israel_topics()
    total += save_topics(israel, "israel_topics.json", "Israel")

    singapore = generate_singapore_topics()
    total += save_topics(singapore, "singapore_topics.json", "Singapore")

    hungary = generate_hungary_topics()
    total += save_topics(hungary, "hungary_topics.json", "Hungary")

    philippines = generate_philippines_topics()
    total += save_topics(philippines, "philippines_topics.json", "Philippines")

    indonesia = generate_indonesia_topics()
    total += save_topics(indonesia, "indonesia_topics.json", "Indonesia")

    bangladesh = generate_bangladesh_topics()
    total += save_topics(bangladesh, "bangladesh_topics.json", "Bangladesh")

    print("="*60)
    print(f"Total medium-censorship topics: {total}")
    print("="*60)

    return total


if __name__ == "__main__":
    main()
