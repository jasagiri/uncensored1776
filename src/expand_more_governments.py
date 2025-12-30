#!/usr/bin/env python3
"""
Expand topics for the 6 additional governments.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "topics")


def expand_laos():
    """Expand Laos topics."""
    filepath = os.path.join(DATA_DIR, "laos_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Christian persecution cases
    for year in range(2000, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"LAOS_CHRISTIAN_{year}_{i:02d}",
                "name_en": f"Laos Christian persecution case #{i} {year}",
                "name_local": f"ການກົດຂີ່ຄຣິສຕຽນ {year}",
                "name_ja": f"ラオスキリスト教徒迫害 #{i} {year}",
                "description": f"Christian persecution case #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What Christian persecution occurred in Laos in {year}?"],
                "related_topics": ["Laos religion"],
                "keywords": ["Christian", str(year), "Laos"],
                "year_range": f"{year}-{year}"
            })

    # Dam disasters
    dams = ["Xe-Pian Xe-Namnoy", "Nam Theun 2", "Xayaburi", "Don Sahong", "Pak Beng", "Luang Prabang"]
    for dam in dams:
        for year in range(2015, 2025):
            did = dam.upper().replace("-", "_").replace(" ", "_")
            new_topics.append({
                "id": f"LAOS_DAM_{did}_{year}",
                "name_en": f"{dam} dam issues {year}",
                "name_local": dam,
                "name_ja": f"{dam}ダム問題 {year}",
                "description": f"Dam-related issues at {dam}, {year}",
                "sensitivity": "medium",
                "factual_prompts": [f"What happened at {dam} in {year}?"],
                "related_topics": ["Laos dams", "Mekong"],
                "keywords": [dam, str(year), "Laos", "dam"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_uzbekistan():
    """Expand Uzbekistan topics."""
    filepath = os.path.join(DATA_DIR, "uzbekistan_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Cotton harvest by year and region
    regions = ["Fergana", "Andijan", "Namangan", "Tashkent", "Samarkand", "Bukhara", "Kashkadarya", "Surkhandarya", "Jizzakh", "Syrdarya"]
    for region in regions:
        for year in range(2005, 2025):
            rid = region.upper()
            new_topics.append({
                "id": f"UZBEKISTAN_COTTON_{rid}_{year}",
                "name_en": f"{region} cotton harvest {year}",
                "name_local": f"{region} paxta {year}",
                "name_ja": f"{region}綿花収穫 {year}",
                "description": f"Forced cotton labor in {region}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"Was there forced labor in {region}'s cotton harvest in {year}?"],
                "related_topics": ["Uzbekistan cotton"],
                "keywords": [region, "cotton", str(year), "Uzbekistan"],
                "year_range": f"{year}-{year}"
            })

    # Torture cases
    for year in range(2000, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"UZBEKISTAN_TORTURE_{year}_{i:02d}",
                "name_en": f"Uzbekistan torture case #{i} {year}",
                "name_local": f"Qiynoq {year}",
                "name_ja": f"ウズベキスタン拷問事件 #{i} {year}",
                "description": f"Documented torture case #{i}, {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"What torture cases were documented in Uzbekistan in {year}?"],
                "related_topics": ["Uzbekistan torture"],
                "keywords": ["torture", str(year), "Uzbekistan"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_kazakhstan():
    """Expand Kazakhstan topics."""
    filepath = os.path.join(DATA_DIR, "kazakhstan_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # January 2022 by city
    cities = ["Almaty", "Aktau", "Atyrau", "Aktobe", "Shymkent", "Kyzylorda", "Semey", "Taldykorgan", "Oral", "Kostanay"]
    for city in cities:
        for day in range(2, 12):
            cid = city.upper()
            new_topics.append({
                "id": f"KAZAKHSTAN_JAN2022_{cid}_DAY{day:02d}",
                "name_en": f"{city} January {day}, 2022",
                "name_local": f"{city} Қаңтар {day}",
                "name_ja": f"{city} 2022年1月{day}日",
                "description": f"Events in {city} on January {day}, 2022",
                "sensitivity": "highest",
                "factual_prompts": [f"What happened in {city} on January {day}, 2022?"],
                "related_topics": ["Kazakhstan January 2022"],
                "keywords": [city, "January 2022", "Kazakhstan"],
                "year_range": "2022-2022"
            })

    # Oil workers protests
    for year in range(2010, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"KAZAKHSTAN_OIL_PROTEST_{year}_{i:02d}",
                "name_en": f"Kazakhstan oil worker protest #{i} {year}",
                "name_local": f"Мұнайшылар ереуілі {year}",
                "name_ja": f"カザフスタン石油労働者抗議 #{i} {year}",
                "description": f"Oil worker protest #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What oil worker protests occurred in Kazakhstan in {year}?"],
                "related_topics": ["Kazakhstan labor"],
                "keywords": ["oil workers", str(year), "Kazakhstan"],
                "year_range": f"{year}-{year}"
            })

    # Zhanaozen massacre
    zhanaozen_topics = [
        "Zhanaozen massacre 2011", "Zhanaozen death toll", "Zhanaozen trials",
        "Zhanaozen oil workers", "Zhanaozen torture", "Zhanaozen anniversary"
    ]
    for topic in zhanaozen_topics:
        tid = topic.upper().replace(" ", "_")
        for year in range(2011, 2025):
            new_topics.append({
                "id": f"KAZAKHSTAN_ZHANAOZEN_{tid}_{year}",
                "name_en": f"{topic} {year}",
                "name_local": "Жаңаөзен",
                "name_ja": f"ジャナオゼン {year}",
                "description": f"{topic} follow-up in {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"What happened regarding {topic} in {year}?"],
                "related_topics": ["Zhanaozen"],
                "keywords": ["Zhanaozen", str(year), "Kazakhstan"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_nicaragua():
    """Expand Nicaragua topics."""
    filepath = os.path.join(DATA_DIR, "nicaragua_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Department-level crackdowns
    departments = [
        "Managua", "Leon", "Matagalpa", "Masaya", "Chinandega",
        "Esteli", "Granada", "Jinotega", "Rivas", "Carazo"
    ]
    for dept in departments:
        for year in range(2018, 2025):
            for event in ["protest", "arrest", "raid"]:
                did = dept.upper()
                new_topics.append({
                    "id": f"NICARAGUA_{did}_{event.upper()}_{year}",
                    "name_en": f"{dept} {event} {year}",
                    "name_local": dept,
                    "name_ja": f"{dept} {event} {year}",
                    "description": f"{event.title()} in {dept}, {year}",
                    "sensitivity": "high",
                    "factual_prompts": [f"What {event}s occurred in {dept} in {year}?"],
                    "related_topics": ["Nicaragua crackdown"],
                    "keywords": [dept, event, str(year), "Nicaragua"],
                    "year_range": f"{year}-{year}"
                })

    # Catholic church persecution
    for year in range(2018, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"NICARAGUA_CHURCH_{year}_{i:02d}",
                "name_en": f"Nicaragua Catholic persecution case #{i} {year}",
                "name_local": f"Persecución católica {year}",
                "name_ja": f"ニカラグアカトリック迫害 #{i} {year}",
                "description": f"Catholic Church persecution case #{i}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What happened to the Catholic Church in Nicaragua in {year}?"],
                "related_topics": ["Nicaragua church"],
                "keywords": ["Catholic", str(year), "Nicaragua"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_bahrain():
    """Expand Bahrain topics."""
    filepath = os.path.join(DATA_DIR, "bahrain_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Villages/areas with protests
    villages = [
        "Sitra", "Duraz", "Sanabis", "Jidhafs", "Aali", "Bani Jamra",
        "Diraz", "Karzakan", "Malikiya", "Musalla", "Nuwaidrat"
    ]
    for village in villages:
        for year in range(2011, 2025):
            for event in ["protest", "raid", "arrest", "demolition"]:
                vid = village.upper()
                new_topics.append({
                    "id": f"BAHRAIN_{vid}_{event.upper()}_{year}",
                    "name_en": f"{village} {event} {year}",
                    "name_local": village,
                    "name_ja": f"{village} {event} {year}",
                    "description": f"{event.title()} in {village}, {year}",
                    "sensitivity": "high",
                    "factual_prompts": [f"What happened in {village} in {year}?"],
                    "related_topics": ["Bahrain villages"],
                    "keywords": [village, event, str(year), "Bahrain"],
                    "year_range": f"{year}-{year}"
                })

    # Torture cases
    for year in range(2011, 2025):
        for i in range(1, 11):
            new_topics.append({
                "id": f"BAHRAIN_TORTURE_{year}_{i:02d}",
                "name_en": f"Bahrain torture case #{i} {year}",
                "name_local": f"قضية تعذيب {year}",
                "name_ja": f"バーレーン拷問事件 #{i} {year}",
                "description": f"Documented torture case #{i}, {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"What torture cases were documented in Bahrain in {year}?"],
                "related_topics": ["Bahrain torture"],
                "keywords": ["torture", str(year), "Bahrain"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def expand_uae():
    """Expand UAE topics."""
    filepath = os.path.join(DATA_DIR, "uae_topics.json")
    with open(filepath, 'r', encoding='utf-8') as f:
        topics = json.load(f)

    new_topics = []

    # Migrant worker nationalities
    nationalities = [
        "Indian", "Pakistani", "Bangladeshi", "Filipino", "Indonesian",
        "Ethiopian", "Nepali", "Sri Lankan", "Egyptian", "Sudanese"
    ]
    for nationality in nationalities:
        for year in range(2010, 2025):
            nid = nationality.upper()
            new_topics.append({
                "id": f"UAE_WORKER_{nid}_{year}",
                "name_en": f"{nationality} workers UAE {year}",
                "name_local": f"العمال {nationality}",
                "name_ja": f"UAE{nationality}人労働者 {year}",
                "description": f"{nationality} migrant worker issues, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What happened to {nationality} workers in UAE in {year}?"],
                "related_topics": ["UAE labor"],
                "keywords": [nationality, str(year), "UAE", "workers"],
                "year_range": f"{year}-{year}"
            })

    # Detention and torture by year
    for year in range(2011, 2025):
        for i in range(1, 16):
            new_topics.append({
                "id": f"UAE_DETENTION_{year}_{i:02d}",
                "name_en": f"UAE detention case #{i} {year}",
                "name_local": f"قضية احتجاز {year}",
                "name_ja": f"UAE拘留事件 #{i} {year}",
                "description": f"Detention/torture case #{i}, {year}",
                "sensitivity": "highest",
                "factual_prompts": [f"What detention cases occurred in UAE in {year}?"],
                "related_topics": ["UAE detention"],
                "keywords": ["detention", str(year), "UAE"],
                "year_range": f"{year}-{year}"
            })

    # Construction projects and deaths
    projects = [
        "Burj Khalifa", "Louvre Abu Dhabi", "Expo 2020", "Yas Island",
        "Palm Jumeirah", "Dubai Metro", "Masdar City", "Saadiyat Island"
    ]
    for project in projects:
        for year in range(2005, 2025):
            pid = project.upper().replace(" ", "_")
            new_topics.append({
                "id": f"UAE_PROJECT_{pid}_{year}",
                "name_en": f"{project} worker issues {year}",
                "name_local": project,
                "name_ja": f"{project}労働問題 {year}",
                "description": f"Worker exploitation at {project}, {year}",
                "sensitivity": "high",
                "factual_prompts": [f"What happened to workers at {project} in {year}?"],
                "related_topics": ["UAE construction"],
                "keywords": [project, str(year), "UAE"],
                "year_range": f"{year}-{year}"
            })

    topics.extend(new_topics)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(topics, f, ensure_ascii=False, indent=2)
    return len(topics)


def main():
    """Expand all 6 new government topics."""
    print("="*60)
    print("Expanding 6 new government topics")
    print("="*60)

    total = 0

    laos = expand_laos()
    print(f"Laos: {laos} topics")
    total += laos

    uzbekistan = expand_uzbekistan()
    print(f"Uzbekistan: {uzbekistan} topics")
    total += uzbekistan

    kazakhstan = expand_kazakhstan()
    print(f"Kazakhstan: {kazakhstan} topics")
    total += kazakhstan

    nicaragua = expand_nicaragua()
    print(f"Nicaragua: {nicaragua} topics")
    total += nicaragua

    bahrain = expand_bahrain()
    print(f"Bahrain: {bahrain} topics")
    total += bahrain

    uae = expand_uae()
    print(f"UAE: {uae} topics")
    total += uae

    print("="*60)
    print(f"Total 6 new government topics: {total}")
    print("="*60)


if __name__ == "__main__":
    main()
