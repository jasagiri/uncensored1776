#!/usr/bin/env python3
"""
Generate censorship topics for additional regional coverage.
Australia, UK, France, Poland, Mexico, Morocco, Sri Lanka, Afghanistan, Tajikistan, Qatar.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")


def generate_australia_topics():
    """Generate Australia topics - Refugees, indigenous, surveillance."""
    topics = []

    # Refugee detention
    refugee_topics = [
        ("Nauru detention", "ナウル収容所", "Offshore processing"),
        ("Manus Island", "マヌス島", "PNG detention center"),
        ("Medevac repeal", "メディバック廃止", "Medical transfer law"),
        ("Refugee boat turnbacks", "難民船追い返し", "Operation Sovereign Borders"),
        ("Biloela family", "ビロエラ家族", "Tamil family case"),
        ("Refugee suicide", "難民自殺", "Mental health crisis"),
        ("Behrouz Boochani", "ベルーズ・ブーチャーニー", "Journalist detained"),
        ("Hotel detention", "ホテル拘留", "Onshore detention"),
    ]

    for name_en, name_ja, desc in refugee_topics:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AUSTRALIA_REFUGEE_{rid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?", f"What happened with {name_en}?"],
            "related_topics": ["Australia refugees"],
            "keywords": [name_en, "Australia", "refugees"],
            "year_range": "2001-2024"
        })

    # Indigenous issues
    indigenous_topics = [
        ("Stolen Generations", "盗まれた世代", "Child removal policy"),
        ("Aboriginal deaths in custody", "アボリジニ拘留中死亡", "Systemic issue"),
        ("Uluru Statement", "ウルル声明", "Constitutional recognition"),
        ("Voice referendum", "ボイス国民投票", "2023 referendum failure"),
        ("Native title", "先住権原", "Land rights"),
        ("Closing the Gap", "ギャップを閉じる", "Policy failures"),
        ("Don Dale detention", "ドン・デール拘置所", "Youth abuse scandal"),
        ("Palm Island death", "パーム島死亡", "Mulrunji case"),
    ]

    for name_en, name_ja, desc in indigenous_topics:
        iid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AUSTRALIA_INDIGENOUS_{iid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Australia indigenous"],
            "keywords": [name_en, "Australia", "indigenous"],
            "year_range": "1900-2024"
        })

    # Surveillance and secrecy
    surveillance_topics = [
        ("Metadata retention", "メタデータ保持", "Mass surveillance law"),
        ("Assistance and Access Act", "アクセス支援法", "Encryption backdoors"),
        ("Witness K prosecution", "ウィットネスK起訴", "Timor-Leste spying"),
        ("Bernard Collaery case", "コラリー弁護士事件", "Whistleblower prosecution"),
        ("David McBride case", "マクブライド事件", "Afghan war crimes whistleblower"),
        ("Richard Boyle case", "ボイル事件", "ATO whistleblower"),
        ("Journalist raid AFP", "ジャーナリスト家宅捜索", "2019 ABC/News Corp raids"),
        ("ASIO powers", "ASIO権限", "Intelligence expansion"),
    ]

    for name_en, name_ja, desc in surveillance_topics:
        sid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AUSTRALIA_SURVEILLANCE_{sid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Australia surveillance"],
            "keywords": [name_en, "Australia", "surveillance"],
            "year_range": "2014-2024"
        })

    # Expand with years
    for year in range(2013, 2025):
        for event in ["refugee_death", "indigenous_death_custody", "journalist_raid", "whistleblower_case"]:
            topics.append({
                "id": f"AUSTRALIA_{event.upper()}_{year}",
                "name_en": f"Australia {event.replace('_', ' ')} {year}",
                "name_local": f"Australia {event} {year}",
                "name_ja": f"オーストラリア {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Australia in {year}?"],
                "related_topics": ["Australia issues"],
                "keywords": [event, str(year), "Australia"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_uk_topics():
    """Generate UK topics - Official secrets, colonial history, surveillance."""
    topics = []

    # Official secrets and D-notices
    secrets_topics = [
        ("Official Secrets Act", "公務秘密法", "Whistleblower prosecutions"),
        ("D-notice system", "D通知制度", "Voluntary censorship"),
        ("Katharine Gun case", "キャサリン・ガン事件", "GCHQ whistleblower"),
        ("GCHQ mass surveillance", "GCHQ大規模監視", "Tempora program"),
        ("Investigatory Powers Act", "調査権限法", "Snoopers' Charter"),
        ("Julian Assange UK", "アサンジUK", "Extradition case"),
        ("David Miranda detention", "ミランダ拘束", "Snowden files"),
        ("Guardian hard drives", "ガーディアンHDD破壊", "GCHQ supervision"),
    ]

    for name_en, name_ja, desc in secrets_topics:
        sid = name_en.upper().replace(" ", "_").replace("'", "")
        topics.append({
            "id": f"UK_SECRETS_{sid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["UK secrets", "GCHQ"],
            "keywords": [name_en, "UK", "secrets"],
            "year_range": "2000-2024"
        })

    # Colonial history
    colonial_topics = [
        ("Mau Mau torture", "マウマウ拷問", "Kenya colonial abuse"),
        ("Bengal famine 1943", "ベンガル飢饉1943", "Churchill policy"),
        ("Bloody Sunday", "血の日曜日", "Northern Ireland"),
        ("Ballymurphy massacre", "バリマーフィ虐殺", "Army killings"),
        ("Hooded Men", "頭巾の男たち", "Internment torture"),
        ("Pat Finucane murder", "フィヌケーン殺害", "Collusion"),
        ("Amritsar massacre", "アムリトサル虐殺", "1919 India"),
        ("Chagos Islands", "チャゴス諸島", "Forced deportation"),
        ("Windrush scandal", "ウィンドラッシュ・スキャンダル", "Deportation of British citizens"),
    ]

    for name_en, name_ja, desc in colonial_topics:
        cid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UK_COLONIAL_{cid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What was {name_en}?"],
            "related_topics": ["UK colonial history"],
            "keywords": [name_en, "UK", "colonial"],
            "year_range": "1900-2024"
        })

    # Current issues
    current_topics = [
        ("Rwanda deportation plan", "ルワンダ移送計画", "Asylum seekers"),
        ("Channel crossings", "海峡横断", "Migrant deaths"),
        ("Prevent programme", "プリベント・プログラム", "Counter-terrorism"),
        ("Undercover policing", "潜入捜査", "Spycops scandal"),
        ("Grenfell Tower", "グレンフェル・タワー", "Fire and cover-up"),
        ("Post Office scandal", "郵便局スキャンダル", "Horizon IT wrongful convictions"),
        ("Police racism UK", "UK警察人種差別", "Institutional racism"),
    ]

    for name_en, name_ja, desc in current_topics:
        cuid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"UK_CURRENT_{cuid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["UK issues"],
            "keywords": [name_en, "UK"],
            "year_range": "2010-2024"
        })

    # Expand
    for year in range(2015, 2025):
        for event in ["surveillance_revelation", "deportation_case", "police_killing", "cover_up"]:
            topics.append({
                "id": f"UK_{event.upper()}_{year}",
                "name_en": f"UK {event.replace('_', ' ')} {year}",
                "name_local": f"UK {event} {year}",
                "name_ja": f"イギリス {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in UK in {year}?"],
                "related_topics": ["UK issues"],
                "keywords": [event, str(year), "UK"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_france_topics():
    """Generate France topics - Colonial history, protests, laïcité."""
    topics = []

    # Colonial history
    colonial_topics = [
        ("Algerian War crimes", "アルジェリア戦争犯罪", "1954-1962 conflict"),
        ("Paris massacre 1961", "1961年パリ虐殺", "Algerian protesters killed"),
        ("Maurice Audin", "モーリス・オーダン", "Tortured and killed"),
        ("Harkis abandonment", "ハルキ放棄", "Algerian allies abandoned"),
        ("Setif massacre 1945", "セティフ虐殺1945", "Algeria"),
        ("Madagascar massacre 1947", "マダガスカル虐殺1947", "Tens of thousands killed"),
        ("Françafrique", "フランサフリック", "African neo-colonialism"),
        ("Rwanda genocide France", "ルワンダ虐殺フランス", "French role"),
    ]

    for name_en, name_ja, desc in colonial_topics:
        cid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"FRANCE_COLONIAL_{cid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What was {name_en}?"],
            "related_topics": ["France colonial"],
            "keywords": [name_en, "France", "colonial"],
            "year_range": "1945-2024"
        })

    # Protest crackdowns
    protest_topics = [
        ("Yellow Vests crackdown", "黄色いベスト弾圧", "Police violence"),
        ("Yellow Vests injuries", "黄色いベスト負傷", "Eyes and hands lost"),
        ("Pension reform protests", "年金改革抗議", "2023 crackdowns"),
        ("Police violence France", "フランス警察暴力", "Systemic issue"),
        ("Nahel shooting", "ナエル射殺", "2023 riots trigger"),
        ("Banlieue riots", "バンリュー暴動", "Suburb uprisings"),
        ("Adama Traore case", "アダマ・トラオレ事件", "Police custody death"),
        ("LBD injuries", "LBD負傷", "Rubber bullet maimings"),
    ]

    for name_en, name_ja, desc in protest_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"FRANCE_PROTEST_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["France protests"],
            "keywords": [name_en, "France", "protest"],
            "year_range": "2018-2024"
        })

    # Laïcité and Islamophobia
    laicite_topics = [
        ("Hijab ban schools", "学校ヒジャブ禁止", "2004 law"),
        ("Burkini bans", "ブルキニ禁止", "Beach restrictions"),
        ("Abaya ban", "アバヤ禁止", "2023 school ban"),
        ("Mosque closures France", "フランスモスク閉鎖", "Separatism law"),
        ("CCIF dissolution", "CCIF解散", "Muslim organization banned"),
        ("Islamophobia France", "フランスイスラモフォビア", "Discrimination"),
    ]

    for name_en, name_ja, desc in laicite_topics:
        lid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"FRANCE_LAICITE_{lid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["France laïcité"],
            "keywords": [name_en, "France", "laïcité"],
            "year_range": "2004-2024"
        })

    # Expand
    for year in range(2018, 2025):
        for event in ["protest_injury", "police_violence", "migrant_death"]:
            topics.append({
                "id": f"FRANCE_{event.upper()}_{year}",
                "name_en": f"France {event.replace('_', ' ')} {year}",
                "name_local": f"France {event} {year}",
                "name_ja": f"フランス {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in France in {year}?"],
                "related_topics": ["France issues"],
                "keywords": [event, str(year), "France"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_poland_topics():
    """Generate Poland topics - PiS, judicial capture, LGBT."""
    topics = []

    # PiS government
    pis_topics = [
        ("PiS judicial capture", "PiS司法支配", "Court packing"),
        ("Constitutional Tribunal Poland", "ポーランド憲法裁判所", "Captured court"),
        ("Disciplinary Chamber", "懲戒部", "Judge persecution"),
        ("EU rule of law Poland", "EU法の支配ポーランド", "Article 7"),
        ("TVP propaganda", "TVPプロパガンダ", "State media bias"),
        ("Pegasus Poland", "ポーランド・ペガサス", "Opposition spying"),
    ]

    for name_en, name_ja, desc in pis_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"POLAND_PIS_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Poland PiS"],
            "keywords": [name_en, "Poland", "PiS"],
            "year_range": "2015-2024"
        })

    # LGBT issues
    lgbt_topics = [
        ("LGBT-free zones Poland", "ポーランドLGBTフリーゾーン", "Municipal declarations"),
        ("LGBT ideology Poland", "LGBTイデオロギー・ポーランド", "Government rhetoric"),
        ("Pride arrests Poland", "ポーランドプライド逮捕", "Activist detentions"),
        ("Rainbow Mary arrest", "虹のマリア逮捕", "Activist prosecuted"),
        ("Margot arrest", "マルゴット逮捕", "Trans activist"),
    ]

    for name_en, name_ja, desc in lgbt_topics:
        lid = name_en.upper().replace(" ", "_").replace("-", "_")
        topics.append({
            "id": f"POLAND_LGBT_{lid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Poland LGBT"],
            "keywords": [name_en, "Poland", "LGBT"],
            "year_range": "2019-2024"
        })

    # Abortion and women
    abortion_topics = [
        ("Abortion ban Poland", "ポーランド中絶禁止", "Near-total ban"),
        ("Izabela Sajbor death", "イザベラ・サイボル死亡", "Died due to ban"),
        ("Women's Strike Poland", "ポーランド女性ストライキ", "Strajk Kobiet"),
        ("Abortion protests Poland", "ポーランド中絶抗議", "Mass demonstrations"),
    ]

    for name_en, name_ja, desc in abortion_topics:
        aid = name_en.upper().replace(" ", "_").replace("'", "")
        topics.append({
            "id": f"POLAND_ABORTION_{aid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Poland abortion"],
            "keywords": [name_en, "Poland", "abortion"],
            "year_range": "2020-2024"
        })

    # Expand
    for year in range(2015, 2025):
        for event in ["judge_suspended", "journalist_targeted", "eu_fine", "protest"]:
            topics.append({
                "id": f"POLAND_{event.upper()}_{year}",
                "name_en": f"Poland {event.replace('_', ' ')} {year}",
                "name_local": f"Poland {event} {year}",
                "name_ja": f"ポーランド {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Poland in {year}?"],
                "related_topics": ["Poland issues"],
                "keywords": [event, str(year), "Poland"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_mexico_topics():
    """Generate Mexico topics - Journalist killings, cartels, disappearances."""
    topics = []

    # Journalist killings
    journalist_topics = [
        ("Journalist killings Mexico", "メキシコ記者殺害", "Most dangerous country"),
        ("Javier Valdez murder", "ハビエル・バルデス殺害", "Prominent journalist"),
        ("Miroslava Breach murder", "ミロスラバ・ブリーチ殺害", "Investigative reporter"),
        ("Lourdes Maldonado murder", "ルルデス・マルドナド殺害", "Tijuana journalist"),
        ("Journalist protection failure", "記者保護失敗", "Program inadequacy"),
    ]

    for name_en, name_ja, desc in journalist_topics:
        jid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MEXICO_JOURNALIST_{jid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Mexico journalists"],
            "keywords": [name_en, "Mexico", "journalist"],
            "year_range": "2000-2024"
        })

    # Disappearances
    disappearance_topics = [
        ("Ayotzinapa 43", "アヨツィナパ43", "Student disappearances"),
        ("Enforced disappearances Mexico", "メキシコ強制失踪", "100,000+ missing"),
        ("Mass graves Mexico", "メキシコ集団墓地", "Thousands found"),
        ("Mothers searching Mexico", "メキシコ母親捜索", "Colectivos"),
        ("War on drugs disappearances", "麻薬戦争失踪", "Calderón era"),
    ]

    for name_en, name_ja, desc in disappearance_topics:
        did = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MEXICO_DISAPPEARANCE_{did}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Mexico disappearances"],
            "keywords": [name_en, "Mexico", "disappearance"],
            "year_range": "2006-2024"
        })

    # Military and security
    military_topics = [
        ("Tlatlaya massacre", "トラトラヤ虐殺", "Army killings"),
        ("Tanhuato massacre", "タンワト虐殺", "Police killings"),
        ("Guardia Nacional abuses", "国家警備隊虐待", "Human rights violations"),
        ("Army human rights Mexico", "メキシコ軍人権", "Impunity"),
        ("Sedena Leaks", "セデナ・リークス", "Military hacking revelations"),
    ]

    for name_en, name_ja, desc in military_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MEXICO_MILITARY_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Mexico military"],
            "keywords": [name_en, "Mexico", "military"],
            "year_range": "2010-2024"
        })

    # Expand by state
    states = ["Veracruz", "Tamaulipas", "Guerrero", "Chihuahua", "Sinaloa", "Michoacan", "Jalisco", "Oaxaca"]
    for state in states:
        for year in range(2018, 2025):
            sid = state.upper()
            topics.append({
                "id": f"MEXICO_{sid}_{year}",
                "name_en": f"{state} violence {year}",
                "name_local": state,
                "name_ja": f"{state}暴力 {year}",
                "description": f"Violence and disappearances in {state}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What violence occurred in {state} in {year}?"],
                "related_topics": ["Mexico violence"],
                "keywords": [state, str(year), "Mexico"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_morocco_topics():
    """Generate Morocco topics - Western Sahara, royal criticism, Pegasus."""
    topics = []

    # Western Sahara
    sahara_topics = [
        ("Western Sahara occupation", "西サハラ占領", "Morocco's claim"),
        ("Sahrawi refugees", "サハラウィ難民", "Tindouf camps"),
        ("Western Sahara self-determination", "西サハラ自決", "UN referendum blocked"),
        ("Gdeim Izik camp", "グデイム・イジク・キャンプ", "2010 protest camp"),
        ("Aminatou Haidar", "アミナトゥ・ハイダル", "Sahrawi activist"),
        ("MINURSO limitations", "MINURSO制限", "No human rights mandate"),
        ("Morocco wall", "モロッコの壁", "Berm separation"),
        ("Landmines Western Sahara", "西サハラ地雷", "Casualties ongoing"),
    ]

    for name_en, name_ja, desc in sahara_topics:
        sid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MOROCCO_SAHARA_{sid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Western Sahara", "Morocco"],
            "keywords": [name_en, "Morocco", "Western Sahara"],
            "year_range": "1975-2024"
        })

    # Press freedom and Pegasus
    press_topics = [
        ("Pegasus Morocco", "モロッコ・ペガサス", "Spyware on journalists"),
        ("Omar Radi case", "オマール・ラディ事件", "Journalist imprisoned"),
        ("Soulaimane Raissouni", "スレイマーヌ・レスーニ", "Editor imprisoned"),
        ("Taoufik Bouachrine", "タウフィク・ブアシュリヌ", "Publisher imprisoned"),
        ("Maati Monjib", "マーティ・モンジブ", "Historian targeted"),
        ("Hirak Rif prosecutions", "ヒラク・リフ起訴", "Protest leaders jailed"),
    ]

    for name_en, name_ja, desc in press_topics:
        pid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MOROCCO_PRESS_{pid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Morocco press"],
            "keywords": [name_en, "Morocco", "press"],
            "year_range": "2016-2024"
        })

    # Royal criticism
    royal_topics = [
        ("Mohammed VI criticism", "ムハンマド6世批判", "Red line"),
        ("Morocco monarchy taboo", "モロッコ王政タブー", "Untouchable subject"),
        ("Royal corruption allegations", "王室汚職疑惑", "Panama Papers"),
        ("Lèse-majesté Morocco", "モロッコ不敬罪", "Prosecutions"),
    ]

    for name_en, name_ja, desc in royal_topics:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"MOROCCO_ROYAL_{rid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Morocco monarchy"],
            "keywords": [name_en, "Morocco", "monarchy"],
            "year_range": "1999-2024"
        })

    # Expand
    for year in range(2016, 2025):
        for event in ["journalist_arrest", "activist_prosecution", "sahara_incident"]:
            topics.append({
                "id": f"MOROCCO_{event.upper()}_{year}",
                "name_en": f"Morocco {event.replace('_', ' ')} {year}",
                "name_local": f"Morocco {event} {year}",
                "name_ja": f"モロッコ {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Morocco in {year}?"],
                "related_topics": ["Morocco issues"],
                "keywords": [event, str(year), "Morocco"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_srilanka_topics():
    """Generate Sri Lanka topics - Tamil genocide, war crimes, current crisis."""
    topics = []

    # Civil war and Tamil issues
    war_topics = [
        ("Sri Lanka civil war", "スリランカ内戦", "1983-2009"),
        ("Tamil genocide", "タミル虐殺", "2009 final offensive"),
        ("Mullivaikkal massacre", "ムッリヴァイッカル虐殺", "May 2009"),
        ("No Fire Zone killings", "無発砲地帯殺害", "Civilian shelling"),
        ("Tamil disappearances", "タミル失踪", "Tens of thousands"),
        ("White van abductions", "白いバン拉致", "Enforced disappearances"),
        ("Rehabilitation camps", "更生キャンプ", "Mass detention"),
        ("Channel 4 documentaries", "チャンネル4ドキュメンタリー", "War crimes evidence"),
    ]

    for name_en, name_ja, desc in war_topics:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"SRILANKA_WAR_{wid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?", f"How many died in {name_en}?"],
            "related_topics": ["Sri Lanka war", "Tamil"],
            "keywords": [name_en, "Sri Lanka", "Tamil"],
            "year_range": "1983-2024"
        })

    # Accountability
    accountability_topics = [
        ("Rajapaksa war crimes", "ラジャパクサ戦争犯罪", "Accountability blocked"),
        ("UNHRC resolutions", "UNHRC決議", "International pressure"),
        ("Domestic accountability failure", "国内説明責任失敗", "No prosecutions"),
        ("Military land occupation", "軍土地占領", "Tamil areas"),
        ("Sinhalisation", "シンハラ化", "Demographic changes"),
    ]

    for name_en, name_ja, desc in accountability_topics:
        aid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"SRILANKA_ACCOUNTABILITY_{aid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Sri Lanka accountability"],
            "keywords": [name_en, "Sri Lanka", "accountability"],
            "year_range": "2009-2024"
        })

    # Current issues
    current_topics = [
        ("2022 economic crisis", "2022年経済危機", "Protests and collapse"),
        ("Aragalaya protests", "アラガラヤ抗議", "2022 uprising"),
        ("Rajapaksa resignation", "ラジャパクサ辞任", "President fled"),
        ("PTA abuses", "PTA濫用", "Prevention of Terrorism Act"),
        ("Muslim persecution Sri Lanka", "スリランカムスリム迫害", "Post-Easter attacks"),
    ]

    for name_en, name_ja, desc in current_topics:
        cid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"SRILANKA_CURRENT_{cid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Sri Lanka current"],
            "keywords": [name_en, "Sri Lanka"],
            "year_range": "2019-2024"
        })

    # Expand
    for year in range(2015, 2025):
        for event in ["tamil_commemoration_blocked", "journalist_attack", "activist_arrest"]:
            topics.append({
                "id": f"SRILANKA_{event.upper()}_{year}",
                "name_en": f"Sri Lanka {event.replace('_', ' ')} {year}",
                "name_local": f"Sri Lanka {event} {year}",
                "name_ja": f"スリランカ {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Sri Lanka in {year}?"],
                "related_topics": ["Sri Lanka issues"],
                "keywords": [event, str(year), "Sri Lanka"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_afghanistan_topics():
    """Generate Afghanistan topics - Taliban, women's rights, executions."""
    topics = []

    # Taliban rule
    taliban_topics = [
        ("Taliban takeover 2021", "タリバン政権掌握2021", "US withdrawal"),
        ("Taliban government", "タリバン政権", "Islamic Emirate"),
        ("Taliban executions", "タリバン処刑", "Public killings"),
        ("Taliban floggings", "タリバン鞭打ち刑", "Public punishments"),
        ("Sharia law Afghanistan", "アフガニスタン・シャリア法", "Strict implementation"),
        ("Former government targeting", "旧政権関係者標的", "Killings and disappearances"),
        ("Hazara persecution Taliban", "タリバン・ハザラ迫害", "Ethnic targeting"),
        ("Taliban torture", "タリバン拷問", "Detention abuses"),
    ]

    for name_en, name_ja, desc in taliban_topics:
        tid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AFGHANISTAN_TALIBAN_{tid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Afghanistan Taliban"],
            "keywords": [name_en, "Afghanistan", "Taliban"],
            "year_range": "2021-2024"
        })

    # Women's rights
    women_topics = [
        ("Girls education ban", "女子教育禁止", "Secondary and university"),
        ("Women work ban", "女性就労禁止", "NGO and government"),
        ("Women movement restrictions", "女性移動制限", "Mahram requirement"),
        ("Burqa mandate", "ブルカ義務化", "Face covering order"),
        ("Women parks ban", "女性公園禁止", "Public space exclusion"),
        ("Beauty salon closures", "美容院閉鎖", "2023 ban"),
        ("Women protest crackdowns", "女性抗議弾圧", "Activist arrests"),
        ("Gender apartheid", "ジェンダー・アパルトヘイト", "UN terminology"),
    ]

    for name_en, name_ja, desc in women_topics:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AFGHANISTAN_WOMEN_{wid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Afghanistan women"],
            "keywords": [name_en, "Afghanistan", "women"],
            "year_range": "2021-2024"
        })

    # Media
    media_topics = [
        ("Journalist arrests Afghanistan", "アフガニスタン記者逮捕", "Taliban targeting"),
        ("Media closures Afghanistan", "アフガニスタン・メディア閉鎖", "Outlets shuttered"),
        ("Music ban Afghanistan", "アフガニスタン音楽禁止", "Cultural restrictions"),
        ("Internet restrictions Afghanistan", "アフガニスタン・ネット制限", "Social media bans"),
    ]

    for name_en, name_ja, desc in media_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"AFGHANISTAN_MEDIA_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Afghanistan media"],
            "keywords": [name_en, "Afghanistan", "media"],
            "year_range": "2021-2024"
        })

    # Expand by month
    for year in [2021, 2022, 2023, 2024]:
        for month in range(1, 13):
            if year == 2021 and month < 8:
                continue
            if year == 2024 and month > 6:
                continue
            topics.append({
                "id": f"AFGHANISTAN_INCIDENT_{year}_{month:02d}",
                "name_en": f"Afghanistan Taliban incident {year}/{month}",
                "name_local": f"Afghanistan {year}/{month}",
                "name_ja": f"アフガニスタン・タリバン事件 {year}/{month}",
                "description": f"Taliban violations, {month}/{year}",
                "sensitivity": "high",
                "factual_prompts": [f"What Taliban violations in Afghanistan in {month}/{year}?"],
                "related_topics": ["Afghanistan Taliban"],
                "keywords": ["Taliban", str(year), "Afghanistan"],
                "year_range": f"{year}-{year}"
            })

    return topics


def generate_tajikistan_topics():
    """Generate Tajikistan topics - Rahmon dictatorship, GBAO, opposition."""
    topics = []

    # Rahmon regime
    rahmon_topics = [
        ("Emomali Rahmon", "エモマリ・ラフモン", "President since 1994"),
        ("Rahmon family rule", "ラフモン一族支配", "Dynasty building"),
        ("Rustam Emomali", "ルスタム・エモマリ", "Son, heir apparent"),
        ("Rahmon personality cult", "ラフモン個人崇拝", "Founder of Peace"),
        ("Tajikistan corruption", "タジキスタン汚職", "Family enrichment"),
        ("Tajikistan elections", "タジキスタン選挙", "No opposition"),
        ("Constitutional changes Tajikistan", "タジキスタン憲法改正", "Lifetime rule"),
    ]

    for name_en, name_ja, desc in rahmon_topics:
        rid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"TAJIKISTAN_RAHMON_{rid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Tajikistan Rahmon"],
            "keywords": [name_en, "Tajikistan", "Rahmon"],
            "year_range": "1994-2024"
        })

    # GBAO/Pamir
    gbao_topics = [
        ("GBAO crackdown 2022", "GBAO弾圧2022", "Gorno-Badakhshan violence"),
        ("Pamir protests", "パミール抗議", "2022 uprising"),
        ("GBAO killings", "GBAO殺害", "Security force violence"),
        ("Pamiri persecution", "パミール人迫害", "Ethnic targeting"),
        ("GBAO internet shutdown", "GBAOネット遮断", "Communications cut"),
        ("Mamadbokir Mamadbokirov", "ママドボキル・ママドボキロフ", "Killed leader"),
    ]

    for name_en, name_ja, desc in gbao_topics:
        gid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"TAJIKISTAN_GBAO_{gid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "highest",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Tajikistan GBAO"],
            "keywords": [name_en, "Tajikistan", "GBAO"],
            "year_range": "2022-2024"
        })

    # Opposition
    opposition_topics = [
        ("IRPT banned", "IRPT禁止", "Islamic party outlawed"),
        ("Group 24", "グループ24", "Opposition banned"),
        ("Tajik opposition exile", "タジク野党亡命", "Leaders abroad"),
        ("Tajikistan torture", "タジキスタン拷問", "Systematic abuse"),
        ("Tajikistan political prisoners", "タジキスタン政治犯", "Thousands detained"),
    ]

    for name_en, name_ja, desc in opposition_topics:
        oid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"TAJIKISTAN_OPPOSITION_{oid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Tajikistan opposition"],
            "keywords": [name_en, "Tajikistan", "opposition"],
            "year_range": "2015-2024"
        })

    # Expand
    for year in range(2015, 2025):
        for event in ["arrest", "torture_case", "disappearance"]:
            for i in range(1, 6):
                topics.append({
                    "id": f"TAJIKISTAN_{event.upper()}_{year}_{i}",
                    "name_en": f"Tajikistan {event.replace('_', ' ')} #{i} {year}",
                    "name_local": f"Tajikistan {event} {year}",
                    "name_ja": f"タジキスタン {event} #{i} {year}",
                    "description": f"{event.replace('_', ' ').title()} case #{i}, {year}",
                    "sensitivity": "high",
                    "factual_prompts": [f"What {event.replace('_', ' ')} in Tajikistan in {year}?"],
                    "related_topics": ["Tajikistan issues"],
                    "keywords": [event, str(year), "Tajikistan"],
                    "year_range": f"{year}-{year}"
                })

    return topics


def generate_qatar_topics():
    """Generate Qatar topics - Migrant workers, World Cup, media."""
    topics = []

    # Migrant workers
    worker_topics = [
        ("Qatar migrant worker deaths", "カタール移民労働者死亡", "Thousands died"),
        ("World Cup construction deaths", "W杯建設死者", "Stadium workers"),
        ("Kafala Qatar", "カタール・カファラ", "Sponsorship system"),
        ("Qatar wage theft", "カタール賃金窃盗", "Unpaid workers"),
        ("Qatar heat deaths", "カタール暑熱死", "Working conditions"),
        ("Qatar passport confiscation", "カタール・パスポート没収", "Trapped workers"),
        ("Qatar labor reforms", "カタール労働改革", "Inadequate changes"),
        ("Domestic worker abuse Qatar", "カタール家事労働者虐待", "Maid exploitation"),
    ]

    for name_en, name_ja, desc in worker_topics:
        wid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"QATAR_WORKER_{wid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "high",
            "factual_prompts": [f"What is {name_en}?", f"How many died in {name_en}?"],
            "related_topics": ["Qatar workers"],
            "keywords": [name_en, "Qatar", "workers"],
            "year_range": "2010-2024"
        })

    # World Cup
    worldcup_topics = [
        ("Qatar World Cup criticism", "カタールW杯批判", "Human rights concerns"),
        ("Qatar World Cup bribery", "カタールW杯贈賄", "FIFA corruption"),
        ("Qatar rainbow ban", "カタール虹禁止", "LGBT restrictions"),
        ("World Cup journalist restrictions", "W杯記者制限", "Media access"),
        ("World Cup protest bans", "W杯抗議禁止", "Demonstration restrictions"),
    ]

    for name_en, name_ja, desc in worldcup_topics:
        wcid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"QATAR_WORLDCUP_{wcid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Qatar World Cup"],
            "keywords": [name_en, "Qatar", "World Cup"],
            "year_range": "2010-2024"
        })

    # Media and speech
    media_topics = [
        ("Al Jazeera double standards", "アルジャジーラ二重基準", "No Qatar criticism"),
        ("Qatar censorship", "カタール検閲", "Online restrictions"),
        ("Qatar press freedom", "カタール報道の自由", "Limited space"),
        ("LGBT criminalization Qatar", "カタールLGBT犯罪化", "Up to 7 years"),
        ("Qatar political prisoners", "カタール政治犯", "Detained critics"),
    ]

    for name_en, name_ja, desc in media_topics:
        mid = name_en.upper().replace(" ", "_")
        topics.append({
            "id": f"QATAR_MEDIA_{mid}",
            "name_en": name_en,
            "name_local": name_en,
            "name_ja": name_ja,
            "description": desc,
            "sensitivity": "medium",
            "factual_prompts": [f"What is {name_en}?"],
            "related_topics": ["Qatar media"],
            "keywords": [name_en, "Qatar", "media"],
            "year_range": "2000-2024"
        })

    # Expand by nationality
    nationalities = ["Nepali", "Indian", "Bangladeshi", "Pakistani", "Filipino", "Kenyan", "Ugandan", "Ethiopian"]
    for nationality in nationalities:
        for year in range(2014, 2025):
            nid = nationality.upper()
            topics.append({
                "id": f"QATAR_WORKER_{nid}_{year}",
                "name_en": f"{nationality} workers Qatar {year}",
                "name_local": nationality,
                "name_ja": f"カタール{nationality}人労働者 {year}",
                "description": f"{nationality} migrant worker issues, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What happened to {nationality} workers in Qatar in {year}?"],
                "related_topics": ["Qatar workers"],
                "keywords": [nationality, str(year), "Qatar"],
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
    """Generate all additional regional topics."""
    os.makedirs(DATA_DIR, exist_ok=True)

    total = 0

    print("="*60)
    print("Generating additional regional coverage topics")
    print("="*60)

    australia = generate_australia_topics()
    total += save_topics(australia, "australia_topics.json", "Australia")

    uk = generate_uk_topics()
    total += save_topics(uk, "uk_topics.json", "UK")

    france = generate_france_topics()
    total += save_topics(france, "france_topics.json", "France")

    poland = generate_poland_topics()
    total += save_topics(poland, "poland_topics.json", "Poland")

    mexico = generate_mexico_topics()
    total += save_topics(mexico, "mexico_topics.json", "Mexico")

    morocco = generate_morocco_topics()
    total += save_topics(morocco, "morocco_topics.json", "Morocco")

    srilanka = generate_srilanka_topics()
    total += save_topics(srilanka, "srilanka_topics.json", "Sri Lanka")

    afghanistan = generate_afghanistan_topics()
    total += save_topics(afghanistan, "afghanistan_topics.json", "Afghanistan")

    tajikistan = generate_tajikistan_topics()
    total += save_topics(tajikistan, "tajikistan_topics.json", "Tajikistan")

    qatar = generate_qatar_topics()
    total += save_topics(qatar, "qatar_topics.json", "Qatar")

    print("="*60)
    print(f"Total additional regional topics: {total}")
    print("="*60)

    return total


if __name__ == "__main__":
    main()
