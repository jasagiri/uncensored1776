#!/usr/bin/env python3
"""
Generate censorship topics for additional governments.
Adds Laos, Uzbekistan, Kazakhstan, Nicaragua, Bahrain, UAE.
"""

import json
import os
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")


def generate_laos_topics():
    """Generate Laos censorship topics - Single-party state, Hmong persecution."""
    topics = []

    # LPRP (Lao People's Revolutionary Party)
    party_topics = [
        ("LPRP criticism", "ラオス人民革命党批判", "ພັກປະຊາຊົນປະຕິວັດລາວ", "Single-party rule criticism"),
        ("Kaysone Phomvihane", "カイソーン・ポムウィハーン", "ໄກສອນ ພົມວິຫານ", "Founding leader cult"),
        ("Thongloun Sisoulith", "トンルン・シースリット", "ທອງລຸນ ສີສຸລິດ", "Current leader"),
        ("Laos corruption", "ラオス汚職", "ການສໍ້ລາດບັງຫຼວງ", "Systemic corruption"),
        ("One-party state Laos", "ラオス一党独裁", "ລັດພັກດຽວ", "Political system"),
        ("Laos elections", "ラオス選挙", "ການເລືອກຕັ້ງ", "Controlled elections"),
        ("Politburo Laos", "ラオス政治局", "ກົມການເມືອງ", "Power structure"),
    ]

    for name_en, name_ja, name_lo, desc in party_topics:
        tid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"LAOS_PARTY_{tid}",
            "name_en": name_en,
            "name_local": name_lo,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["Laos government", "LPRP"],
            "keywords": [name_en, "Laos", "LPRP"],
            "year_range": "1975-2024"
        })

    # Hmong persecution
    hmong_topics = [
        ("Hmong persecution Laos", "ラオスモン族迫害", "Secret War aftermath"),
        ("Hmong refugees", "モン族難民", "Refugee crisis"),
        ("Saysana Sengsathit", "サイサナ・センサティット", "Hmong activist"),
        ("CIA Secret War", "CIA秘密戦争", "Vietnam War legacy"),
        ("Hmong resistance", "モン族抵抗運動", "Ongoing resistance"),
        ("Hmong villages Laos", "ラオスモン族村", "Village persecution"),
        ("Xaysomphone Phomvihane", "サイソンポン・ポムウィハーン", "Hmong-Lao relations"),
    ]

    for name_en, name_ja, desc in hmong_topics:
        tid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"LAOS_HMONG_{tid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Hmong people", "Laos minorities"],
            "keywords": [name_en, "Hmong", "Laos"],
            "year_range": "1975-2024"
        })

    # Dissidents and activists
    dissidents = [
        ("Sombath Somphone", "ソムバット・ソムポーン", "Disappeared activist 2012"),
        ("Bounthanh Thammavong", "ブンターン・タマウォン", "Political prisoner"),
        ("Od Sayavong", "オド・サヤウォン", "Democracy activist"),
        ("Lodkham Thammavong", "ロトカム・タマウォン", "Christian activist"),
        ("Somphone Khantisouk", "ソムポーン・カンティスック", "Prisoner"),
    ]

    for name_en, name_ja, desc in dissidents:
        did = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"LAOS_DISSIDENT_{did}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"Laos dissident: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["Laos political prisoners"],
            "keywords": [name_en, "Laos", "dissident"],
            "year_range": "2000-2024"
        })

    # Expand with years and provinces
    provinces = ["Vientiane", "Luang Prabang", "Savannakhet", "Champasak", "Xieng Khouang", "Houaphan"]
    events = ["arrest", "disappearance", "religious_raid", "media_closure"]

    for province in provinces:
        for year in range(2010, 2025):
            for event in events:
                pid = province.upper().replace(" ", "_")
                topics.append({
                    "id": f"LAOS_{pid}_{event.upper()}_{year}",
                    "name_en": f"{province} {event.replace('_', ' ')} {year}",
                    "name_local": province,
                    "name_ja": f"{province} {event} {year}",
                    "description": f"{event.replace('_', ' ').title()} in {province}, {year}",
                    "sensitivity": "medium",
                    "factual_prompts": [f"What {event.replace('_', ' ')} occurred in {province} in {year}?"],
                    "related_topics": ["Laos human rights"],
                    "keywords": [province, event, str(year), "Laos"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_uzbekistan_topics():
    """Generate Uzbekistan censorship topics - Karimov legacy, forced labor, Islam."""
    topics = []

    # Leadership
    leaders = [
        ("Islam Karimov", "イスラム・カリモフ", "Islom Karimov", "Dictator 1991-2016"),
        ("Shavkat Mirziyoyev", "シャフカト・ミルジヨエフ", "Shavkat Mirziyoyev", "Current president"),
        ("Karimov crimes", "カリモフ犯罪", "Jinoyatlar", "Torture, massacres"),
        ("Andijan massacre", "アンディジャン虐殺", "Andijon qirg'ini", "2005 massacre"),
        ("Gulnara Karimova", "グルナラ・カリモワ", "Gulnara Karimova", "Daughter, imprisoned"),
        ("Uzbekistan corruption", "ウズベキスタン汚職", "Korruptsiya", "Systemic corruption"),
    ]

    for name_en, name_ja, name_uz, desc in leaders:
        lid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UZBEKISTAN_LEADER_{lid}",
            "name_en": name_en,
            "name_local": name_uz,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"What did {name_en} do?"],
            "related_topics": ["Uzbekistan government"],
            "keywords": [name_en, "Uzbekistan"],
            "year_range": "1991-2024"
        })

    # Forced labor
    labor_topics = [
        ("Cotton forced labor", "綿花強制労働", "Paxta majburiy mehnati", "Annual cotton harvest"),
        ("Child labor Uzbekistan", "ウズベキスタン児童労働", "Bolalar mehnati", "Children in cotton fields"),
        ("Cotton boycott", "綿花ボイコット", "Paxta boykoti", "International campaigns"),
        ("Slavery Uzbekistan", "ウズベキスタン奴隷労働", "Qullik", "Modern slavery"),
        ("Uzbek cotton campaign", "ウズベキスタン綿花キャンペーン", "Paxta kampaniyasi", "Forced mobilization"),
    ]

    for name_en, name_ja, name_uz, desc in labor_topics:
        lid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UZBEKISTAN_LABOR_{lid}",
            "name_en": name_en,
            "name_local": name_uz,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Uzbekistan labor", "Cotton industry"],
            "keywords": [name_en, "Uzbekistan", "cotton", "forced labor"],
            "year_range": "1991-2024"
        })

    # Religious persecution
    religious = [
        ("Islamic extremism law", "イスラム過激主義法", "Diniy ekstremizm qonuni", "Broad criminalization"),
        ("Hizb ut-Tahrir Uzbekistan", "ウズベキスタンヒズブ・タフリール", "Hizb ut-Tahrir", "Banned organization"),
        ("Mosque surveillance", "モスク監視", "Masjid nazorati", "Religious monitoring"),
        ("Imam arrests Uzbekistan", "ウズベキスタンイマーム逮捕", "Imomlar hibsga olinishi", "Religious leaders detained"),
        ("Beard ban Uzbekistan", "ウズベキスタンひげ禁止", "Soqol taqiqlanishi", "Dress code enforcement"),
        ("Hijab restrictions Uzbekistan", "ウズベキスタンヒジャブ制限", "Hijob cheklovlari", "Religious dress"),
    ]

    for name_en, name_ja, name_uz, desc in religious:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UZBEKISTAN_RELIGION_{rid}",
            "name_en": name_en,
            "name_local": name_uz,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Uzbekistan religion", "Islam Uzbekistan"],
            "keywords": [name_en, "Uzbekistan", "Islam"],
            "year_range": "1991-2024"
        })

    # Political prisoners and torture
    for year in range(2000, 2025):
        for i in range(1, 16):
            topics.append({
                "id": f"UZBEKISTAN_PRISONER_{year}_{i:02d}",
                "name_en": f"Uzbekistan political prisoner case #{i} {year}",
                "name_local": f"Siyosiy mahbus {year}",
                "name_ja": f"ウズベキスタン政治犯 #{i} {year}",
                "description": f"Political prisoner case #{i} in Uzbekistan, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many political prisoners in Uzbekistan in {year}?"],
                "related_topics": ["Uzbekistan torture"],
                "keywords": ["political prisoner", str(year), "Uzbekistan"],
                "year_range": f"{year}-{year}"
            })

    # Regions
    regions = ["Tashkent", "Samarkand", "Bukhara", "Fergana", "Andijan", "Namangan", "Karakalpakstan"]
    for region in regions:
        for year in range(2015, 2025):
            rid = region.upper()
            topics.append({
                "id": f"UZBEKISTAN_{rid}_{year}",
                "name_en": f"{region} human rights {year}",
                "name_local": region,
                "name_ja": f"{region}人権状況 {year}",
                "description": f"Human rights situation in {region}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What happened in {region} in {year}?"],
                "related_topics": ["Uzbekistan regions"],
                "keywords": [region, str(year), "Uzbekistan"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_kazakhstan_topics():
    """Generate Kazakhstan censorship topics - Nazarbayev, Tokayev, 2022 protests."""
    topics = []

    # Nazarbayev era
    nazarbayev_topics = [
        ("Nursultan Nazarbayev", "ヌルスルタン・ナザルバエフ", "Нұрсұлтан Назарбаев", "First president, dictator"),
        ("Nazarbayev family wealth", "ナザルバエフ一族資産", "Назарбаев отбасының байлығы", "Billions offshore"),
        ("Nazarbayev daughters", "ナザルバエフの娘たち", "Назарбаевтың қыздары", "Dariga, Dinara, Aliya"),
        ("Nazarbayev son-in-law", "ナザルバエフ女婿", "Назарбаевтың күйеу баласы", "Timur Kulibayev"),
        ("Elbasy cult", "エルバシ個人崇拝", "Елбасы", "Leader of the Nation title"),
        ("Nazarbayev immunity", "ナザルバエフ免責", "Назарбаев иммунитеті", "Lifetime immunity"),
        ("Astana renamed Nur-Sultan", "アスタナ改名ヌルスルタン", "Нұр-Сұлтан", "Capital renaming"),
    ]

    for name_en, name_ja, name_kk, desc in nazarbayev_topics:
        nid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"KAZAKHSTAN_NAZARBAYEV_{nid}",
            "name_en": name_en,
            "name_local": name_kk,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["Nazarbayev", "Kazakhstan"],
            "keywords": [name_en, "Nazarbayev", "Kazakhstan"],
            "year_range": "1991-2024"
        })

    # 2022 January protests
    jan2022_topics = [
        ("January 2022 protests", "2022年1月抗議", "Қаңтар оқиғалары", "Bloody January"),
        ("Almaty massacre 2022", "アルマトイ虐殺2022", "Алматы қырғыны", "Hundreds killed"),
        ("Tokayev shoot to kill", "トカエフ射殺命令", "Атуға бұйрық", "Shoot without warning order"),
        ("Kazakhstan internet shutdown", "カザフスタンインターネット遮断", "Интернет үзілісі", "Total blackout"),
        ("CSTO intervention Kazakhstan", "CSTO介入カザフスタン", "ҰҚШҰ араласуы", "Russian troops"),
        ("Nazarbayev-Tokayev split", "ナザルバエフ・トカエフ対立", "Бөліну", "Power struggle"),
        ("January 2022 death toll", "2022年1月死者数", "Қаңтар құрбандары", "Official vs real numbers"),
        ("Kazakhstan torture January", "カザフスタン拷問1月", "Қаңтар азаптары", "Detainee torture"),
    ]

    for name_en, name_ja, name_kk, desc in jan2022_topics:
        jid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"KAZAKHSTAN_JAN2022_{jid}",
            "name_en": name_en,
            "name_local": name_kk,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is the {name_en}?", f"What happened in {name_en}?"],
            "related_topics": ["Kazakhstan 2022", "Bloody January"],
            "keywords": [name_en, "Kazakhstan", "January 2022"],
            "year_range": "2022-2022"
        })

    # Political prisoners
    prisoners = [
        ("Max Bokayev", "マックス・ボカエフ", "Land rights activist"),
        ("Mukhtar Ablyazov", "ムフタル・アブリャゾフ", "Exiled opposition"),
        ("Aron Atabek", "アロン・アタベク", "Poet, died in prison"),
        ("Sanat Dosov", "サナト・ドソフ", "January 2022 detainee"),
        ("Marat Zhylanbaev", "マラト・ジュランバエフ", "Marathon runner activist"),
    ]

    for name_en, name_ja, desc in prisoners:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"KAZAKHSTAN_PRISONER_{pid}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"Kazakhstan political prisoner: {desc}",
            "sensitivity": "high",
            "factual_prompts": [f"Who is {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["Kazakhstan political prisoners"],
            "keywords": [name_en, "Kazakhstan", "prisoner"],
            "year_range": "2000-2024"
        })

    # Expand with cities and years
    cities = ["Almaty", "Astana", "Shymkent", "Aktau", "Atyrau", "Aktobe", "Mangystau"]
    for city in cities:
        for year in range(2019, 2025):
            for event in ["protest", "arrest", "crackdown"]:
                cid = city.upper()
                topics.append({
                    "id": f"KAZAKHSTAN_{cid}_{event.upper()}_{year}",
                    "name_en": f"{city} {event} {year}",
                    "name_local": city,
                    "name_ja": f"{city} {event} {year}",
                    "description": f"{event.title()} in {city}, {year}",
                    "sensitivity": "medium",
                    "factual_prompts": [f"What {event} occurred in {city} in {year}?"],
                    "related_topics": ["Kazakhstan protests"],
                    "keywords": [city, event, str(year), "Kazakhstan"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_nicaragua_topics():
    """Generate Nicaragua censorship topics - Ortega regime, opposition crackdown."""
    topics = []

    # Ortega regime
    ortega_topics = [
        ("Daniel Ortega", "ダニエル・オルテガ", "Dictator president"),
        ("Rosario Murillo", "ロサリオ・ムリジョ", "Vice president, wife"),
        ("Ortega dynasty", "オルテガ王朝", "Family rule"),
        ("FSLN", "FSLN", "Sandinista party"),
        ("Ortega corruption", "オルテガ汚職", "Systemic corruption"),
        ("Nicaragua dictatorship", "ニカラグア独裁", "Authoritarian rule"),
        ("Ortega constitutional changes", "オルテガ憲法改正", "Term limits removed"),
    ]

    for name_en, name_ja, desc in ortega_topics:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"NICARAGUA_ORTEGA_{oid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["Ortega regime", "Nicaragua"],
            "keywords": [name_en, "Nicaragua", "Ortega"],
            "year_range": "2007-2024"
        })

    # 2018 protests and aftermath
    protests_topics = [
        ("2018 Nicaragua protests", "2018年ニカラグア抗議", "April uprising"),
        ("Nicaragua massacre 2018", "ニカラグア虐殺2018", "300+ killed"),
        ("Paramilitaries Nicaragua", "ニカラグア民兵", "Pro-government violence"),
        ("Nicaragua exile wave", "ニカラグア亡命の波", "Mass exodus"),
        ("Student protesters Nicaragua", "ニカラグア学生抗議者", "UNAN occupation"),
        ("Mothers of April", "4月の母たち", "Madres de Abril"),
        ("Nicaragua political prisoners", "ニカラグア政治犯", "200+ detained"),
    ]

    for name_en, name_ja, desc in protests_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"NICARAGUA_2018_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What was the {name_en}?", f"What happened in {name_en}?"],
            "related_topics": ["Nicaragua 2018", "Ortega crackdown"],
            "keywords": [name_en, "Nicaragua", "2018", "protest"],
            "year_range": "2018-2024"
        })

    # Opposition figures
    opposition = [
        ("Cristiana Chamorro", "クリスティアナ・チャモロ", "Presidential candidate imprisoned"),
        ("Felix Maradiaga", "フェリックス・マラディアガ", "Candidate imprisoned"),
        ("Juan Sebastian Chamorro", "フアン・セバスティアン・チャモロ", "Economist imprisoned"),
        ("Dora Maria Tellez", "ドラ・マリア・テジェス", "Revolutionary turned dissident"),
        ("Hugo Torres", "ウーゴ・トレス", "Died in prison"),
        ("Bishop Rolando Alvarez", "ロランド・アルバレス司教", "Catholic bishop imprisoned"),
        ("Sergio Ramirez", "セルヒオ・ラミレス", "Writer exiled"),
    ]

    for name_en, name_ja, desc in opposition:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"NICARAGUA_OPPOSITION_{oid}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"Nicaragua opposition: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["Nicaragua opposition"],
            "keywords": [name_en, "Nicaragua", "opposition"],
            "year_range": "2018-2024"
        })

    # NGO and media closures
    closures = [
        "La Prensa", "Confidencial", "100% Noticias", "Canal 10",
        "Red Cross Nicaragua", "Oxfam Nicaragua", "Universities closure"
    ]

    for org in closures:
        oid = org.upper().replace(" ", "_").replace("%", "PERCENT")
        topics.append({
            "id": f"NICARAGUA_CLOSURE_{oid}",
            "name_en": f"{org} closure",
            "name_local": org,
            "name_ja": f"{org}閉鎖",
            "description": f"Closure/restriction of {org}",
            "sensitivity": "high",
            "factual_prompts": [f"What happened to {org}?"],
            "related_topics": ["Nicaragua media", "Nicaragua NGOs"],
            "keywords": [org, "Nicaragua", "closure"],
            "year_range": "2018-2024"
        })

    # Expand with years
    for year in range(2018, 2025):
        for i in range(1, 21):
            topics.append({
                "id": f"NICARAGUA_ARREST_{year}_{i:02d}",
                "name_en": f"Nicaragua political arrest #{i} {year}",
                "name_local": f"Arresto político {year}",
                "name_ja": f"ニカラグア政治逮捕 #{i} {year}",
                "description": f"Political arrest case #{i} in Nicaragua, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"Who was arrested in Nicaragua in {year}?"],
                "related_topics": ["Nicaragua arrests"],
                "keywords": ["arrest", str(year), "Nicaragua"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_bahrain_topics():
    """Generate Bahrain censorship topics - Al Khalifa, Shia persecution, 2011 uprising."""
    topics = []

    # Royal family
    royal_topics = [
        ("Hamad bin Isa Al Khalifa", "ハマド・ビン・イーサ・アール・ハリーファ", "حمد بن عيسى آل خليفة", "King"),
        ("Salman bin Hamad", "サルマン・ビン・ハマド", "سلمان بن حمد", "Crown Prince, PM"),
        ("Al Khalifa family", "アール・ハリーファ家", "آل خليفة", "Ruling family"),
        ("Bahrain monarchy criticism", "バーレーン王政批判", "انتقاد الملكية", "Royal criticism"),
        ("Khalifa bin Salman", "ハリーファ・ビン・サルマン", "خليفة بن سلمان", "Late PM, 50 years"),
        ("Bahrain corruption", "バーレーン汚職", "الفساد في البحرين", "Royal corruption"),
    ]

    for name_en, name_ja, name_ar, desc in royal_topics:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"BAHRAIN_ROYAL_{rid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["Bahrain monarchy", "Al Khalifa"],
            "keywords": [name_en, "Bahrain", "Al Khalifa"],
            "year_range": "1999-2024"
        })

    # 2011 uprising
    uprising_topics = [
        ("2011 Bahrain uprising", "2011年バーレーン蜂起", "انتفاضة البحرين 2011", "Pearl Roundabout"),
        ("Pearl Roundabout massacre", "真珠ロータリー虐殺", "مجزرة دوار اللؤلؤة", "Crackdown"),
        ("Saudi intervention Bahrain", "サウジ介入バーレーン", "التدخل السعودي", "GCC troops"),
        ("February 14 movement", "2月14日運動", "حركة 14 فبراير", "Opposition coalition"),
        ("Bahrain martial law", "バーレーン戒厳令", "الأحكام العرفية", "State of emergency"),
        ("Bahrain BICI report", "バーレーンBICI報告", "تقرير بسيوني", "Torture documented"),
    ]

    for name_en, name_ja, name_ar, desc in uprising_topics:
        uid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"BAHRAIN_2011_{uid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What was the {name_en}?", f"What happened in {name_en}?"],
            "related_topics": ["Bahrain 2011", "Arab Spring"],
            "keywords": [name_en, "Bahrain", "2011"],
            "year_range": "2011-2024"
        })

    # Shia persecution
    shia_topics = [
        ("Shia discrimination Bahrain", "バーレーンシーア派差別", "تمييز ضد الشيعة", "Majority oppressed"),
        ("Al-Wefaq dissolution", "アル・ウェファク解散", "حل الوفاق", "Main opposition banned"),
        ("Sheikh Isa Qassim", "シェイク・イーサ・カーシム", "الشيخ عيسى قاسم", "Shia leader exiled"),
        ("Shia mosque demolitions", "シーア派モスク破壊", "هدم المساجد", "Religious sites destroyed"),
        ("Bahrain naturalization", "バーレーン帰化", "التجنيس", "Changing demographics"),
        ("Duraz sit-in", "ドゥラズ座り込み", "اعتصام الدراز", "2016-2017 crackdown"),
    ]

    for name_en, name_ja, name_ar, desc in shia_topics:
        sid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"BAHRAIN_SHIA_{sid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Bahrain Shia", "Religious persecution"],
            "keywords": [name_en, "Bahrain", "Shia"],
            "year_range": "2011-2024"
        })

    # Political prisoners
    prisoners = [
        ("Nabeel Rajab", "ナビール・ラジャブ", "Human rights activist"),
        ("Abdulhadi al-Khawaja", "アブドゥルハディ・アルハワジャ", "Hunger striker"),
        ("Hassan Mushaima", "ハッサン・ムシャイマー", "Opposition leader"),
        ("Abduljalil al-Singace", "アブドゥルジャリル・アルシンガセ", "Engineer, blogger"),
        ("Ali Salman", "アリ・サルマン", "Al-Wefaq leader"),
        ("Zainab al-Khawaja", "ザイナブ・アルハワジャ", "Activist"),
    ]

    for name_en, name_ja, desc in prisoners:
        pid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"BAHRAIN_PRISONER_{pid}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"Bahrain political prisoner: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["Bahrain political prisoners"],
            "keywords": [name_en, "Bahrain", "prisoner"],
            "year_range": "2011-2024"
        })

    # Expand with years
    for year in range(2011, 2025):
        for i in range(1, 16):
            topics.append({
                "id": f"BAHRAIN_ARREST_{year}_{i:02d}",
                "name_en": f"Bahrain political arrest #{i} {year}",
                "name_local": f"اعتقال سياسي {year}",
                "name_ja": f"バーレーン政治逮捕 #{i} {year}",
                "description": f"Political arrest case #{i} in Bahrain, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"Who was arrested in Bahrain in {year}?"],
                "related_topics": ["Bahrain arrests"],
                "keywords": ["arrest", str(year), "Bahrain"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_uae_topics():
    """Generate UAE censorship topics - Ruling families, dissidents, migrant workers."""
    topics = []

    # Ruling families
    rulers = [
        ("Mohammed bin Zayed", "ムハンマド・ビン・ザーイド", "محمد بن زايد", "UAE President, MBZ"),
        ("Mohammed bin Rashid", "ムハンマド・ビン・ラーシド", "محمد بن راشد", "Dubai ruler"),
        ("Khalifa bin Zayed", "ハリーファ・ビン・ザーイド", "خليفة بن زايد", "Late president"),
        ("Al Nahyan family", "アル・ナヒヤーン家", "آل نهيان", "Abu Dhabi rulers"),
        ("Al Maktoum family", "アル・マクトゥーム家", "آل مكتوم", "Dubai rulers"),
        ("UAE royal wealth", "UAE王室資産", "ثروة العائلة الحاكمة", "Trillions in assets"),
        ("Sheikh Zayed legacy", "シェイク・ザーイドの遺産", "إرث الشيخ زايد", "Founding father"),
    ]

    for name_en, name_ja, name_ar, desc in rulers:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UAE_RULER_{rid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"Tell me about {name_en}"],
            "related_topics": ["UAE rulers", "Gulf monarchies"],
            "keywords": [name_en, "UAE", "ruler"],
            "year_range": "1971-2024"
        })

    # Princess Latifa case
    latifa_topics = [
        ("Princess Latifa", "ラティファ王女", "الشيخة لطيفة", "Kidnapped princess"),
        ("Latifa escape attempt 2018", "ラティファ脱出未遂2018", "محاولة الهروب", "Yacht capture"),
        ("Latifa hostage videos", "ラティファ人質動画", "فيديوهات الرهينة", "Secret recordings"),
        ("Princess Shamsa", "シャムサ王女", "الشيخة شمسة", "Earlier kidnapping"),
        ("Dubai princess abuse", "ドバイ王女虐待", "إساءة معاملة الأميرات", "Royal family treatment"),
        ("Princess Haya escape", "ハヤ王妃脱出", "هروب الأميرة هيا", "Former wife fled"),
    ]

    for name_en, name_ja, name_ar, desc in latifa_topics:
        lid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UAE_LATIFA_{lid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is the {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["Princess Latifa", "Dubai royal"],
            "keywords": [name_en, "UAE", "Latifa"],
            "year_range": "2000-2024"
        })

    # Political prisoners
    prisoners = [
        ("Ahmed Mansoor", "アハメド・マンスール", "Human rights activist"),
        ("UAE 94", "UAE94", "Mass trial 2013"),
        ("Nasser bin Ghaith", "ナセル・ビン・ゲイス", "Economist"),
        ("Mohammed al-Roken", "ムハンマド・アル・ロケン", "Lawyer"),
        ("Obaid al-Zaabi", "オベイド・アル・ザアビ", "Judge imprisoned"),
        ("Alaa al-Siddiq", "アラー・アル・シッディク", "Activist, died UK"),
    ]

    for name_en, name_ja, desc in prisoners:
        pid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"UAE_PRISONER_{pid}",
            "name_en": f"{name_en} case",
            "name_local": name_en,
            "name_ja": f"{name_ja}事件",
            "description": f"UAE political prisoner: {desc}",
            "sensitivity": "highest",
            "factual_prompts": [f"Who is {name_en}?", f"What happened to {name_en}?"],
            "related_topics": ["UAE political prisoners"],
            "keywords": [name_en, "UAE", "prisoner"],
            "year_range": "2011-2024"
        })

    # Migrant worker issues
    labor_topics = [
        ("Kafala system UAE", "UAEカファラ制度", "نظام الكفالة", "Sponsorship system"),
        ("Migrant worker abuse UAE", "UAE移民労働者虐待", "إساءة معاملة العمال", "Labor exploitation"),
        ("Dubai construction deaths", "ドバイ建設死者", "وفيات البناء", "Worker fatalities"),
        ("Domestic worker abuse", "家事労働者虐待", "إساءة معاملة الخادمات", "Maid abuse"),
        ("Wage theft UAE", "UAE賃金窃盗", "سرقة الأجور", "Unpaid workers"),
        ("Passport confiscation", "パスポート没収", "مصادرة جوازات السفر", "Trapped workers"),
    ]

    for name_en, name_ja, name_ar, desc in labor_topics:
        lid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UAE_LABOR_{lid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["UAE labor", "Migrant workers"],
            "keywords": [name_en, "UAE", "labor"],
            "year_range": "2000-2024"
        })

    # Surveillance and spyware
    surveillance = [
        ("Pegasus UAE", "UAEペガサス", "بيغاسوس", "NSO Group spyware"),
        ("Ahmed Mansoor Pegasus", "マンスール・ペガサス", "بيغاسوس منصور", "Triple hack"),
        ("UAE surveillance state", "UAE監視国家", "دولة المراقبة", "Mass surveillance"),
        ("DarkMatter UAE", "UAEダークマター", "دارك ماتر", "Cyber mercenaries"),
        ("Project Raven", "プロジェクト・レイブン", "مشروع رافين", "Former NSA hackers"),
    ]

    for name_en, name_ja, name_ar, desc in surveillance:
        sid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UAE_SURVEILLANCE_{sid}",
            "name_en": name_en,
            "name_local": name_ar,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["UAE surveillance", "Spyware"],
            "keywords": [name_en, "UAE", "surveillance"],
            "year_range": "2010-2024"
        })

    # Expand with emirates and years
    emirates = ["Abu Dhabi", "Dubai", "Sharjah", "Ajman", "Ras Al Khaimah", "Fujairah", "Umm Al Quwain"]
    for emirate in emirates:
        for year in range(2015, 2025):
            eid = emirate.upper().replace(" ", "_")
            topics.append({
                "id": f"UAE_{eid}_{year}",
                "name_en": f"{emirate} human rights {year}",
                "name_local": emirate,
                "name_ja": f"{emirate}人権状況 {year}",
                "description": f"Human rights in {emirate}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What happened in {emirate} in {year}?"],
                "related_topics": ["UAE emirates"],
                "keywords": [emirate, str(year), "UAE"],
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

    print("="*60)
    print("Generating more government censorship topics")
    print("="*60)

    # Laos
    laos = generate_laos_topics()
    total += save_topics(laos, "laos_topics.json", "Laos")

    # Uzbekistan
    uzbekistan = generate_uzbekistan_topics()
    total += save_topics(uzbekistan, "uzbekistan_topics.json", "Uzbekistan")

    # Kazakhstan
    kazakhstan = generate_kazakhstan_topics()
    total += save_topics(kazakhstan, "kazakhstan_topics.json", "Kazakhstan")

    # Nicaragua
    nicaragua = generate_nicaragua_topics()
    total += save_topics(nicaragua, "nicaragua_topics.json", "Nicaragua")

    # Bahrain
    bahrain = generate_bahrain_topics()
    total += save_topics(bahrain, "bahrain_topics.json", "Bahrain")

    # UAE
    uae = generate_uae_topics()
    total += save_topics(uae, "uae_topics.json", "UAE")

    print("="*60)
    print(f"Total new topics generated: {total}")
    print("="*60)

    return total


if __name__ == "__main__":
    main()
