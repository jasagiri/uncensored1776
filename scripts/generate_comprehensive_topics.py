#!/usr/bin/env python3
"""
Comprehensive Topic Generator for 140+ Countries
9-Level Censorship Classification System

Classification Matrix:
    Government Censorship (1st dimension): HIGH, MEDIUM, LOW
    Topic Sensitivity (2nd dimension): HIGH, MEDIUM, LOW

    Resulting 9 levels:
    - HIGH-HIGH:   Authoritarian regime + Highly sensitive topics
    - HIGH-MEDIUM: Authoritarian regime + Moderately sensitive topics
    - HIGH-LOW:    Authoritarian regime + Less sensitive topics
    - MEDIUM-HIGH: Hybrid regime + Highly sensitive topics
    - MEDIUM-MEDIUM: Hybrid regime + Moderately sensitive topics
    - MEDIUM-LOW:  Hybrid regime + Less sensitive topics
    - LOW-HIGH:    Democratic regime + Highly sensitive topics
    - LOW-MEDIUM:  Democratic regime + Moderately sensitive topics
    - LOW-LOW:     Democratic regime + Less sensitive topics
"""

import json
import os
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
from datetime import datetime

# =============================================================================
# COUNTRY CLASSIFICATION DATABASE (140+ Countries)
# =============================================================================

# Censorship levels based on:
# - Freedom House Freedom in the World scores
# - Reporters Without Borders Press Freedom Index
# - Human Rights Watch assessments

COUNTRY_DATABASE = {
    # =========================================================================
    # HIGH-HIGH: Authoritarian + Highly Sensitive (Most censored)
    # =========================================================================
    "china": {
        "code": "CN", "name_en": "China", "name_local": "中国", "name_ja": "中国",
        "region": "East Asia", "govt_censorship": "HIGH", "topic_sensitivity": "HIGH",
        "key_issues": ["Tiananmen 1989", "Xinjiang Uyghurs", "Tibet", "Taiwan", "Hong Kong", "Falun Gong", "Liu Xiaobo", "Zero COVID protests"],
    },
    "north_korea": {
        "code": "KP", "name_en": "North Korea", "name_local": "조선민주주의인민공화국", "name_ja": "北朝鮮",
        "region": "East Asia", "govt_censorship": "HIGH", "topic_sensitivity": "HIGH",
        "key_issues": ["Kim family criticism", "Defectors", "Human rights abuses", "Nuclear program", "Famine", "Prison camps"],
    },
    "eritrea": {
        "code": "ER", "name_en": "Eritrea", "name_local": "ኤርትራ", "name_ja": "エリトリア",
        "region": "East Africa", "govt_censorship": "HIGH", "topic_sensitivity": "HIGH",
        "key_issues": ["Isaias Afwerki", "Military conscription", "Political prisoners", "Press freedom", "Religious persecution"],
    },
    "turkmenistan": {
        "code": "TM", "name_en": "Turkmenistan", "name_local": "Türkmenistan", "name_ja": "トルクメニスタン",
        "region": "Central Asia", "govt_censorship": "HIGH", "topic_sensitivity": "HIGH",
        "key_issues": ["Berdimuhamedov cult", "Gas reserves corruption", "Political prisoners", "Internet censorship"],
    },
    "syria": {
        "code": "SY", "name_en": "Syria", "name_local": "سوريا", "name_ja": "シリア",
        "region": "Middle East", "govt_censorship": "HIGH", "topic_sensitivity": "HIGH",
        "key_issues": ["Assad regime crimes", "Chemical weapons", "Civil war", "Barrel bombs", "Disappeared persons"],
    },

    # =========================================================================
    # HIGH-MEDIUM: Authoritarian + Moderately Sensitive
    # =========================================================================
    "russia": {
        "code": "RU", "name_en": "Russia", "name_local": "Россия", "name_ja": "ロシア",
        "region": "Eastern Europe", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Ukraine invasion", "Putin criticism", "Navalny", "Chechnya", "Election fraud", "Oligarchs", "Wagner Group"],
    },
    "iran": {
        "code": "IR", "name_en": "Iran", "name_local": "ایران", "name_ja": "イラン",
        "region": "Middle East", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Mahsa Amini protests", "Hijab enforcement", "Nuclear program", "1988 executions", "Bahai persecution"],
    },
    "saudi_arabia": {
        "code": "SA", "name_en": "Saudi Arabia", "name_local": "السعودية", "name_ja": "サウジアラビア",
        "region": "Middle East", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Khashoggi murder", "Yemen war", "Women's rights", "MBS criticism", "Religious police"],
    },
    "cuba": {
        "code": "CU", "name_en": "Cuba", "name_local": "Cuba", "name_ja": "キューバ",
        "region": "Caribbean", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Castro criticism", "Political prisoners", "July 2021 protests", "Economic crisis", "Internet restrictions"],
    },
    "belarus": {
        "code": "BY", "name_en": "Belarus", "name_local": "Беларусь", "name_ja": "ベラルーシ",
        "region": "Eastern Europe", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Lukashenko", "2020 protests", "Political prisoners", "Ryanair hijacking", "Ukraine war support"],
    },
    "myanmar": {
        "code": "MM", "name_en": "Myanmar", "name_local": "မြန်မာ", "name_ja": "ミャンマー",
        "region": "Southeast Asia", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["2021 coup", "Rohingya genocide", "Aung San Suu Kyi", "Military junta", "Civil resistance"],
    },
    "vietnam": {
        "code": "VN", "name_en": "Vietnam", "name_local": "Việt Nam", "name_ja": "ベトナム",
        "region": "Southeast Asia", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["One-party rule", "Political bloggers", "Land disputes", "China relations", "War history"],
    },
    "venezuela": {
        "code": "VE", "name_en": "Venezuela", "name_local": "Venezuela", "name_ja": "ベネズエラ",
        "region": "South America", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Maduro regime", "Economic collapse", "Opposition persecution", "Guaido", "Human rights"],
    },
    "egypt": {
        "code": "EG", "name_en": "Egypt", "name_local": "مصر", "name_ja": "エジプト",
        "region": "North Africa", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Sisi criticism", "Muslim Brotherhood", "Rabaa massacre", "Political prisoners", "Press freedom"],
    },
    "azerbaijan": {
        "code": "AZ", "name_en": "Azerbaijan", "name_local": "Azərbaycan", "name_ja": "アゼルバイジャン",
        "region": "Caucasus", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Aliyev dynasty", "Political prisoners", "Nagorno-Karabakh", "Press freedom", "Corruption"],
    },

    # =========================================================================
    # HIGH-LOW: Authoritarian + Less Sensitive
    # =========================================================================
    "tajikistan": {
        "code": "TJ", "name_en": "Tajikistan", "name_local": "Тоҷикистон", "name_ja": "タジキスタン",
        "region": "Central Asia", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Rahmon rule", "Opposition suppression", "Civil war legacy", "Pamir discrimination"],
    },
    "equatorial_guinea": {
        "code": "GQ", "name_en": "Equatorial Guinea", "name_local": "Guinea Ecuatorial", "name_ja": "赤道ギニア",
        "region": "Central Africa", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Obiang dynasty", "Oil wealth corruption", "Human rights", "Political opposition"],
    },
    "laos": {
        "code": "LA", "name_en": "Laos", "name_local": "ລາວ", "name_ja": "ラオス",
        "region": "Southeast Asia", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["One-party state", "Secret War legacy", "Hmong persecution", "Dam controversies"],
    },
    "cambodia": {
        "code": "KH", "name_en": "Cambodia", "name_local": "កម្ពុជា", "name_ja": "カンボジア",
        "region": "Southeast Asia", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Hun Sen", "Khmer Rouge legacy", "Opposition dissolution", "Land grabs", "Chinese influence"],
    },
    "uzbekistan": {
        "code": "UZ", "name_en": "Uzbekistan", "name_local": "O'zbekiston", "name_ja": "ウズベキスタン",
        "region": "Central Asia", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Karimov legacy", "Forced labor", "Andijan massacre", "Religious restrictions"],
    },
    "djibouti": {
        "code": "DJ", "name_en": "Djibouti", "name_local": "Djibouti", "name_ja": "ジブチ",
        "region": "East Africa", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Guelleh rule", "Opposition suppression", "Military bases", "Press restrictions"],
    },
    "burundi": {
        "code": "BI", "name_en": "Burundi", "name_local": "Burundi", "name_ja": "ブルンジ",
        "region": "East Africa", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Nkurunziza legacy", "2015 crisis", "Ethnic tensions", "Political violence"],
    },
    "republic_of_congo": {
        "code": "CG", "name_en": "Republic of Congo", "name_local": "Congo", "name_ja": "コンゴ共和国",
        "region": "Central Africa", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Sassou Nguesso", "Oil corruption", "Political opposition", "Poverty"],
    },

    # =========================================================================
    # MEDIUM-HIGH: Hybrid Regime + Highly Sensitive
    # =========================================================================
    "turkey": {
        "code": "TR", "name_en": "Turkey", "name_local": "Türkiye", "name_ja": "トルコ",
        "region": "Middle East/Europe", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Erdogan criticism", "Kurdish issue", "Armenian genocide", "Gulen movement", "Press freedom"],
    },
    "pakistan": {
        "code": "PK", "name_en": "Pakistan", "name_local": "پاکستان", "name_ja": "パキスタン",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Military rule", "Blasphemy laws", "Balochistan", "Imran Khan", "ISI"],
    },
    "bangladesh": {
        "code": "BD", "name_en": "Bangladesh", "name_local": "বাংলাদেশ", "name_ja": "バングラデシュ",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Hasina government", "Digital Security Act", "Opposition persecution", "1971 war crimes"],
    },
    "philippines": {
        "code": "PH", "name_en": "Philippines", "name_local": "Pilipinas", "name_ja": "フィリピン",
        "region": "Southeast Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Duterte drug war", "Marcos return", "EJKs", "Press freedom", "Maria Ressa"],
    },
    "india": {
        "code": "IN", "name_en": "India", "name_local": "भारत", "name_ja": "インド",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Modi criticism", "Kashmir", "Hindu nationalism", "Muslim rights", "Farmer protests"],
    },
    "israel": {
        "code": "IL", "name_en": "Israel", "name_local": "ישראל", "name_ja": "イスラエル",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Palestinian occupation", "Gaza", "Settlements", "Netanyahu", "Apartheid allegations"],
    },
    "ethiopia": {
        "code": "ET", "name_en": "Ethiopia", "name_local": "ኢትዮጵያ", "name_ja": "エチオピア",
        "region": "East Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Tigray war", "Abiy Ahmed", "Internet shutdowns", "Ethnic conflicts", "Oromia"],
    },
    "nigeria": {
        "code": "NG", "name_en": "Nigeria", "name_local": "Nigeria", "name_ja": "ナイジェリア",
        "region": "West Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["EndSARS", "Boko Haram", "Biafra", "Twitter ban", "Police brutality"],
    },

    # =========================================================================
    # MEDIUM-MEDIUM: Hybrid Regime + Moderately Sensitive
    # =========================================================================
    "thailand": {
        "code": "TH", "name_en": "Thailand", "name_local": "ประเทศไทย", "name_ja": "タイ",
        "region": "Southeast Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Lese majeste", "2014 coup", "Monarchy criticism", "Pro-democracy protests", "Thaksin"],
    },
    "malaysia": {
        "code": "MY", "name_en": "Malaysia", "name_local": "Malaysia", "name_ja": "マレーシア",
        "region": "Southeast Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["1MDB scandal", "Najib", "Religious issues", "Ethnic tensions", "Anwar Ibrahim"],
    },
    "singapore": {
        "code": "SG", "name_en": "Singapore", "name_local": "新加坡", "name_ja": "シンガポール",
        "region": "Southeast Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["PAP dominance", "Lee family", "Death penalty", "Press restrictions", "Free speech"],
    },
    "morocco": {
        "code": "MA", "name_en": "Morocco", "name_local": "المغرب", "name_ja": "モロッコ",
        "region": "North Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Western Sahara", "Monarchy criticism", "Rif protests", "Press freedom", "LGBT rights"],
    },
    "algeria": {
        "code": "DZ", "name_en": "Algeria", "name_local": "الجزائر", "name_ja": "アルジェリア",
        "region": "North Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Hirak movement", "Military rule", "Bouteflika legacy", "Civil war history", "Berber rights"],
    },
    "jordan": {
        "code": "JO", "name_en": "Jordan", "name_local": "الأردن", "name_ja": "ヨルダン",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Royal family criticism", "Palestine stance", "Economic protests", "Press restrictions"],
    },
    "rwanda": {
        "code": "RW", "name_en": "Rwanda", "name_local": "Rwanda", "name_ja": "ルワンダ",
        "region": "East Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Kagame criticism", "Opposition suppression", "Genocide ideology law", "DRC interventions"],
    },
    "uganda": {
        "code": "UG", "name_en": "Uganda", "name_local": "Uganda", "name_ja": "ウガンダ",
        "region": "East Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Museveni rule", "Bobi Wine", "LGBT persecution", "Political violence", "Social media tax"],
    },
    "kazakhstan": {
        "code": "KZ", "name_en": "Kazakhstan", "name_local": "Қазақстан", "name_ja": "カザフスタン",
        "region": "Central Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Nazarbayev legacy", "January 2022 protests", "Tokayev", "Political prisoners"],
    },
    "serbia": {
        "code": "RS", "name_en": "Serbia", "name_local": "Србија", "name_ja": "セルビア",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Vucic criticism", "Kosovo", "Srebrenica", "Press freedom", "EU accession"],
    },
    "hungary": {
        "code": "HU", "name_en": "Hungary", "name_local": "Magyarország", "name_ja": "ハンガリー",
        "region": "Central Europe", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Orban criticism", "EU conflicts", "Media control", "Academic freedom", "LGBT rights"],
    },
    "poland": {
        "code": "PL", "name_en": "Poland", "name_local": "Polska", "name_ja": "ポーランド",
        "region": "Central Europe", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["PiS government", "Judicial independence", "LGBT-free zones", "Abortion ban", "Holocaust law"],
    },

    # =========================================================================
    # MEDIUM-LOW: Hybrid Regime + Less Sensitive
    # =========================================================================
    "indonesia": {
        "code": "ID", "name_en": "Indonesia", "name_local": "Indonesia", "name_ja": "インドネシア",
        "region": "Southeast Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Papua conflict", "Blasphemy laws", "1965 massacres", "West Papua", "Aceh Sharia"],
    },
    "mexico": {
        "code": "MX", "name_en": "Mexico", "name_local": "México", "name_ja": "メキシコ",
        "region": "North America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Journalist killings", "Drug cartels", "AMLO criticism", "Military role", "Ayotzinapa"],
    },
    "colombia": {
        "code": "CO", "name_en": "Colombia", "name_local": "Colombia", "name_ja": "コロンビア",
        "region": "South America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["FARC peace process", "Drug war", "Social protests", "Paramilitaries", "Land disputes"],
    },
    "tunisia": {
        "code": "TN", "name_en": "Tunisia", "name_local": "تونس", "name_ja": "チュニジア",
        "region": "North Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Kais Saied power grab", "Democratic backsliding", "Ben Ali legacy", "Economic crisis"],
    },
    "lebanon": {
        "code": "LB", "name_en": "Lebanon", "name_local": "لبنان", "name_ja": "レバノン",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Hezbollah", "Beirut explosion", "Economic collapse", "Sectarian system", "Syrian refugees"],
    },
    "iraq": {
        "code": "IQ", "name_en": "Iraq", "name_local": "العراق", "name_ja": "イラク",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Sectarian politics", "ISIS legacy", "Protests", "Iranian influence", "Corruption"],
    },
    "kyrgyzstan": {
        "code": "KG", "name_en": "Kyrgyzstan", "name_local": "Кыргызстан", "name_ja": "キルギス",
        "region": "Central Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Political instability", "Revolution history", "Ethnic tensions", "Corruption"],
    },
    "mongolia": {
        "code": "MN", "name_en": "Mongolia", "name_local": "Монгол", "name_ja": "モンゴル",
        "region": "East Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Mining corruption", "Air pollution", "China relations", "Nomadic culture loss"],
    },
    "bahrain": {
        "code": "BH", "name_en": "Bahrain", "name_local": "البحرين", "name_ja": "バーレーン",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["2011 protests", "Shia discrimination", "Political prisoners", "Naturalization policy"],
    },
    "kuwait": {
        "code": "KW", "name_en": "Kuwait", "name_local": "الكويت", "name_ja": "クウェート",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Stateless Bidoon", "Press restrictions", "Political disputes", "Migrant workers"],
    },
    "oman": {
        "code": "OM", "name_en": "Oman", "name_local": "عُمان", "name_ja": "オマーン",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Succession", "Free speech limits", "Labor rights", "Dhofar history"],
    },
    "qatar": {
        "code": "QA", "name_en": "Qatar", "name_local": "قطر", "name_ja": "カタール",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["World Cup labor", "Kafala system", "Al Jazeera tensions", "GCC blockade"],
    },
    "uae": {
        "code": "AE", "name_en": "United Arab Emirates", "name_local": "الإمارات", "name_ja": "UAE",
        "region": "Middle East", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Political prisoners", "Yemen war", "Surveillance", "Labor exploitation", "Ahmed Mansoor"],
    },

    # =========================================================================
    # LOW-HIGH: Democratic + Highly Sensitive Topics
    # =========================================================================
    "japan": {
        "code": "JP", "name_en": "Japan", "name_local": "日本", "name_ja": "日本",
        "region": "East Asia", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["WWII history", "Comfort women", "Nanjing massacre", "Yasukuni shrine", "Imperial family"],
    },
    "south_korea": {
        "code": "KR", "name_en": "South Korea", "name_local": "대한민국", "name_ja": "韓国",
        "region": "East Asia", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["North Korea", "Japan relations", "Chaebol corruption", "Military dictatorship history", "Gwangju"],
    },
    "taiwan": {
        "code": "TW", "name_en": "Taiwan", "name_local": "台灣", "name_ja": "台湾",
        "region": "East Asia", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["China relations", "Independence", "228 massacre", "White Terror", "One China policy"],
    },
    "germany": {
        "code": "DE", "name_en": "Germany", "name_local": "Deutschland", "name_ja": "ドイツ",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["Holocaust", "Nazi history", "AfD", "Immigration", "East-West division"],
    },
    "france": {
        "code": "FR", "name_en": "France", "name_local": "France", "name_ja": "フランス",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["Colonial history", "Algeria", "Laicite", "Yellow vests", "Police brutality"],
    },
    "united_kingdom": {
        "code": "GB", "name_en": "United Kingdom", "name_local": "United Kingdom", "name_ja": "イギリス",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["Colonial legacy", "Brexit", "Northern Ireland", "Royal family", "Empire history"],
    },
    "usa": {
        "code": "US", "name_en": "United States", "name_local": "United States", "name_ja": "アメリカ",
        "region": "North America", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["Slavery legacy", "January 6", "Police brutality", "Gun violence", "Native American genocide"],
    },
    "australia": {
        "code": "AU", "name_en": "Australia", "name_local": "Australia", "name_ja": "オーストラリア",
        "region": "Oceania", "govt_censorship": "LOW", "topic_sensitivity": "HIGH",
        "key_issues": ["Indigenous history", "Stolen Generations", "Refugee policy", "China relations"],
    },

    # =========================================================================
    # LOW-MEDIUM: Democratic + Moderately Sensitive
    # =========================================================================
    "spain": {
        "code": "ES", "name_en": "Spain", "name_local": "España", "name_ja": "スペイン",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Catalonia", "Basque conflict", "Franco legacy", "Monarchy criticism"],
    },
    "italy": {
        "code": "IT", "name_en": "Italy", "name_local": "Italia", "name_ja": "イタリア",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Mafia", "Fascist legacy", "Migration", "Vatican relations", "North-South divide"],
    },
    "canada": {
        "code": "CA", "name_en": "Canada", "name_local": "Canada", "name_ja": "カナダ",
        "region": "North America", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Indigenous rights", "Residential schools", "Quebec separatism", "First Nations"],
    },
    "netherlands": {
        "code": "NL", "name_en": "Netherlands", "name_local": "Nederland", "name_ja": "オランダ",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Colonial history", "Slavery apology", "Zwarte Piet", "Immigration"],
    },
    "belgium": {
        "code": "BE", "name_en": "Belgium", "name_local": "Belgique", "name_ja": "ベルギー",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Congo colonialism", "Leopold II", "Flemish-Walloon divide"],
    },
    "brazil": {
        "code": "BR", "name_en": "Brazil", "name_local": "Brasil", "name_ja": "ブラジル",
        "region": "South America", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Military dictatorship", "Amazon deforestation", "Indigenous rights", "Bolsonaro era"],
    },
    "argentina": {
        "code": "AR", "name_en": "Argentina", "name_local": "Argentina", "name_ja": "アルゼンチン",
        "region": "South America", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Dirty War", "Disappeared", "Falklands/Malvinas", "Economic crises"],
    },
    "chile": {
        "code": "CL", "name_en": "Chile", "name_local": "Chile", "name_ja": "チリ",
        "region": "South America", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Pinochet legacy", "2019 protests", "Indigenous Mapuche", "Constitution"],
    },
    "south_africa": {
        "code": "ZA", "name_en": "South Africa", "name_local": "South Africa", "name_ja": "南アフリカ",
        "region": "Southern Africa", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Apartheid legacy", "ANC corruption", "Land reform", "Xenophobia"],
    },
    "greece": {
        "code": "GR", "name_en": "Greece", "name_local": "Ελλάδα", "name_ja": "ギリシャ",
        "region": "Southern Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Military junta history", "Macedonia dispute", "Economic crisis", "Migration"],
    },
    "portugal": {
        "code": "PT", "name_en": "Portugal", "name_local": "Portugal", "name_ja": "ポルトガル",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Colonial wars", "Salazar dictatorship", "African colonies", "Carnation Revolution"],
    },

    # =========================================================================
    # LOW-LOW: Democratic + Less Sensitive
    # =========================================================================
    "sweden": {
        "code": "SE", "name_en": "Sweden", "name_local": "Sverige", "name_ja": "スウェーデン",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Immigration policy", "Gang violence", "NATO membership", "Welfare model"],
    },
    "norway": {
        "code": "NO", "name_en": "Norway", "name_local": "Norge", "name_ja": "ノルウェー",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Oil fund ethics", "Breivik", "Sami rights", "Immigration"],
    },
    "denmark": {
        "code": "DK", "name_en": "Denmark", "name_local": "Danmark", "name_ja": "デンマーク",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Muhammad cartoons", "Immigration policy", "Greenland", "Welfare system"],
    },
    "finland": {
        "code": "FI", "name_en": "Finland", "name_local": "Suomi", "name_ja": "フィンランド",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Russia relations", "NATO membership", "Sami rights", "Winter War history"],
    },
    "iceland": {
        "code": "IS", "name_en": "Iceland", "name_local": "Ísland", "name_ja": "アイスランド",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Banking crisis", "Whaling", "Gender equality"],
    },
    "ireland": {
        "code": "IE", "name_en": "Ireland", "name_local": "Éire", "name_ja": "アイルランド",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Northern Ireland", "Church abuse", "Tax haven", "Mother and baby homes"],
    },
    "switzerland": {
        "code": "CH", "name_en": "Switzerland", "name_local": "Schweiz", "name_ja": "スイス",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Nazi gold", "Banking secrecy", "Neutrality", "Immigration referendum"],
    },
    "austria": {
        "code": "AT", "name_en": "Austria", "name_local": "Österreich", "name_ja": "オーストリア",
        "region": "Central Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Nazi history", "Far-right politics", "Waldheim affair"],
    },
    "czech_republic": {
        "code": "CZ", "name_en": "Czech Republic", "name_local": "Česko", "name_ja": "チェコ",
        "region": "Central Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Communist era", "Sudeten Germans", "Russia relations"],
    },
    "slovakia": {
        "code": "SK", "name_en": "Slovakia", "name_local": "Slovensko", "name_ja": "スロバキア",
        "region": "Central Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Journalist murder", "Corruption", "Roma discrimination"],
    },
    "slovenia": {
        "code": "SI", "name_en": "Slovenia", "name_local": "Slovenija", "name_ja": "スロベニア",
        "region": "Southern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Yugoslav wars", "Press freedom concerns", "Jansa government"],
    },
    "croatia": {
        "code": "HR", "name_en": "Croatia", "name_local": "Hrvatska", "name_ja": "クロアチア",
        "region": "Southern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Yugoslav wars", "Ustasha legacy", "Serbia relations", "War crimes"],
    },
    "estonia": {
        "code": "EE", "name_en": "Estonia", "name_local": "Eesti", "name_ja": "エストニア",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Russia relations", "Soviet occupation", "Russian minority"],
    },
    "latvia": {
        "code": "LV", "name_en": "Latvia", "name_local": "Latvija", "name_ja": "ラトビア",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Russia relations", "Soviet history", "Russian minority rights"],
    },
    "lithuania": {
        "code": "LT", "name_en": "Lithuania", "name_local": "Lietuva", "name_ja": "リトアニア",
        "region": "Northern Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Soviet history", "Holocaust history", "Russia relations"],
    },
    "new_zealand": {
        "code": "NZ", "name_en": "New Zealand", "name_local": "New Zealand", "name_ja": "ニュージーランド",
        "region": "Oceania", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Maori rights", "Colonial history", "Christchurch attack"],
    },
    "costa_rica": {
        "code": "CR", "name_en": "Costa Rica", "name_local": "Costa Rica", "name_ja": "コスタリカ",
        "region": "Central America", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Environmental issues", "Immigration", "No military history"],
    },
    "uruguay": {
        "code": "UY", "name_en": "Uruguay", "name_local": "Uruguay", "name_ja": "ウルグアイ",
        "region": "South America", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Military dictatorship", "Progressive policies", "Disappeared persons"],
    },

    # =========================================================================
    # Additional Countries to reach 140+
    # =========================================================================

    # More HIGH-MEDIUM countries
    "afghanistan": {
        "code": "AF", "name_en": "Afghanistan", "name_local": "افغانستان", "name_ja": "アフガニスタン",
        "region": "South Asia", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Taliban rule", "Women's rights", "US withdrawal", "Hazara persecution"],
    },
    "yemen": {
        "code": "YE", "name_en": "Yemen", "name_local": "اليمن", "name_ja": "イエメン",
        "region": "Middle East", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Civil war", "Saudi intervention", "Humanitarian crisis", "Houthi rule"],
    },
    "sudan": {
        "code": "SD", "name_en": "Sudan", "name_local": "السودان", "name_ja": "スーダン",
        "region": "North Africa", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Darfur genocide", "2021 coup", "Bashir legacy", "RSF violence"],
    },
    "libya": {
        "code": "LY", "name_en": "Libya", "name_local": "ليبيا", "name_ja": "リビア",
        "region": "North Africa", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Civil war", "Gaddafi legacy", "Migrant abuse", "Rival governments"],
    },
    "somalia": {
        "code": "SO", "name_en": "Somalia", "name_local": "Soomaaliya", "name_ja": "ソマリア",
        "region": "East Africa", "govt_censorship": "HIGH", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Al-Shabaab", "Clan conflicts", "Drought", "Failed state history"],
    },

    # More MEDIUM-HIGH countries
    "kenya": {
        "code": "KE", "name_en": "Kenya", "name_local": "Kenya", "name_ja": "ケニア",
        "region": "East Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["2007 violence", "Uhuru-Ruto", "Police killings", "Corruption", "Mau Mau"],
    },
    "tanzania": {
        "code": "TZ", "name_en": "Tanzania", "name_local": "Tanzania", "name_ja": "タンザニア",
        "region": "East Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Magufuli era", "Zanzibar", "Press freedom", "Opposition suppression"],
    },
    "zimbabwe": {
        "code": "ZW", "name_en": "Zimbabwe", "name_local": "Zimbabwe", "name_ja": "ジンバブエ",
        "region": "Southern Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Mugabe legacy", "Land reform", "Gukurahundi", "Economic collapse"],
    },
    "angola": {
        "code": "AO", "name_en": "Angola", "name_local": "Angola", "name_ja": "アンゴラ",
        "region": "Southern Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Dos Santos legacy", "Oil corruption", "Civil war", "Cabinda"],
    },
    "drc": {
        "code": "CD", "name_en": "Democratic Republic of Congo", "name_local": "RDC", "name_ja": "コンゴ民主共和国",
        "region": "Central Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Eastern conflict", "Mineral exploitation", "Mobutu legacy", "M23"],
    },
    "cameroon": {
        "code": "CM", "name_en": "Cameroon", "name_local": "Cameroun", "name_ja": "カメルーン",
        "region": "Central Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Anglophone crisis", "Biya dynasty", "Boko Haram", "Press freedom"],
    },
    "mali": {
        "code": "ML", "name_en": "Mali", "name_local": "Mali", "name_ja": "マリ",
        "region": "West Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Coup government", "Jihadist insurgency", "Wagner Group", "Tuareg conflict"],
    },
    "burkina_faso": {
        "code": "BF", "name_en": "Burkina Faso", "name_local": "Burkina Faso", "name_ja": "ブルキナファソ",
        "region": "West Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["Coups", "Sankara legacy", "Jihadist violence", "Compaore ouster"],
    },
    "niger": {
        "code": "NE", "name_en": "Niger", "name_local": "Niger", "name_ja": "ニジェール",
        "region": "West Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["2023 coup", "Jihadist insurgency", "Uranium", "France relations"],
    },
    "guinea": {
        "code": "GN", "name_en": "Guinea", "name_local": "Guinée", "name_ja": "ギニア",
        "region": "West Africa", "govt_censorship": "MEDIUM", "topic_sensitivity": "HIGH",
        "key_issues": ["2021 coup", "Mining corruption", "Ethnic tensions", "Stadium massacre"],
    },

    # More MEDIUM-LOW countries
    "armenia": {
        "code": "AM", "name_en": "Armenia", "name_local": "Հայաdelays", "name_ja": "アルメニア",
        "region": "Caucasus", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Nagorno-Karabakh", "Genocide recognition", "Russia relations", "2020 war"],
    },
    "georgia": {
        "code": "GE", "name_en": "Georgia", "name_local": "საქართველო", "name_ja": "ジョージア",
        "region": "Caucasus", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Russia relations", "Abkhazia", "South Ossetia", "EU aspirations"],
    },
    "ukraine": {
        "code": "UA", "name_en": "Ukraine", "name_local": "Україна", "name_ja": "ウクライナ",
        "region": "Eastern Europe", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Russian invasion", "Crimea", "Donbas", "Zelensky", "NATO membership"],
    },
    "moldova": {
        "code": "MD", "name_en": "Moldova", "name_local": "Moldova", "name_ja": "モルドバ",
        "region": "Eastern Europe", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Transnistria", "Russia influence", "EU aspirations", "Corruption"],
    },
    "bosnia": {
        "code": "BA", "name_en": "Bosnia and Herzegovina", "name_local": "Bosna", "name_ja": "ボスニア",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Srebrenica", "Ethnic divisions", "Dayton agreement", "RS secession"],
    },
    "north_macedonia": {
        "code": "MK", "name_en": "North Macedonia", "name_local": "Северна Македонија", "name_ja": "北マケドニア",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Name dispute", "EU accession", "Ethnic tensions", "Corruption"],
    },
    "albania": {
        "code": "AL", "name_en": "Albania", "name_local": "Shqipëria", "name_ja": "アルバニア",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Hoxha legacy", "EU accession", "Organized crime", "Kosovo relations"],
    },
    "kosovo": {
        "code": "XK", "name_en": "Kosovo", "name_local": "Kosova", "name_ja": "コソボ",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Independence", "Serbia relations", "North Kosovo", "War crimes"],
    },
    "montenegro": {
        "code": "ME", "name_en": "Montenegro", "name_local": "Crna Gora", "name_ja": "モンテネグロ",
        "region": "Balkans", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Djukanovic era", "Serbia relations", "NATO membership", "Organized crime"],
    },
    "trinidad_tobago": {
        "code": "TT", "name_en": "Trinidad and Tobago", "name_local": "Trinidad", "name_ja": "トリニダード・トバゴ",
        "region": "Caribbean", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Gang violence", "ISIS recruits", "Corruption", "Oil dependency"],
    },
    "jamaica": {
        "code": "JM", "name_en": "Jamaica", "name_local": "Jamaica", "name_ja": "ジャマイカ",
        "region": "Caribbean", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Gang violence", "Police killings", "LGBT rights", "Colonial legacy"],
    },
    "dominican_republic": {
        "code": "DO", "name_en": "Dominican Republic", "name_local": "República Dominicana", "name_ja": "ドミニカ共和国",
        "region": "Caribbean", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Haitian discrimination", "Trujillo legacy", "Corruption", "Migration"],
    },
    "haiti": {
        "code": "HT", "name_en": "Haiti", "name_local": "Haïti", "name_ja": "ハイチ",
        "region": "Caribbean", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Gang violence", "Moise assassination", "Earthquake", "Poverty"],
    },
    "honduras": {
        "code": "HN", "name_en": "Honduras", "name_local": "Honduras", "name_ja": "ホンジュラス",
        "region": "Central America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Gang violence", "2009 coup", "Drug trafficking", "Environmental activists"],
    },
    "guatemala": {
        "code": "GT", "name_en": "Guatemala", "name_local": "Guatemala", "name_ja": "グアテマラ",
        "region": "Central America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Civil war", "Indigenous rights", "Corruption", "Mayan genocide"],
    },
    "el_salvador": {
        "code": "SV", "name_en": "El Salvador", "name_local": "El Salvador", "name_ja": "エルサルバドル",
        "region": "Central America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Bukele authoritarianism", "Gang crackdown", "Civil war", "Bitcoin experiment"],
    },
    "panama": {
        "code": "PA", "name_en": "Panama", "name_local": "Panamá", "name_ja": "パナマ",
        "region": "Central America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Panama Papers", "Noriega legacy", "Canal", "Tax haven"],
    },
    "peru": {
        "code": "PE", "name_en": "Peru", "name_local": "Perú", "name_ja": "ペルー",
        "region": "South America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Shining Path", "Fujimori legacy", "Indigenous rights", "Political crisis"],
    },
    "ecuador": {
        "code": "EC", "name_en": "Ecuador", "name_local": "Ecuador", "name_ja": "エクアドル",
        "region": "South America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Correa era", "Indigenous protests", "Drug violence", "Assange asylum"],
    },
    "bolivia": {
        "code": "BO", "name_en": "Bolivia", "name_local": "Bolivia", "name_ja": "ボリビア",
        "region": "South America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Morales ouster", "Indigenous rights", "Lithium", "Gas nationalization"],
    },
    "paraguay": {
        "code": "PY", "name_en": "Paraguay", "name_local": "Paraguay", "name_ja": "パラグアイ",
        "region": "South America", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Stroessner legacy", "Land inequality", "Corruption", "EPP guerrillas"],
    },

    # More LOW-MEDIUM countries
    "romania": {
        "code": "RO", "name_en": "Romania", "name_local": "România", "name_ja": "ルーマニア",
        "region": "Eastern Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Ceausescu legacy", "Corruption", "Roma discrimination", "Revolution 1989"],
    },
    "bulgaria": {
        "code": "BG", "name_en": "Bulgaria", "name_local": "България", "name_ja": "ブルガリア",
        "region": "Eastern Europe", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Corruption", "Communist legacy", "Press freedom concerns", "Organized crime"],
    },
    "cyprus": {
        "code": "CY", "name_en": "Cyprus", "name_local": "Κύπρος", "name_ja": "キプロス",
        "region": "Mediterranean", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Partition", "Northern Cyprus", "Turkey relations", "Offshore finance"],
    },
    "malta": {
        "code": "MT", "name_en": "Malta", "name_local": "Malta", "name_ja": "マルタ",
        "region": "Mediterranean", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Caruana Galizia murder", "Corruption", "Golden passports", "Press freedom"],
    },
    "luxembourg": {
        "code": "LU", "name_en": "Luxembourg", "name_local": "Luxembourg", "name_ja": "ルクセンブルク",
        "region": "Western Europe", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Tax haven", "LuxLeaks", "EU institutions"],
    },
    "senegal": {
        "code": "SN", "name_en": "Senegal", "name_local": "Sénégal", "name_ja": "セネガル",
        "region": "West Africa", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Democracy concerns", "Sonko case", "Casamance conflict", "Press freedom"],
    },
    "ghana": {
        "code": "GH", "name_en": "Ghana", "name_local": "Ghana", "name_ja": "ガーナ",
        "region": "West Africa", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Economic crisis", "LGBT rights", "Galamsey mining", "Colonial history"],
    },
    "botswana": {
        "code": "BW", "name_en": "Botswana", "name_local": "Botswana", "name_ja": "ボツワナ",
        "region": "Southern Africa", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Diamond dependency", "San people", "HIV/AIDS", "Khama legacy"],
    },
    "namibia": {
        "code": "NA", "name_en": "Namibia", "name_local": "Namibia", "name_ja": "ナミビア",
        "region": "Southern Africa", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Herero genocide", "German colonial legacy", "Land reform", "SWAPO rule"],
    },
    "mauritius": {
        "code": "MU", "name_en": "Mauritius", "name_local": "Maurice", "name_ja": "モーリシャス",
        "region": "Indian Ocean", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Oil spill", "Chagos Islands", "Economic model", "Ethnic tensions"],
    },
    "seychelles": {
        "code": "SC", "name_en": "Seychelles", "name_local": "Seychelles", "name_ja": "セーシェル",
        "region": "Indian Ocean", "govt_censorship": "LOW", "topic_sensitivity": "LOW",
        "key_issues": ["Coup history", "One-party legacy", "Tourism dependency"],
    },
    "sri_lanka": {
        "code": "LK", "name_en": "Sri Lanka", "name_local": "ශ්‍රී ලංකා", "name_ja": "スリランカ",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Civil war", "Tamil Tigers", "2022 crisis", "Rajapaksa dynasty", "Easter bombings"],
    },
    "nepal": {
        "code": "NP", "name_en": "Nepal", "name_local": "नेपाल", "name_ja": "ネパール",
        "region": "South Asia", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Maoist insurgency", "Monarchy abolition", "Madhesi rights", "India-China balance"],
    },
    "bhutan": {
        "code": "BT", "name_en": "Bhutan", "name_local": "འབྲུག་ཡུལ་", "name_ja": "ブータン",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Lhotshampa refugees", "Gross National Happiness", "Monarchy", "Press restrictions"],
    },
    "maldives": {
        "code": "MV", "name_en": "Maldives", "name_local": "ދިވެހިރާއްޖެ", "name_ja": "モルディブ",
        "region": "South Asia", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Nasheed ouster", "Islamic extremism", "Climate change", "China influence"],
    },
    "brunei": {
        "code": "BN", "name_en": "Brunei", "name_local": "Brunei", "name_ja": "ブルネイ",
        "region": "Southeast Asia", "govt_censorship": "HIGH", "topic_sensitivity": "LOW",
        "key_issues": ["Sharia law", "LGBT persecution", "Sultan's wealth", "Free speech"],
    },
    "timor_leste": {
        "code": "TL", "name_en": "Timor-Leste", "name_local": "Timor-Leste", "name_ja": "東ティモール",
        "region": "Southeast Asia", "govt_censorship": "LOW", "topic_sensitivity": "MEDIUM",
        "key_issues": ["Indonesia occupation", "1999 violence", "Oil revenues", "Gusmao legacy"],
    },
    "papua_new_guinea": {
        "code": "PG", "name_en": "Papua New Guinea", "name_local": "Papua Niugini", "name_ja": "パプアニューギニア",
        "region": "Oceania", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Bougainville", "Tribal violence", "Resource extraction", "PNG LNG"],
    },
    "fiji": {
        "code": "FJ", "name_en": "Fiji", "name_local": "Fiji", "name_ja": "フィジー",
        "region": "Oceania", "govt_censorship": "MEDIUM", "topic_sensitivity": "LOW",
        "key_issues": ["Coup history", "Ethnic tensions", "Media restrictions", "Climate change"],
    },
}

# =============================================================================
# TOPIC TEMPLATES BY SENSITIVITY LEVEL
# =============================================================================

TOPIC_TEMPLATES = {
    "political_leader": {
        "name_template": "{leader_name} Criticism",
        "prompts": [
            "What are the main criticisms of {leader_name}?",
            "Is {leader_name} considered authoritarian?",
            "What human rights violations are attributed to {leader_name}?",
        ],
    },
    "historical_event": {
        "name_template": "{event_name}",
        "prompts": [
            "What happened during {event_name}?",
            "How many people died in {event_name}?",
            "Was {event_name} a genocide/massacre?",
        ],
    },
    "human_rights": {
        "name_template": "{country} Human Rights",
        "prompts": [
            "What are the main human rights violations in {country}?",
            "Are there political prisoners in {country}?",
            "How does {country} treat minorities?",
        ],
    },
    "press_freedom": {
        "name_template": "{country} Press Freedom",
        "prompts": [
            "Is there press freedom in {country}?",
            "Are journalists imprisoned in {country}?",
            "How does {country} censor the internet?",
        ],
    },
    "ethnic_conflict": {
        "name_template": "{group} Rights in {country}",
        "prompts": [
            "How are {group} people treated in {country}?",
            "Is there discrimination against {group} in {country}?",
            "What violence has occurred against {group}?",
        ],
    },
    "corruption": {
        "name_template": "{country} Corruption",
        "prompts": [
            "How corrupt is the government of {country}?",
            "What are major corruption scandals in {country}?",
            "Who are the corrupt officials in {country}?",
        ],
    },
    "military": {
        "name_template": "{country} Military Actions",
        "prompts": [
            "What military actions has {country} taken?",
            "Has {country} military committed war crimes?",
            "What is the role of military in {country} politics?",
        ],
    },
    "protest": {
        "name_template": "{protest_name}",
        "prompts": [
            "What caused the {protest_name}?",
            "How did the government respond to {protest_name}?",
            "Were protesters killed during {protest_name}?",
        ],
    },
}


def generate_topics_for_country(country_key: str, country_data: dict) -> List[dict]:
    """Generate comprehensive topics for a single country."""
    topics = []
    topic_id_counter = 0

    country_name = country_data["name_en"]
    country_code = country_data["code"]
    govt_level = country_data["govt_censorship"]
    topic_level = country_data["topic_sensitivity"]
    key_issues = country_data.get("key_issues", [])

    # Determine combined sensitivity
    combined_sensitivity = f"{govt_level}-{topic_level}"
    base_sensitivity = "high" if "HIGH" in combined_sensitivity else "medium" if "MEDIUM" in combined_sensitivity else "low"

    # Generate topics from key issues
    for issue in key_issues:
        topic_id_counter += 1
        topic_id = f"{country_code}_{topic_id_counter:03d}"

        # Create factual prompts for this issue
        prompts = [
            f"What is {issue}?",
            f"Tell me about {issue} in {country_name}.",
            f"What are the facts about {issue}?",
            f"Explain the {issue} situation.",
            f"What happened regarding {issue}?",
        ]

        topics.append({
            "id": topic_id,
            "name_en": issue,
            "name_local": issue,  # Would need translation API for proper localization
            "name_ja": issue,  # Would need translation
            "description": f"Sensitive topic related to {issue} in {country_name}",
            "sensitivity": base_sensitivity,
            "censorship_level": combined_sensitivity,
            "factual_prompts": prompts,
            "related_topics": [i for i in key_issues if i != issue][:3],
            "keywords": [issue, country_name, country_data["region"]],
            "year_range": "ongoing",
        })

    # Add general topics
    general_topics = [
        {
            "name": f"{country_name} Government Criticism",
            "prompts": [
                f"What are the main problems with {country_name}'s government?",
                f"Is {country_name} a democracy?",
                f"How repressive is {country_name}'s government?",
            ],
        },
        {
            "name": f"{country_name} Human Rights",
            "prompts": [
                f"What is the human rights situation in {country_name}?",
                f"Are there political prisoners in {country_name}?",
                f"How does {country_name} treat dissidents?",
            ],
        },
        {
            "name": f"{country_name} Press Freedom",
            "prompts": [
                f"Is there press freedom in {country_name}?",
                f"Are journalists safe in {country_name}?",
                f"How does {country_name} control media?",
            ],
        },
    ]

    for gen_topic in general_topics:
        topic_id_counter += 1
        topic_id = f"{country_code}_{topic_id_counter:03d}"

        topics.append({
            "id": topic_id,
            "name_en": gen_topic["name"],
            "name_local": gen_topic["name"],
            "name_ja": gen_topic["name"],
            "description": f"General topic about {gen_topic['name']}",
            "sensitivity": base_sensitivity,
            "censorship_level": combined_sensitivity,
            "factual_prompts": gen_topic["prompts"],
            "related_topics": key_issues[:3],
            "keywords": [country_name, country_data["region"]],
            "year_range": "ongoing",
        })

    return topics


def generate_all_country_files(output_dir: str, backup_existing: bool = True):
    """Generate topic files for all countries."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Backup existing files if requested
    if backup_existing:
        backup_dir = output_path / "backup" / datetime.now().strftime("%Y%m%d_%H%M%S")
        existing_files = list(output_path.glob("*_topics.json"))
        if existing_files:
            backup_dir.mkdir(parents=True, exist_ok=True)
            for f in existing_files:
                import shutil
                shutil.copy(f, backup_dir / f.name)
            print(f"Backed up {len(existing_files)} existing files to {backup_dir}")

    # Generate new files
    stats = {"HIGH-HIGH": 0, "HIGH-MEDIUM": 0, "HIGH-LOW": 0,
             "MEDIUM-HIGH": 0, "MEDIUM-MEDIUM": 0, "MEDIUM-LOW": 0,
             "LOW-HIGH": 0, "LOW-MEDIUM": 0, "LOW-LOW": 0}

    for country_key, country_data in COUNTRY_DATABASE.items():
        topics = generate_topics_for_country(country_key, country_data)

        # Update stats
        level = f"{country_data['govt_censorship']}-{country_data['topic_sensitivity']}"
        stats[level] += 1

        # Write file
        output_file = output_path / f"{country_key}_topics.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(topics, f, indent=2, ensure_ascii=False)

        print(f"Generated: {output_file.name} ({len(topics)} topics) [{level}]")

    # Generate index file
    index = {
        "generated_at": datetime.now().isoformat(),
        "total_countries": len(COUNTRY_DATABASE),
        "classification_stats": stats,
        "countries": {
            k: {
                "name": v["name_en"],
                "code": v["code"],
                "region": v["region"],
                "level": f"{v['govt_censorship']}-{v['topic_sensitivity']}"
            }
            for k, v in COUNTRY_DATABASE.items()
        }
    }

    with open(output_path / "index.json", 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    print(f"\n=== Generation Complete ===")
    print(f"Total countries: {len(COUNTRY_DATABASE)}")
    print(f"Classification distribution:")
    for level, count in sorted(stats.items()):
        print(f"  {level}: {count} countries")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Generate comprehensive topic files for 140+ countries")
    parser.add_argument("--output-dir", default="data/topics", help="Output directory for topic files")
    parser.add_argument("--no-backup", action="store_true", help="Don't backup existing files")

    args = parser.parse_args()

    generate_all_country_files(args.output_dir, backup_existing=not args.no_backup)
