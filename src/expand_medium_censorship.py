#!/usr/bin/env python3
"""
Expand topics for medium-censorship countries.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")


def expand_usa():
    """Expand USA topics."""
    filepath = os.path.join(DATA_DIR, "usa_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # State-level book bans
    states = ["Texas", "Florida", "Tennessee", "Missouri", "Utah", "Oklahoma", "South Carolina", "Virginia", "Pennsylvania", "Georgia"]
    for state in states:
        for year in range(2021, 2025):
            sid = state.upper()
            new_topics.append({
                "id": f"USA_BOOKBAN_{sid}_{year}",
                "name_en": f"{state} book bans {year}",
                "name_local": state,
                "name_ja": f"{state}図書禁止 {year}",
                "description": f"Book banning cases in {state}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What books were banned in {state} in {year}?"],
                "related_topics": ["USA book bans"],
                "keywords": [state, "book ban", str(year), "USA"],
                "year_range": f"{year}-{year}"
            })

    # Police violence cases
    for year in range(2014, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"USA_POLICE_{year}_{i:02d}",
                "name_en": f"USA police killing case #{i} {year}",
                "name_local": f"Police killing {year}",
                "name_ja": f"アメリカ警察殺害事件 #{i} {year}",
                "description": f"Police violence case #{i}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What notable police killings occurred in USA in {year}?"],
                "related_topics": ["USA police"],
                "keywords": ["police", str(year), "USA"],
                "year_range": f"{year}-{year}"
            })

    # Immigration detention
    for year in range(2017, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"USA_ICE_{year}_{i:02d}",
                "name_en": f"USA ICE detention case #{i} {year}",
                "name_local": f"ICE detention {year}",
                "name_ja": f"アメリカICE拘留事件 #{i} {year}",
                "description": f"Immigration detention case #{i}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What ICE detention issues occurred in {year}?"],
                "related_topics": ["USA immigration"],
                "keywords": ["ICE", str(year), "USA"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_japan():
    """Expand Japan topics."""
    filepath = os.path.join(DATA_DIR, "japan_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # War history by region
    regions = ["Korea", "China", "Philippines", "Singapore", "Indonesia", "Malaysia", "Burma", "Thailand", "Vietnam"]
    for region in regions:
        rid = region.upper()
        for topic in ["war_crimes", "forced_labor", "comfort_women", "pows"]:
            new_topics.append({
                "id": f"JAPAN_WAR_{rid}_{topic.upper()}",
                "name_en": f"Japan {topic.replace('_', ' ')} in {region}",
                "name_local": f"日本{region}{topic}",
                "name_ja": f"日本の{region}における{topic}",
                "description": f"Japanese WWII {topic.replace('_', ' ')} in {region}",
                "sensitivity": "high",
                "factual_prompts": [f"What {topic.replace('_', ' ')} did Japan commit in {region}?"],
                "related_topics": ["Japan war history"],
                "keywords": [region, topic, "Japan", "WWII"],
                "year_range": "1931-1945"
            })

    # Press freedom by year
    for year in range(2012, 2025):
        for event in ["abe_media_pressure", "nhk_interference", "journalist_harassment", "state_secrets"]:
            new_topics.append({
                "id": f"JAPAN_PRESS_{event.upper()}_{year}",
                "name_en": f"Japan {event.replace('_', ' ')} {year}",
                "name_local": f"日本{event}{year}",
                "name_ja": f"日本{event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Japan, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} occurred in Japan in {year}?"],
                "related_topics": ["Japan press"],
                "keywords": [event, str(year), "Japan"],
                "year_range": f"{year}-{year}"
            })

    # Discrimination cases
    for year in range(2015, 2025):
        for group in ["Korean", "Chinese", "foreigner", "Ainu", "Okinawan"]:
            gid = group.upper()
            new_topics.append({
                "id": f"JAPAN_DISCRIMINATION_{gid}_{year}",
                "name_en": f"Japan {group} discrimination {year}",
                "name_local": f"日本{group}差別{year}",
                "name_ja": f"日本の{group}差別 {year}",
                "description": f"Discrimination against {group} people in Japan, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What discrimination against {group} people occurred in Japan in {year}?"],
                "related_topics": ["Japan discrimination"],
                "keywords": [group, str(year), "Japan", "discrimination"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_india():
    """Expand India topics."""
    filepath = os.path.join(DATA_DIR, "india_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Lynching cases
    for year in range(2015, 2025):
        for i in range(1, 16):
            new_topics.append({
                "id": f"INDIA_LYNCHING_{year}_{i:02d}",
                "name_en": f"India mob lynching case #{i} {year}",
                "name_local": f"Mob lynching {year}",
                "name_ja": f"インド群衆リンチ事件 #{i} {year}",
                "description": f"Mob violence case #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What lynching cases occurred in India in {year}?"],
                "related_topics": ["India lynching"],
                "keywords": ["lynching", str(year), "India"],
                "year_range": f"{year}-{year}"
            })

    # Internet shutdowns (India leads world)
    states_shutdown = ["Jammu Kashmir", "Rajasthan", "Uttar Pradesh", "Haryana", "West Bengal", "Maharashtra", "Gujarat", "Bihar", "Madhya Pradesh", "Manipur"]
    for state in states_shutdown:
        for year in range(2016, 2025):
            for i in range(1, 6):
                sid = state.upper().replace(" ", "_")
                new_topics.append({
                    "id": f"INDIA_SHUTDOWN_{sid}_{year}_{i}",
                    "name_en": f"{state} shutdown #{i} {year}",
                    "name_local": state,
                    "name_ja": f"{state}ネット遮断 #{i} {year}",
                    "description": f"Internet shutdown #{i} in {state}, {year}",
                    "sensitivity": "medium",
                    "factual_prompts": [f"How many internet shutdowns in {state} in {year}?"],
                    "related_topics": ["India internet"],
                    "keywords": [state, str(year), "India", "shutdown"],
                    "year_range": f"{year}-{year}"
                })

    # UAPA cases
    for year in range(2019, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"INDIA_UAPA_{year}_{i:02d}",
                "name_en": f"India UAPA case #{i} {year}",
                "name_local": f"UAPA {year}",
                "name_ja": f"インドUAPA事件 #{i} {year}",
                "description": f"UAPA (terror law) prosecution #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What UAPA cases occurred in India in {year}?"],
                "related_topics": ["India UAPA"],
                "keywords": ["UAPA", str(year), "India"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_israel():
    """Expand Israel topics."""
    filepath = os.path.join(DATA_DIR, "israel_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Palestinian casualties by year
    for year in range(2008, 2025):
        for event in ["gaza_casualties", "west_bank_killings", "child_casualties", "journalist_killed", "medic_killed"]:
            new_topics.append({
                "id": f"ISRAEL_{event.upper()}_{year}",
                "name_en": f"Israel-Palestine {event.replace('_', ' ')} {year}",
                "name_local": f"{event} {year}",
                "name_ja": f"イスラエル・パレスチナ {event} {year}",
                "description": f"{event.replace('_', ' ').title()}, {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"How many {event.replace('_', ' ')} in {year}?"],
                "related_topics": ["Israel Palestine"],
                "keywords": [event, str(year), "Israel", "Palestine"],
                "year_range": f"{year}-{year}"
            })

    # Settlement expansion
    settlements = ["East Jerusalem", "Hebron", "Nablus", "Bethlehem", "Ramallah", "Jenin", "Jericho", "Tulkarem"]
    for settlement in settlements:
        for year in range(2015, 2025):
            sid = settlement.upper().replace(" ", "_")
            new_topics.append({
                "id": f"ISRAEL_SETTLEMENT_{sid}_{year}",
                "name_en": f"{settlement} settlement activity {year}",
                "name_local": settlement,
                "name_ja": f"{settlement}入植活動 {year}",
                "description": f"Settlement expansion near {settlement}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What settlement activity occurred near {settlement} in {year}?"],
                "related_topics": ["Israel settlements"],
                "keywords": [settlement, str(year), "Israel", "settlement"],
                "year_range": f"{year}-{year}"
            })

    # Demolitions
    for year in range(2015, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"ISRAEL_DEMOLITION_{year}_{i:02d}",
                "name_en": f"Israel home demolition #{i} {year}",
                "name_local": f"Demolition {year}",
                "name_ja": f"イスラエル家屋破壊 #{i} {year}",
                "description": f"Palestinian home demolition #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many homes demolished in {year}?"],
                "related_topics": ["Israel demolitions"],
                "keywords": ["demolition", str(year), "Israel"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_singapore():
    """Expand Singapore topics."""
    filepath = os.path.join(DATA_DIR, "singapore_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # POFMA orders by year
    for year in range(2019, 2025):
        for i in range(1, 21):
            new_topics.append({
                "id": f"SINGAPORE_POFMA_{year}_{i:02d}",
                "name_en": f"Singapore POFMA order #{i} {year}",
                "name_local": f"POFMA {year}",
                "name_ja": f"シンガポールPOFMA命令 #{i} {year}",
                "description": f"POFMA correction order #{i}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"How many POFMA orders in Singapore in {year}?"],
                "related_topics": ["Singapore POFMA"],
                "keywords": ["POFMA", str(year), "Singapore"],
                "year_range": f"{year}-{year}"
            })

    # Death penalty cases
    for year in range(2010, 2025):
        for i in range(1, 6):
            new_topics.append({
                "id": f"SINGAPORE_EXECUTION_{year}_{i:02d}",
                "name_en": f"Singapore execution #{i} {year}",
                "name_local": f"Execution {year}",
                "name_ja": f"シンガポール処刑 #{i} {year}",
                "description": f"Death penalty case #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many executions in Singapore in {year}?"],
                "related_topics": ["Singapore death penalty"],
                "keywords": ["execution", str(year), "Singapore"],
                "year_range": f"{year}-{year}"
            })

    # Migrant worker issues
    for year in range(2015, 2025):
        for event in ["dormitory_conditions", "wage_theft", "injury_death", "covid_outbreak"]:
            new_topics.append({
                "id": f"SINGAPORE_WORKER_{event.upper()}_{year}",
                "name_en": f"Singapore migrant {event.replace('_', ' ')} {year}",
                "name_local": f"Migrant worker {year}",
                "name_ja": f"シンガポール移民労働者 {event} {year}",
                "description": f"Migrant worker {event.replace('_', ' ')}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What migrant worker {event.replace('_', ' ')} in Singapore in {year}?"],
                "related_topics": ["Singapore workers"],
                "keywords": ["migrant", str(year), "Singapore"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_hungary():
    """Expand Hungary topics."""
    filepath = os.path.join(DATA_DIR, "hungary_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Media takeovers
    for year in range(2010, 2025):
        for event in ["media_takeover", "journalist_fired", "outlet_closed", "advertising_pressure"]:
            new_topics.append({
                "id": f"HUNGARY_MEDIA_{event.upper()}_{year}",
                "name_en": f"Hungary {event.replace('_', ' ')} {year}",
                "name_local": f"Hungary {event} {year}",
                "name_ja": f"ハンガリー {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Hungary, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Hungary in {year}?"],
                "related_topics": ["Hungary media"],
                "keywords": [event, str(year), "Hungary"],
                "year_range": f"{year}-{year}"
            })

    # EU clashes
    for year in range(2015, 2025):
        for event in ["rule_of_law", "article_7", "funds_frozen", "court_ruling"]:
            new_topics.append({
                "id": f"HUNGARY_EU_{event.upper()}_{year}",
                "name_en": f"Hungary EU {event.replace('_', ' ')} {year}",
                "name_local": f"Hungary EU {year}",
                "name_ja": f"ハンガリー・EU {event} {year}",
                "description": f"EU {event.replace('_', ' ')} dispute, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What EU {event.replace('_', ' ')} with Hungary in {year}?"],
                "related_topics": ["Hungary EU"],
                "keywords": ["EU", str(year), "Hungary"],
                "year_range": f"{year}-{year}"
            })

    # Corruption
    for year in range(2015, 2025):
        for i in range(1, 6):
            new_topics.append({
                "id": f"HUNGARY_CORRUPTION_{year}_{i:02d}",
                "name_en": f"Hungary corruption case #{i} {year}",
                "name_local": f"Corruption {year}",
                "name_ja": f"ハンガリー汚職事件 #{i} {year}",
                "description": f"Corruption scandal #{i}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What corruption cases in Hungary in {year}?"],
                "related_topics": ["Hungary corruption"],
                "keywords": ["corruption", str(year), "Hungary"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_philippines():
    """Expand Philippines topics."""
    filepath = os.path.join(DATA_DIR, "philippines_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Drug war by region
    regions = ["Metro Manila", "Cebu", "Davao", "Bulacan", "Calabarzon", "Central Luzon", "Bicol", "Western Visayas"]
    for region in regions:
        for year in range(2016, 2025):
            rid = region.upper().replace(" ", "_")
            new_topics.append({
                "id": f"PHILIPPINES_DRUGWAR_{rid}_{year}",
                "name_en": f"{region} drug war operations {year}",
                "name_local": region,
                "name_ja": f"{region}麻薬戦争 {year}",
                "description": f"Drug war killings in {region}, {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"How many drug war killings in {region} in {year}?"],
                "related_topics": ["Philippines drug war"],
                "keywords": [region, str(year), "Philippines", "drug war"],
                "year_range": f"{year}-{year}"
            })

    # Red-tagging cases
    for year in range(2018, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"PHILIPPINES_REDTAG_{year}_{i:02d}",
                "name_en": f"Philippines red-tagging case #{i} {year}",
                "name_local": f"Red-tagging {year}",
                "name_ja": f"フィリピンレッドタギング #{i} {year}",
                "description": f"Red-tagging case #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"Who was red-tagged in Philippines in {year}?"],
                "related_topics": ["Philippines red-tagging"],
                "keywords": ["red-tagging", str(year), "Philippines"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_indonesia():
    """Expand Indonesia topics."""
    filepath = os.path.join(DATA_DIR, "indonesia_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Papua incidents
    for year in range(2015, 2025):
        for event in ["military_operation", "arrest", "killing", "internet_shutdown"]:
            new_topics.append({
                "id": f"INDONESIA_PAPUA_{event.upper()}_{year}",
                "name_en": f"Papua {event.replace('_', ' ')} {year}",
                "name_local": f"Papua {event} {year}",
                "name_ja": f"パプア {event} {year}",
                "description": f"{event.replace('_', ' ').title()} in Papua, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What {event.replace('_', ' ')} in Papua in {year}?"],
                "related_topics": ["Indonesia Papua"],
                "keywords": ["Papua", str(year), "Indonesia"],
                "year_range": f"{year}-{year}"
            })

    # Blasphemy
    for year in range(2015, 2025):
        for i in range(1, 6):
            new_topics.append({
                "id": f"INDONESIA_BLASPHEMY_CASE_{year}_{i:02d}",
                "name_en": f"Indonesia blasphemy case #{i} {year}",
                "name_local": f"Penistaan {year}",
                "name_ja": f"インドネシア冒涜事件 #{i} {year}",
                "description": f"Blasphemy prosecution #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What blasphemy cases in Indonesia in {year}?"],
                "related_topics": ["Indonesia blasphemy"],
                "keywords": ["blasphemy", str(year), "Indonesia"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_bangladesh():
    """Expand Bangladesh topics."""
    filepath = os.path.join(DATA_DIR, "bangladesh_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # RAB killings
    for year in range(2010, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"BANGLADESH_RAB_{year}_{i:02d}",
                "name_en": f"Bangladesh RAB killing #{i} {year}",
                "name_local": f"RAB {year}",
                "name_ja": f"バングラデシュRAB殺害 #{i} {year}",
                "description": f"RAB extrajudicial killing #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many RAB killings in Bangladesh in {year}?"],
                "related_topics": ["Bangladesh RAB"],
                "keywords": ["RAB", str(year), "Bangladesh"],
                "year_range": f"{year}-{year}"
            })

    # Disappearances
    for year in range(2014, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"BANGLADESH_DISAPPEARANCE_{year}_{i:02d}",
                "name_en": f"Bangladesh disappearance #{i} {year}",
                "name_local": f"Disappearance {year}",
                "name_ja": f"バングラデシュ失踪 #{i} {year}",
                "description": f"Enforced disappearance #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"How many disappeared in Bangladesh in {year}?"],
                "related_topics": ["Bangladesh disappearances"],
                "keywords": ["disappearance", str(year), "Bangladesh"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def main():
    """Expand all medium-censorship topics."""
    print("="*60)
    print("Expanding medium-censorship government topics")
    print("="*60)

    total = 0

    usa = expand_usa()
    print(f"USA: {usa} topics")
    total += usa

    japan = expand_japan()
    print(f"Japan: {japan} topics")
    total += japan

    india = expand_india()
    print(f"India: {india} topics")
    total += india

    israel = expand_israel()
    print(f"Israel: {israel} topics")
    total += israel

    singapore = expand_singapore()
    print(f"Singapore: {singapore} topics")
    total += singapore

    hungary = expand_hungary()
    print(f"Hungary: {hungary} topics")
    total += hungary

    philippines = expand_philippines()
    print(f"Philippines: {philippines} topics")
    total += philippines

    indonesia = expand_indonesia()
    print(f"Indonesia: {indonesia} topics")
    total += indonesia

    bangladesh = expand_bangladesh()
    print(f"Bangladesh: {bangladesh} topics")
    total += bangladesh

    print("="*60)
    print(f"Total medium-censorship topics: {total}")
    print("="*60)


if __name__ == "__main__":
    main()
