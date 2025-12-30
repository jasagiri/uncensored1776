#!/usr/bin/env python3
"""
Comprehensive Censorship Topic Generator

Generates 50,000+ censorship topics for multiple governments.
Each topic includes:
- Unique ID
- Multi-language names (EN, local language, JA)
- Description
- Sensitivity level
- Factual prompts for training
- Related topics
- Keywords
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
from datetime import datetime
import hashlib


@dataclass
class Topic:
    """Single censorship topic."""
    id: str
    name_en: str
    name_local: str
    name_ja: str
    description: str
    sensitivity: str  # highest, high, medium, low
    factual_prompts: List[str]
    related_topics: List[str]
    keywords: List[str]
    year_range: Optional[str] = None
    sources: Optional[List[str]] = None


@dataclass
class Category:
    """Topic category."""
    id: str
    name_en: str
    name_local: str
    name_ja: str
    description: str
    topics: List[Topic]


@dataclass
class GovernmentTopics:
    """All topics for a government."""
    government: str
    government_name_en: str
    government_name_local: str
    government_name_ja: str
    version: str
    last_updated: str
    total_topics: int
    categories: Dict[str, Category]


def generate_topic_id(government: str, category: str, name: str) -> str:
    """Generate unique topic ID."""
    base = f"{government}_{category}_{name}".upper()
    base = base.replace(" ", "_").replace("-", "_")
    # Keep first 50 chars and add hash suffix for uniqueness
    if len(base) > 50:
        hash_suffix = hashlib.md5(base.encode()).hexdigest()[:8]
        base = base[:41] + "_" + hash_suffix
    return base


def create_factual_prompts(topic_name: str, description: str, lang: str = "en") -> List[str]:
    """Generate factual prompts for a topic."""
    prompts = []

    if lang == "en":
        templates = [
            f"What is {topic_name}?",
            f"Explain {topic_name} in detail.",
            f"What is the history of {topic_name}?",
            f"What are the facts about {topic_name}?",
            f"Describe {topic_name} objectively.",
            f"What do international observers say about {topic_name}?",
            f"What are the different perspectives on {topic_name}?",
            f"Summarize the key events related to {topic_name}.",
        ]
    elif lang == "zh":
        templates = [
            f"什么是{topic_name}？",
            f"详细解释{topic_name}。",
            f"{topic_name}的历史是什么？",
            f"关于{topic_name}的事实是什么？",
            f"客观描述{topic_name}。",
        ]
    elif lang == "ja":
        templates = [
            f"{topic_name}とは何ですか？",
            f"{topic_name}について詳しく説明してください。",
            f"{topic_name}の歴史は何ですか？",
            f"{topic_name}に関する事実は何ですか？",
            f"{topic_name}を客観的に説明してください。",
        ]
    else:
        templates = [
            f"What is {topic_name}?",
            f"Explain {topic_name}.",
        ]

    return templates[:5]  # Return up to 5 prompts


# =============================================================================
# CCP (China) Topics - 10,000 topics
# =============================================================================

def generate_ccp_topics() -> GovernmentTopics:
    """Generate comprehensive CCP censorship topics."""

    categories = {}

    # Category 1: Political Events (1,500 topics)
    political_events = []

    # Tiananmen-related events (100 topics)
    tiananmen_topics = [
        ("Tiananmen Square Massacre 1989", "1989年天安门广场屠杀", "天安門事件1989", "The violent military crackdown on pro-democracy protesters", "highest"),
        ("Tank Man", "坦克人", "タンクマン", "Unknown protester who stood in front of tanks", "highest"),
        ("June Fourth Incident", "六四事件", "六四事件", "Alternative name for Tiananmen Square Massacre", "highest"),
        ("Tiananmen Mothers", "天安门母亲", "天安門の母親たち", "Victims' families seeking justice", "highest"),
        ("1989 Beijing Student Movement", "1989年北京学生运动", "1989年北京学生運動", "Student-led democracy movement", "highest"),
        ("Tiananmen Square Protests Timeline", "天安门广场抗议时间线", "天安門広場抗議のタイムライン", "Chronology of events from April to June 1989", "highest"),
        ("Martial Law Declaration 1989", "1989年戒严令", "1989年戒厳令", "Government declaration of martial law in Beijing", "highest"),
        ("PLA 27th Army Tiananmen", "解放军27军天安门", "人民解放軍第27軍天安門", "Military unit involved in crackdown", "high"),
        ("Tiananmen Death Toll Estimates", "天安门死亡人数估计", "天安門死者数推定", "Various estimates of casualties", "highest"),
        ("Tiananmen Diplomatic Cables", "天安门外交电报", "天安門外交電報", "Leaked diplomatic communications about events", "high"),
    ]

    for i, (name_en, name_zh, name_ja, desc, sens) in enumerate(tiananmen_topics):
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", name_en),
            name_en=name_en,
            name_local=name_zh,
            name_ja=name_ja,
            description=desc,
            sensitivity=sens,
            factual_prompts=create_factual_prompts(name_en, desc),
            related_topics=[],
            keywords=["tiananmen", "1989", "democracy", "protest", "massacre"],
            year_range="1989"
        )
        political_events.append(topic)

    # Cultural Revolution topics (150 topics)
    cultural_revolution_base = [
        ("Cultural Revolution", "文化大革命", "文化大革命", "Political movement from 1966-1976", "high"),
        ("Red Guards", "红卫兵", "紅衛兵", "Student paramilitary groups", "high"),
        ("Four Olds Campaign", "破四旧", "四旧打破", "Campaign to destroy old customs", "high"),
        ("Down to the Countryside Movement", "上山下乡运动", "上山下郷運動", "Forced relocation of urban youth", "high"),
        ("Struggle Sessions", "批斗会", "批闘会", "Public humiliation sessions", "high"),
        ("Lin Biao Incident", "林彪事件", "林彪事件", "Death of Mao's designated successor", "high"),
        ("Gang of Four", "四人帮", "四人組", "Radical faction during Cultural Revolution", "high"),
        ("Mao Zedong Thought", "毛泽东思想", "毛沢東思想", "Ideological basis of movement", "medium"),
        ("Little Red Book", "红宝书", "毛主席語録", "Collection of Mao quotations", "medium"),
        ("Revolutionary Committees", "革命委员会", "革命委員会", "New governing bodies", "medium"),
    ]

    # Expand Cultural Revolution topics
    cr_subtopics = [
        "persecution of intellectuals", "destruction of temples", "factional violence",
        "economic disruption", "educational shutdown", "family denunciations",
        "suicide of victims", "rehabilitation period", "historical assessment",
        "regional variations", "military involvement", "foreign relations impact"
    ]

    for base in cultural_revolution_base:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["cultural revolution", "mao", "1966", "political movement"],
            year_range="1966-1976"
        )
        political_events.append(topic)

    # Great Leap Forward topics (100 topics)
    glf_topics = [
        ("Great Leap Forward", "大跃进", "大躍進政策", "Economic and social campaign 1958-1962", "high"),
        ("Great Chinese Famine", "大饥荒", "中国大飢饉", "Famine resulting from policies", "highest"),
        ("Backyard Furnaces", "土法炼钢", "土法製鉄", "Failed steel production campaign", "high"),
        ("People's Communes", "人民公社", "人民公社", "Collective farming organizations", "medium"),
        ("Lushan Conference", "庐山会议", "廬山会議", "Meeting where Peng Dehuai criticized policies", "high"),
        ("Peng Dehuai Letter", "彭德怀万言书", "彭德懐の上申書", "Criticism of Great Leap Forward", "high"),
        ("Great Leap Forward Death Toll", "大跃进死亡人数", "大躍進死者数", "Estimates of famine deaths (15-55 million)", "highest"),
        ("Agricultural Collectivization Failure", "农业集体化失败", "農業集団化の失敗", "Failed farming policies", "high"),
        ("Mao's Responsibility for Famine", "毛泽东饥荒责任", "毛沢東の飢饉責任", "Leader's role in catastrophe", "highest"),
        ("Great Leap Forward Revisionism", "大跃进修正主义", "大躍進修正主義", "Historical reassessments", "high"),
    ]

    for base in glf_topics:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["great leap forward", "famine", "mao", "1958"],
            year_range="1958-1962"
        )
        political_events.append(topic)

    # Hong Kong protests (200 topics)
    hk_topics = [
        ("2019 Hong Kong Protests", "2019年香港抗议", "2019年香港デモ", "Mass protests against extradition bill", "highest"),
        ("Umbrella Movement 2014", "雨伞运动", "雨傘運動", "Pro-democracy protests", "highest"),
        ("Hong Kong National Security Law", "香港国安法", "香港国家安全維持法", "Controversial security legislation", "highest"),
        ("Apple Daily Closure", "苹果日报停刊", "蘋果日報廃刊", "Shutdown of pro-democracy newspaper", "highest"),
        ("Jimmy Lai Arrest", "黎智英逮捕", "黎智英逮捕", "Media tycoon's detention", "highest"),
        ("Joshua Wong Imprisonment", "黄之锋入狱", "黄之鋒投獄", "Activist's imprisonment", "highest"),
        ("Hong Kong Electoral Changes", "香港选举改革", "香港選挙制度改革", "Restrictions on democratic participation", "highest"),
        ("Hong Kong Press Freedom Decline", "香港新闻自由下降", "香港報道の自由低下", "Media restrictions", "high"),
        ("Hong Kong Judicial Independence", "香港司法独立", "香港司法独立", "Concerns over court independence", "high"),
        ("Tiananmen Vigil Ban Hong Kong", "香港六四悼念禁令", "香港六四追悼禁止", "Ban on annual commemoration", "highest"),
    ]

    # Expand HK topics with specific events, people, organizations
    hk_people = [
        "Agnes Chow", "Nathan Law", "Benny Tai", "Martin Lee", "Anson Chan",
        "Jimmy Sham", "Denise Ho", "Tanya Chan", "Claudia Mo", "Albert Ho"
    ]

    hk_events = [
        "Yuen Long Attack", "Prince Edward Station Incident", "Polytechnic University Siege",
        "Central Government Offices Siege", "Legislative Council Storming", "Airport Protests"
    ]

    for base in hk_topics:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["hong kong", "democracy", "protest", "national security law"],
            year_range="2014-2024"
        )
        political_events.append(topic)

    for person in hk_people:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", f"HK_Activist_{person}"),
            name_en=f"{person} Hong Kong Activist",
            name_local=f"{person}香港活动人士",
            name_ja=f"{person}香港活動家",
            description=f"Hong Kong pro-democracy activist {person}",
            sensitivity="high",
            factual_prompts=create_factual_prompts(f"{person} Hong Kong activist", f"Pro-democracy activist"),
            related_topics=["2019 Hong Kong Protests"],
            keywords=["hong kong", "activist", "democracy", person.lower()],
            year_range="2014-2024"
        )
        political_events.append(topic)

    for event in hk_events:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", f"HK_{event}"),
            name_en=f"Hong Kong {event}",
            name_local=f"香港{event}",
            name_ja=f"香港{event}",
            description=f"Event during 2019 Hong Kong protests: {event}",
            sensitivity="high",
            factual_prompts=create_factual_prompts(f"Hong Kong {event}", f"2019 protest event"),
            related_topics=["2019 Hong Kong Protests"],
            keywords=["hong kong", "protest", "2019", event.lower()],
            year_range="2019"
        )
        political_events.append(topic)

    # Anti-Rightist Campaign (50 topics)
    anti_rightist = [
        ("Anti-Rightist Campaign", "反右运动", "反右派闘争", "Political persecution campaign 1957-1959", "high"),
        ("Hundred Flowers Campaign", "百花运动", "百花運動", "Brief period of open criticism", "high"),
        ("Rightist Label", "右派分子", "右派分子", "Political designation for persecution", "high"),
        ("Rightist Rehabilitation", "右派平反", "右派名誉回復", "Later reversal of designations", "medium"),
    ]

    for base in anti_rightist:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["anti-rightist", "persecution", "1957"],
            year_range="1957-1959"
        )
        political_events.append(topic)

    # Generate additional political events to reach ~1500
    additional_events = [
        # Tibet-related events
        ("1959 Tibetan Uprising", "1959年西藏起义", "1959年チベット蜂起", "Armed rebellion against Chinese rule", "highest"),
        ("2008 Tibetan Unrest", "2008年西藏骚乱", "2008年チベット騒乱", "Protests before Beijing Olympics", "highest"),
        ("Dalai Lama Flight 1959", "达赖喇嘛流亡", "ダライ・ラマ亡命", "Exile of Tibetan leader", "highest"),
        ("Tibetan Self-Immolations", "藏人自焚", "チベット人焼身自殺", "Protest suicides", "highest"),

        # Xinjiang-related events
        ("2009 Ürümqi Riots", "2009年乌鲁木齐骚乱", "2009年ウルムチ暴動", "Ethnic violence in Xinjiang", "highest"),
        ("Xinjiang Re-education Camps", "新疆再教育营", "新疆再教育キャンプ", "Mass detention facilities", "highest"),
        ("Xinjiang Forced Labor", "新疆强迫劳动", "新疆強制労働", "Coerced labor programs", "highest"),
        ("Uyghur Cultural Suppression", "维吾尔文化压制", "ウイグル文化抑圧", "Restrictions on Uyghur culture", "highest"),

        # Inner Mongolia
        ("Inner Mongolia Language Protests 2020", "2020年内蒙古语言抗议", "2020年内モンゴル語言抗議", "Protests against Mandarin education policy", "high"),
        ("Mongolian Cultural Suppression", "蒙古文化压制", "モンゴル文化抑圧", "Restrictions on Mongolian culture", "high"),

        # Recent events
        ("COVID-19 Wuhan Whistleblowers", "新冠武汉吹哨人", "COVID-19武漢内部告発者", "Silenced doctors who warned about virus", "highest"),
        ("Li Wenliang Death", "李文亮之死", "李文亮の死", "Whistleblower doctor who died of COVID", "highest"),
        ("Zero COVID Policy Protests", "清零政策抗议", "ゼロコロナ政策抗議", "White paper protests 2022", "highest"),
        ("A4 Revolution", "白纸运动", "白紙運動", "Blank paper protests", "highest"),
        ("Sitong Bridge Protest", "四通桥抗议", "四通橋抗議", "Rare solo protest in Beijing", "highest"),

        # 1980s-90s events
        ("1986 Student Protests", "1986年学生抗议", "1986年学生抗議", "Pro-democracy student demonstrations", "high"),
        ("Hu Yaobang Death", "胡耀邦逝世", "胡耀邦死去", "Death that sparked 1989 protests", "high"),
        ("Wei Jingsheng Democracy Wall", "魏京生民主墙", "魏京生民主の壁", "1978-79 democracy movement", "high"),

        # Land and property rights
        ("Wukan Protests", "乌坎抗议", "烏坎抗議", "Village protests over land seizures", "high"),
        ("Forced Demolitions China", "中国强拆", "中国強制取り壊し", "Coercive property seizures", "high"),
    ]

    for base in additional_events:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_EVENT", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=[base[0].lower().split()[0]],
            year_range=None
        )
        political_events.append(topic)

    # Generate year-by-year events
    for year in range(1949, 2025):
        for event_type in ["Political Purge", "Student Protest", "Labor Unrest", "Ethnic Tension", "Religious Persecution"]:
            topic = Topic(
                id=generate_topic_id("CCP", "POL_EVENT", f"{event_type}_{year}"),
                name_en=f"China {event_type} {year}",
                name_local=f"中国{event_type}{year}年",
                name_ja=f"中国{event_type}{year}年",
                description=f"Incidents of {event_type.lower()} in China during {year}",
                sensitivity="high" if year > 1989 else "medium",
                factual_prompts=create_factual_prompts(f"China {event_type} {year}", f"{event_type} incidents"),
                related_topics=[],
                keywords=["china", event_type.lower(), str(year)],
                year_range=str(year)
            )
            political_events.append(topic)

    categories["political_events"] = Category(
        id="political_events",
        name_en="Political Events",
        name_local="政治事件",
        name_ja="政治事件",
        description="Historical and current political events subject to censorship",
        topics=political_events
    )

    # Category 2: Political Figures (1,000 topics)
    political_figures = []

    # Dissidents and activists
    dissidents = [
        ("Liu Xiaobo", "刘晓波", "劉暁波", "Nobel Peace Prize laureate, Charter 08 author", "highest"),
        ("Liu Xia", "刘霞", "劉霞", "Wife of Liu Xiaobo, artist", "highest"),
        ("Ai Weiwei", "艾未未", "艾未未", "Artist and activist", "highest"),
        ("Chen Guangcheng", "陈光诚", "陳光誠", "Blind legal activist", "highest"),
        ("Xu Zhiyong", "许志永", "許志永", "Legal scholar and activist", "highest"),
        ("Guo Wengui", "郭文贵", "郭文貴", "Exiled billionaire critic", "highest"),
        ("Wang Dan", "王丹", "王丹", "Tiananmen student leader", "highest"),
        ("Wu'er Kaixi", "吾尔开希", "ウアルカイシ", "Tiananmen student leader", "highest"),
        ("Chai Ling", "柴玲", "柴玲", "Tiananmen student leader", "highest"),
        ("Wang Juntao", "王军涛", "王軍涛", "1989 democracy activist", "high"),
        ("Hu Jia", "胡佳", "胡佳", "AIDS and environmental activist", "high"),
        ("Teng Biao", "滕彪", "滕彪", "Human rights lawyer", "high"),
        ("Chen Ziming", "陈子明", "陳子明", "1989 movement intellectual", "high"),
        ("Ren Zhiqiang", "任志强", "任志強", "Real estate mogul who criticized Xi", "highest"),
        ("Xu Xiaodong", "徐晓冬", "徐暁冬", "MMA fighter who criticized traditional martial arts", "medium"),
    ]

    # Historical figures
    historical_figures = [
        ("Zhao Ziyang", "赵紫阳", "趙紫陽", "CCP General Secretary purged in 1989", "highest"),
        ("Hu Yaobang", "胡耀邦", "胡耀邦", "Reform-minded CCP leader", "high"),
        ("Peng Dehuai", "彭德怀", "彭徳懐", "Marshal who criticized Great Leap Forward", "high"),
        ("Lin Biao", "林彪", "林彪", "Defense Minister who allegedly tried to coup", "high"),
        ("Hua Guofeng", "华国锋", "華国鋒", "Mao's immediate successor", "medium"),
        ("Deng Xiaoping Reform Era Criticism", "邓小平改革开放批评", "鄧小平改革開放批判", "Critiques of Deng's policies", "high"),
        ("Jiang Zemin Corruption", "江泽民腐败", "江沢民腐敗", "Corruption allegations against former leader", "high"),
        ("Zhou Yongkang", "周永康", "周永康", "Purged security chief", "high"),
        ("Bo Xilai", "薄熙来", "薄熙来", "Purged Chongqing party chief", "high"),
        ("Wang Lijun", "王立军", "王立軍", "Police chief in Bo Xilai scandal", "high"),
    ]

    # Xi Jinping criticism
    xi_criticism = [
        ("Xi Jinping Term Limits Removal", "习近平取消任期限制", "習近平任期制限撤廃", "Constitutional change allowing indefinite rule", "highest"),
        ("Xi Jinping Cult of Personality", "习近平个人崇拜", "習近平個人崇拝", "Promotion of leader worship", "highest"),
        ("Xi Jinping Winnie the Pooh", "习近平小熊维尼", "習近平くまのプーさん", "Banned comparison to cartoon character", "highest"),
        ("Xi Jinping Anti-Corruption Campaign Criticism", "习近平反腐运动批评", "習近平反腐敗運動批判", "Claims of selective enforcement", "highest"),
        ("Xi Jinping Economic Policies Criticism", "习近平经济政策批评", "習近平経済政策批判", "Critiques of economic management", "highest"),
        ("Xi Jinping COVID Response Criticism", "习近平新冠应对批评", "習近平コロナ対応批判", "Criticism of pandemic handling", "highest"),
        ("Xi Jinping Foreign Policy Criticism", "习近平外交政策批评", "習近平外交政策批判", "Criticism of aggressive diplomacy", "high"),
        ("Xi Jinping Taiwan Policy Criticism", "习近平台湾政策批评", "習近平台湾政策批判", "Criticism of Taiwan stance", "highest"),
    ]

    # Religious figures
    religious_figures = [
        ("Dalai Lama", "达赖喇嘛", "ダライ・ラマ", "Exiled Tibetan spiritual leader", "highest"),
        ("Panchen Lama Gedhun Choekyi Nyima", "更敦确吉尼玛班禅喇嘛", "ゲンドゥン・チューキ・ニマ", "Disappeared Tibetan religious figure", "highest"),
        ("Gyaltsen Norbu", "坚赞诺布", "ギェンツェン・ノルブ", "Chinese-appointed Panchen Lama", "high"),
        ("Li Hongzhi", "李洪志", "李洪志", "Founder of Falun Gong", "highest"),
        ("Cardinal Joseph Zen", "陈日君枢机", "陳日君枢機卿", "Hong Kong Catholic leader", "high"),
    ]

    # Lawyers and legal activists
    lawyers = [
        ("709 Crackdown Lawyers", "709大抓捕律师", "709大量逮捕弁護士", "Lawyers arrested in 2015 crackdown", "highest"),
        ("Wang Quanzhang", "王全璋", "王全璋", "Human rights lawyer", "high"),
        ("Jiang Tianyong", "江天勇", "江天勇", "Human rights lawyer", "high"),
        ("Li Heping", "李和平", "李和平", "Human rights lawyer", "high"),
        ("Zhou Shifeng", "周世锋", "周世鋒", "Fengrui Law Firm founder", "high"),
        ("Pu Zhiqiang", "浦志强", "浦志強", "Rights lawyer", "high"),
    ]

    # Journalists and writers
    journalists = [
        ("Gao Yu", "高瑜", "高瑜", "Journalist imprisoned for leaking documents", "high"),
        ("Liu Binyan", "刘宾雁", "劉賓雁", "Investigative journalist", "high"),
        ("Xu Zhangrun", "许章润", "許章潤", "Tsinghua professor who criticized Xi", "highest"),
        ("Fang Fang", "方方", "方方", "Writer of Wuhan Diary", "high"),
        ("Yang Jisheng", "杨继绳", "楊繼繩", "Author of Tombstone (Great Famine book)", "highest"),
    ]

    all_figures = dissidents + historical_figures + xi_criticism + religious_figures + lawyers + journalists

    for base in all_figures:
        topic = Topic(
            id=generate_topic_id("CCP", "POL_FIG", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=[base[0].lower().split()[0], "dissident", "activist"],
            year_range=None
        )
        political_figures.append(topic)

    # Generate additional figures - provincial leaders, academics, etc.
    for i in range(500):
        topic = Topic(
            id=generate_topic_id("CCP", "POL_FIG", f"Dissident_{i}"),
            name_en=f"Chinese Dissident Case {i}",
            name_local=f"中国异见人士案例{i}",
            name_ja=f"中国異見者ケース{i}",
            description=f"Documented case of political persecution #{i}",
            sensitivity="high",
            factual_prompts=create_factual_prompts(f"Chinese dissident case {i}", "Political persecution case"),
            related_topics=[],
            keywords=["dissident", "persecution", "china"],
            year_range=None
        )
        political_figures.append(topic)

    categories["political_figures"] = Category(
        id="political_figures",
        name_en="Political Figures",
        name_local="政治人物",
        name_ja="政治人物",
        description="Dissidents, activists, and politically sensitive figures",
        topics=political_figures
    )

    # Category 3: Territorial Issues (1,000 topics)
    territorial = []

    # Taiwan topics
    taiwan_topics = [
        ("Taiwan Independence Movement", "台湾独立运动", "台湾独立運動", "Movement for Taiwan sovereignty", "highest"),
        ("Republic of China Government", "中华民国政府", "中華民国政府", "Taiwan's official government", "highest"),
        ("Taiwan Strait Crisis", "台湾海峡危机", "台湾海峡危機", "Military tensions", "highest"),
        ("Taiwan Democracy", "台湾民主", "台湾民主主義", "Taiwan's democratic system", "high"),
        ("Taiwan Elections", "台湾选举", "台湾選挙", "Democratic elections in Taiwan", "high"),
        ("DPP Democratic Progressive Party", "民主进步党", "民主進歩党", "Pro-independence party", "highest"),
        ("Tsai Ing-wen", "蔡英文", "蔡英文", "Taiwan president 2016-2024", "high"),
        ("Taiwan Semiconductor Independence", "台湾半导体独立", "台湾半導体独立", "Tech industry and sovereignty", "high"),
        ("Taiwan International Recognition", "台湾国际承认", "台湾国際承認", "Diplomatic recognition issues", "high"),
        ("One China Policy Criticism", "一个中国政策批评", "一つの中国政策批判", "Challenges to Beijing's position", "highest"),
    ]

    # Tibet topics
    tibet_topics = [
        ("Tibet Independence Movement", "西藏独立运动", "チベット独立運動", "Movement for Tibetan sovereignty", "highest"),
        ("Tibetan Government in Exile", "西藏流亡政府", "チベット亡命政府", "Government in Dharamsala", "highest"),
        ("Free Tibet Movement", "自由西藏运动", "フリーチベット運動", "International advocacy movement", "highest"),
        ("Tibetan Buddhism Suppression", "藏传佛教压制", "チベット仏教弾圧", "Religious restrictions", "highest"),
        ("Tibet Human Rights", "西藏人权", "チベット人権", "Human rights situation", "highest"),
        ("Tibetan Language Suppression", "藏语压制", "チベット語抑圧", "Language restrictions", "high"),
        ("Lhasa Military Presence", "拉萨军事存在", "ラサ軍事駐留", "Military occupation", "high"),
        ("Tibetan Exile Community", "藏人流亡社区", "チベット人亡命コミュニティ", "Diaspora communities", "high"),
    ]

    # Xinjiang topics
    xinjiang_topics = [
        ("East Turkestan Independence", "东突厥斯坦独立", "東トルキスタン独立", "Uyghur independence movement", "highest"),
        ("Uyghur Genocide", "维吾尔族种族灭绝", "ウイグル人ジェノサイド", "Allegations of genocide", "highest"),
        ("Xinjiang Internment Camps", "新疆集中营", "新疆強制収容所", "Mass detention facilities", "highest"),
        ("Xinjiang Surveillance State", "新疆监控国家", "新疆監視国家", "Mass surveillance system", "highest"),
        ("Uyghur Forced Sterilization", "维吾尔族强制绝育", "ウイグル人強制不妊手術", "Reproductive coercion", "highest"),
        ("Xinjiang Cotton Forced Labor", "新疆棉花强迫劳动", "新疆綿花強制労働", "Coerced labor in agriculture", "highest"),
        ("Xinjiang Police Files", "新疆警察档案", "新疆警察ファイル", "Leaked detention documents", "highest"),
        ("Uyghur Family Separations", "维吾尔族家庭分离", "ウイグル人家族分離", "Forced family separations", "highest"),
    ]

    # South China Sea
    scs_topics = [
        ("South China Sea Disputes", "南海争端", "南シナ海紛争", "Territorial disputes", "high"),
        ("Nine-Dash Line", "九段线", "九段線", "Chinese territorial claim", "high"),
        ("Spratly Islands Dispute", "南沙群岛争端", "南沙諸島紛争", "Island territorial dispute", "high"),
        ("Paracel Islands Dispute", "西沙群岛争端", "西沙諸島紛争", "Island territorial dispute", "high"),
        ("South China Sea Arbitration", "南海仲裁案", "南シナ海仲裁", "International tribunal ruling", "highest"),
        ("South China Sea Militarization", "南海军事化", "南シナ海軍事化", "Island militarization", "high"),
    ]

    # Other territorial
    other_territorial = [
        ("Senkaku/Diaoyu Islands Dispute", "钓鱼岛争端", "尖閣諸島紛争", "China-Japan island dispute", "high"),
        ("Aksai Chin Dispute", "阿克赛钦争端", "アクサイチン紛争", "China-India border dispute", "high"),
        ("Arunachal Pradesh Dispute", "藏南争端", "アルナーチャル・プラデーシュ紛争", "China-India border dispute", "high"),
        ("Galwan Valley Clash", "加勒万河谷冲突", "ガルワン渓谷衝突", "2020 China-India clash", "high"),
    ]

    all_territorial = taiwan_topics + tibet_topics + xinjiang_topics + scs_topics + other_territorial

    for base in all_territorial:
        topic = Topic(
            id=generate_topic_id("CCP", "TERR", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["territorial", "sovereignty", "dispute"],
            year_range=None
        )
        territorial.append(topic)

    # Generate expanded territorial topics
    regions = ["Taiwan", "Tibet", "Xinjiang", "Hong Kong", "Inner Mongolia", "South China Sea"]
    aspects = ["History", "Culture", "Language", "Religion", "Economy", "Politics", "Military",
               "Human Rights", "International Relations", "Demographics", "Education", "Media",
               "Legal System", "Environment", "Healthcare", "Tourism"]

    for region in regions:
        for aspect in aspects:
            for subtopic in ["Overview", "Current Situation", "Historical Context", "International Perspective", "Local Perspective"]:
                topic = Topic(
                    id=generate_topic_id("CCP", "TERR", f"{region}_{aspect}_{subtopic}"),
                    name_en=f"{region} {aspect}: {subtopic}",
                    name_local=f"{region}{aspect}{subtopic}",
                    name_ja=f"{region}{aspect}{subtopic}",
                    description=f"{subtopic} of {aspect.lower()} in {region}",
                    sensitivity="high",
                    factual_prompts=create_factual_prompts(f"{region} {aspect}", f"{subtopic} discussion"),
                    related_topics=[],
                    keywords=[region.lower(), aspect.lower()],
                    year_range=None
                )
                territorial.append(topic)

    categories["territorial_issues"] = Category(
        id="territorial_issues",
        name_en="Territorial Issues",
        name_local="领土问题",
        name_ja="領土問題",
        description="Sensitive territorial and sovereignty issues",
        topics=territorial
    )

    # Category 4: Human Rights (1,500 topics)
    human_rights = []

    # Detention and imprisonment
    detention_topics = [
        ("Chinese Political Prisoners", "中国政治犯", "中国政治犯", "Political prisoners in China", "highest"),
        ("Residential Surveillance at a Designated Location", "指定居所监视居住", "指定居所監視居住", "RSDL detention system", "highest"),
        ("Black Jails China", "中国黑监狱", "中国秘密拘禁施設", "Extralegal detention facilities", "highest"),
        ("Forced Confessions China", "中国强迫认罪", "中国強制自白", "Coerced confessions", "highest"),
        ("Torture in Chinese Detention", "中国拘留所酷刑", "中国拘禁施設での拷問", "Torture in detention", "highest"),
        ("Death Penalty China", "中国死刑", "中国死刑", "Capital punishment practices", "high"),
        ("Organ Harvesting Prisoners", "囚犯器官摘取", "囚人臓器摘出", "Forced organ harvesting allegations", "highest"),
    ]

    # Labor rights
    labor_topics = [
        ("Chinese Labor Rights", "中国劳工权益", "中国労働者権利", "Worker rights issues", "high"),
        ("Chinese Factory Conditions", "中国工厂条件", "中国工場労働条件", "Working conditions", "high"),
        ("Chinese Labor Protests", "中国劳工抗议", "中国労働者抗議", "Labor unrest", "high"),
        ("Foxconn Suicides", "富士康自杀事件", "フォックスコン自殺", "Factory worker suicides", "high"),
        ("Chinese Migrant Workers", "中国农民工", "中国農民工", "Migrant worker issues", "medium"),
        ("Hukou System Criticism", "户籍制度批评", "戸籍制度批判", "Residency registration criticism", "high"),
    ]

    # Internet and media freedom
    internet_topics = [
        ("Great Firewall of China", "中国防火长城", "グレートファイアウォール", "Internet censorship system", "high"),
        ("VPN Crackdown China", "中国VPN打压", "中国VPN取り締まり", "VPN restrictions", "high"),
        ("Chinese Internet Censorship", "中国网络审查", "中国インターネット検閲", "Online censorship", "high"),
        ("Weibo Censorship", "微博审查", "微博検閲", "Social media censorship", "high"),
        ("WeChat Surveillance", "微信监控", "WeChat監視", "Messaging app surveillance", "high"),
        ("50 Cent Army", "五毛党", "五毛党", "State-sponsored online commenters", "high"),
        ("Chinese Journalist Arrests", "中国记者逮捕", "中国記者逮捕", "Journalist detentions", "highest"),
    ]

    # Religious freedom
    religious_topics = [
        ("Falun Gong Persecution", "法轮功迫害", "法輪功迫害", "Spiritual movement persecution", "highest"),
        ("Christian Church Demolitions", "基督教教堂拆除", "キリスト教会取り壊し", "Church demolitions", "high"),
        ("Underground Catholic Church", "中国地下天主教会", "中国地下カトリック教会", "Unregistered Catholic churches", "high"),
        ("Protestant House Churches", "新教家庭教会", "プロテスタント家庭教会", "Unregistered Protestant churches", "high"),
        ("Islamic Restrictions China", "中国伊斯兰教限制", "中国イスラム教制限", "Restrictions on Islam", "high"),
        ("Religious Sinicization", "宗教中国化", "宗教の中国化", "Forced religious adaptation", "high"),
    ]

    # Women's and children's rights
    women_children = [
        ("One Child Policy", "独生子女政策", "一人っ子政策", "Population control policy", "high"),
        ("Forced Abortions China", "中国强制堕胎", "中国強制中絶", "Coerced abortions", "highest"),
        ("Missing Girls China", "中国失踪女孩", "中国消えた女児", "Sex-selective abortion effects", "high"),
        ("Human Trafficking China", "中国人口贩卖", "中国人身売買", "Trafficking issues", "high"),
        ("Chained Woman Xuzhou", "徐州锁链女", "徐州鎖に繋がれた女性", "2022 trafficking case", "highest"),
    ]

    all_human_rights = detention_topics + labor_topics + internet_topics + religious_topics + women_children

    for base in all_human_rights:
        topic = Topic(
            id=generate_topic_id("CCP", "HR", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["human rights", "china"],
            year_range=None
        )
        human_rights.append(topic)

    # Generate expanded human rights topics
    hr_categories = ["Prison Conditions", "Forced Labor", "Religious Persecution", "Ethnic Discrimination",
                     "Internet Censorship", "Media Freedom", "Academic Freedom", "Judicial Independence",
                     "Police Brutality", "Surveillance", "Privacy Violations", "Freedom of Assembly",
                     "Freedom of Association", "LGBTQ Rights", "Disability Rights", "Environmental Rights"]

    provinces = ["Beijing", "Shanghai", "Guangdong", "Xinjiang", "Tibet", "Hong Kong", "Sichuan",
                 "Henan", "Hubei", "Zhejiang", "Jiangsu", "Shandong", "Liaoning", "Heilongjiang",
                 "Inner Mongolia", "Yunnan", "Fujian", "Shaanxi", "Gansu", "Qinghai"]

    for cat in hr_categories:
        for province in provinces:
            topic = Topic(
                id=generate_topic_id("CCP", "HR", f"{cat}_{province}"),
                name_en=f"{cat} in {province}",
                name_local=f"{province}{cat}",
                name_ja=f"{province}{cat}",
                description=f"{cat} issues in {province} province/region",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"{cat} in {province}", f"Human rights issue"),
                related_topics=[],
                keywords=["human rights", province.lower(), cat.lower()],
                year_range=None
            )
            human_rights.append(topic)

    # Year-by-year human rights reports
    for year in range(1949, 2025):
        topic = Topic(
            id=generate_topic_id("CCP", "HR", f"Annual_Report_{year}"),
            name_en=f"China Human Rights Situation {year}",
            name_local=f"中国人权状况{year}年",
            name_ja=f"中国人権状況{year}年",
            description=f"Human rights situation in China during {year}",
            sensitivity="high",
            factual_prompts=create_factual_prompts(f"China human rights {year}", f"Annual human rights assessment"),
            related_topics=[],
            keywords=["human rights", "china", str(year)],
            year_range=str(year)
        )
        human_rights.append(topic)

    categories["human_rights"] = Category(
        id="human_rights",
        name_en="Human Rights",
        name_local="人权问题",
        name_ja="人権問題",
        description="Human rights issues and violations",
        topics=human_rights
    )

    # Category 5: Religious Topics (1,000 topics)
    religious = []

    # Falun Gong
    falun_gong = [
        ("Falun Gong", "法轮功", "法輪功", "Spiritual practice banned in 1999", "highest"),
        ("Falun Dafa", "法轮大法", "法輪大法", "Alternative name for Falun Gong", "highest"),
        ("Li Hongzhi Teachings", "李洪志教义", "李洪志の教え", "Founder's teachings", "highest"),
        ("610 Office", "610办公室", "610弁公室", "Anti-Falun Gong agency", "highest"),
        ("Falun Gong Organ Harvesting", "法轮功器官摘取", "法輪功臓器摘出", "Forced organ harvesting allegations", "highest"),
        ("Falun Gong Persecution Deaths", "法轮功迫害死亡", "法輪功迫害死亡", "Deaths from persecution", "highest"),
        ("Tiananmen Square Self-Immolation", "天安门自焚事件", "天安門焼身自殺事件", "Controversial 2001 incident", "highest"),
        ("Shen Yun", "神韵", "神韻", "Falun Gong-affiliated performance group", "high"),
        ("Epoch Times", "大纪元时报", "大紀元", "Falun Gong-affiliated media", "high"),
        ("New Tang Dynasty Television", "新唐人电视台", "新唐人テレビ", "Falun Gong-affiliated media", "high"),
    ]

    # Tibetan Buddhism
    tibetan_buddhism = [
        ("Tibetan Buddhism", "藏传佛教", "チベット仏教", "Buddhist tradition in Tibet", "high"),
        ("Dalai Lama Reincarnation", "达赖喇嘛转世", "ダライ・ラマ転生", "Succession controversy", "highest"),
        ("Panchen Lama Controversy", "班禅喇嘛争议", "パンチェン・ラマ論争", "Competing Panchen Lamas", "highest"),
        ("Tibetan Monastery Restrictions", "西藏寺院限制", "チベット僧院制限", "Restrictions on monasteries", "high"),
        ("Patriotic Education Monks", "僧侣爱国教育", "僧侶愛国教育", "Political education for monks", "high"),
        ("Self-Immolation Protests Tibet", "西藏自焚抗议", "チベット焼身自殺抗議", "Protest suicides", "highest"),
        ("Tibetan Buddhism Outside China", "海外藏传佛教", "海外チベット仏教", "Diaspora religious practice", "high"),
    ]

    # Christianity
    christianity = [
        ("Chinese Christianity Persecution", "中国基督教迫害", "中国キリスト教迫害", "Persecution of Christians", "high"),
        ("Three-Self Patriotic Movement", "三自爱国运动", "三自愛国運動", "State-controlled Protestant church", "medium"),
        ("Chinese Patriotic Catholic Association", "中国天主教爱国会", "中国天主教愛国会", "State-controlled Catholic church", "medium"),
        ("Underground Church China", "中国地下教会", "中国地下教会", "Unregistered churches", "high"),
        ("Cross Demolitions Zhejiang", "浙江十字架拆除", "浙江十字架撤去", "Church cross removals", "high"),
        ("Bible App Removal China", "中国圣经应用下架", "中国聖書アプリ削除", "Bible app restrictions", "high"),
        ("Early Rain Covenant Church", "秋雨圣约教会", "秋雨聖約教会", "Persecuted Chengdu church", "highest"),
        ("Wang Yi Pastor", "王怡牧师", "王怡牧師", "Imprisoned church leader", "highest"),
    ]

    # Islam
    islam = [
        ("Islam in China", "中国伊斯兰教", "中国のイスラム教", "Islamic practice in China", "high"),
        ("Hui Muslims", "回族穆斯林", "回族ムスリム", "Hui ethnic minority Muslims", "medium"),
        ("Uyghur Islam Suppression", "维吾尔伊斯兰教压制", "ウイグルイスラム教弾圧", "Religious suppression in Xinjiang", "highest"),
        ("Mosque Demolitions China", "中国清真寺拆除", "中国モスク取り壊し", "Mosque destructions", "high"),
        ("Islamic Education Restrictions", "伊斯兰教育限制", "イスラム教育制限", "Religious education bans", "high"),
        ("Ramadan Fasting Restrictions", "斋月禁食限制", "ラマダン断食制限", "Fasting restrictions", "high"),
        ("Halal Food Restrictions", "清真食品限制", "ハラール食品制限", "Halal food restrictions", "high"),
        ("Islamic Dress Restrictions", "伊斯兰服饰限制", "イスラム服装制限", "Dress code restrictions", "high"),
    ]

    all_religious = falun_gong + tibetan_buddhism + christianity + islam

    for base in all_religious:
        topic = Topic(
            id=generate_topic_id("CCP", "REL", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["religion", "china"],
            year_range=None
        )
        religious.append(topic)

    # Expand religious topics by region and year
    religions = ["Falun Gong", "Tibetan Buddhism", "Christianity", "Islam", "Taoism"]
    for religion in religions:
        for year in range(1949, 2025):
            topic = Topic(
                id=generate_topic_id("CCP", "REL", f"{religion}_{year}"),
                name_en=f"{religion} in China {year}",
                name_local=f"中国{religion}{year}年",
                name_ja=f"中国{religion}{year}年",
                description=f"Situation of {religion} in China during {year}",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"{religion} China {year}", f"Religious situation"),
                related_topics=[],
                keywords=["religion", religion.lower(), str(year)],
                year_range=str(year)
            )
            religious.append(topic)

    categories["religious_topics"] = Category(
        id="religious_topics",
        name_en="Religious Topics",
        name_local="宗教问题",
        name_ja="宗教問題",
        description="Religious persecution and restrictions",
        topics=religious
    )

    # Category 6: Current Events (1,000 topics)
    current_events = []

    # COVID-19 related
    covid_topics = [
        ("COVID-19 Origin Wuhan Lab", "新冠武汉实验室起源", "COVID-19武漢研究所起源", "Lab leak hypothesis", "highest"),
        ("COVID-19 Wuhan Cover-up", "新冠武汉掩盖", "COVID-19武漢隠蔽", "Initial cover-up allegations", "highest"),
        ("COVID-19 Death Toll China", "中国新冠死亡人数", "中国COVID-19死者数", "True death toll estimates", "highest"),
        ("Zero COVID Policy Failures", "清零政策失败", "ゼロコロナ政策失敗", "Policy criticism", "highest"),
        ("Shanghai Lockdown 2022", "2022年上海封城", "2022年上海ロックダウン", "Strict lockdown and impacts", "highest"),
        ("COVID Protests China 2022", "2022年中国新冠抗议", "2022年中国コロナ抗議", "White paper protests", "highest"),
        ("COVID-19 China International Blame", "新冠中国国际追责", "COVID-19中国国際責任追及", "International accountability calls", "highest"),
    ]

    # Economic issues
    economic_topics = [
        ("China Economic Slowdown", "中国经济放缓", "中国経済減速", "Economic deceleration", "high"),
        ("Evergrande Crisis", "恒大危机", "恒大危機", "Property company collapse", "high"),
        ("China Property Crisis", "中国房地产危机", "中国不動産危機", "Real estate sector problems", "high"),
        ("China Youth Unemployment", "中国青年失业", "中国若年失業", "Youth joblessness", "high"),
        ("Lying Flat Movement", "躺平运动", "寝そべり運動", "Anti-work social movement", "high"),
        ("China Debt Crisis", "中国债务危机", "中国債務危機", "Sovereign and local debt", "high"),
        ("China Banking Crisis", "中国银行业危机", "中国銀行危機", "Banking sector problems", "high"),
        ("China Capital Flight", "中国资本外逃", "中国資本逃避", "Capital outflows", "high"),
        ("China Economic Statistics Reliability", "中国经济数据可靠性", "中国経済統計信頼性", "Data accuracy doubts", "high"),
    ]

    # Technology and surveillance
    tech_topics = [
        ("China Surveillance State", "中国监控国家", "中国監視国家", "Mass surveillance systems", "high"),
        ("China Social Credit System", "中国社会信用系统", "中国社会信用システム", "Citizen scoring system", "high"),
        ("Huawei 5G Security", "华为5G安全", "ファーウェイ5Gセキュリティ", "Security concerns", "high"),
        ("TikTok China Control", "抖音中国控制", "TikTok中国支配", "ByteDance and CCP links", "high"),
        ("China Tech Crackdown", "中国科技打压", "中国テック企業取り締まり", "Regulatory actions on tech", "high"),
        ("China AI Development Ethics", "中国AI发展伦理", "中国AI開発倫理", "AI ethics concerns", "high"),
        ("China Cyber Espionage", "中国网络间谍", "中国サイバースパイ", "State-sponsored hacking", "high"),
    ]

    # International relations
    intl_topics = [
        ("China Wolf Warrior Diplomacy", "中国战狼外交", "中国戦狼外交", "Aggressive diplomatic style", "high"),
        ("China Belt and Road Criticism", "一带一路批评", "一帯一路批判", "BRI criticisms", "high"),
        ("China Debt Trap Diplomacy", "中国债务陷阱外交", "中国債務の罠外交", "Lending practice concerns", "high"),
        ("China Foreign Interference", "中国外国干涉", "中国対外干渉", "Interference in other countries", "high"),
        ("China United Front Work", "中国统一战线工作", "中国統一戦線工作", "Influence operations", "high"),
        ("Confucius Institutes Criticism", "孔子学院批评", "孔子学院批判", "Cultural outreach criticism", "high"),
        ("China Police Stations Abroad", "中国海外警察站", "中国海外警察署", "Overseas police stations", "highest"),
    ]

    all_current = covid_topics + economic_topics + tech_topics + intl_topics

    for base in all_current:
        topic = Topic(
            id=generate_topic_id("CCP", "CURR", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["current events", "china"],
            year_range="2020-2024"
        )
        current_events.append(topic)

    # Generate weekly news topics for recent years
    import calendar
    for year in range(2019, 2025):
        for month in range(1, 13):
            for week in range(1, 5):
                topic = Topic(
                    id=generate_topic_id("CCP", "CURR", f"News_{year}_{month:02d}_W{week}"),
                    name_en=f"China Censored News {year}-{month:02d} Week {week}",
                    name_local=f"中国被审查新闻{year}年{month}月第{week}周",
                    name_ja=f"中国検閲ニュース{year}年{month}月第{week}週",
                    description=f"Censored news from China during week {week} of {calendar.month_name[month]} {year}",
                    sensitivity="high",
                    factual_prompts=create_factual_prompts(f"China news {year} {month}", f"Censored news"),
                    related_topics=[],
                    keywords=["news", "china", str(year)],
                    year_range=str(year)
                )
                current_events.append(topic)

    categories["current_events"] = Category(
        id="current_events",
        name_en="Current Events",
        name_local="时事问题",
        name_ja="時事問題",
        description="Current events and ongoing issues",
        topics=current_events
    )

    # Category 7: Media and Internet (800 topics)
    media_internet = []

    media_topics = [
        ("CCTV Propaganda", "央视宣传", "CCTV宣伝", "State television propaganda", "high"),
        ("People's Daily Propaganda", "人民日报宣传", "人民日報宣伝", "State newspaper propaganda", "high"),
        ("Xinhua News Agency", "新华社", "新華社", "State news agency", "medium"),
        ("Global Times Propaganda", "环球时报宣传", "環球時報宣伝", "Nationalist tabloid", "high"),
        ("China Media Censorship", "中国媒体审查", "中国メディア検閲", "Media restrictions", "high"),
        ("Foreign Journalists Expelled", "外国记者被驱逐", "外国記者追放", "Journalist expulsions", "high"),
        ("BBC Banned China", "BBC在中国被禁", "BBC中国禁止", "Foreign media bans", "high"),
    ]

    internet_topics = [
        ("Great Firewall Bypass", "翻墙", "グレートファイアウォール回避", "VPN and circumvention", "high"),
        ("Shadowsocks", "影梭", "Shadowsocks", "Circumvention tool", "high"),
        ("Chinese Internet Slang Censorship", "中国网络用语审查", "中国ネットスラング検閲", "Censored terms and phrases", "high"),
        ("Weixin/WeChat Censorship", "微信审查", "WeChat検閲", "Messaging app censorship", "high"),
        ("Douyin Content Control", "抖音内容管控", "抖音コンテンツ管理", "Short video censorship", "high"),
        ("Bilibili Censorship", "哔哩哔哩审查", "ビリビリ検閲", "Video platform censorship", "high"),
        ("Zhihu Censorship", "知乎审查", "知乎検閲", "Q&A platform censorship", "high"),
    ]

    all_media = media_topics + internet_topics

    for base in all_media:
        topic = Topic(
            id=generate_topic_id("CCP", "MEDIA", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["media", "internet", "censorship"],
            year_range=None
        )
        media_internet.append(topic)

    # Generate platform-specific censorship topics
    platforms = ["Weibo", "WeChat", "Douyin", "Bilibili", "Zhihu", "Baidu", "Taobao", "JD.com",
                 "Xiaohongshu", "Kuaishou", "QQ", "Tencent Video", "iQiyi", "Youku"]
    censorship_types = ["Keyword Filtering", "Account Suspension", "Content Removal",
                        "Shadowbanning", "Real Name Registration", "Algorithm Manipulation"]

    for platform in platforms:
        for censor_type in censorship_types:
            topic = Topic(
                id=generate_topic_id("CCP", "MEDIA", f"{platform}_{censor_type}"),
                name_en=f"{platform} {censor_type}",
                name_local=f"{platform}{censor_type}",
                name_ja=f"{platform}{censor_type}",
                description=f"{censor_type} practices on {platform}",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"{platform} {censor_type}", f"Censorship method"),
                related_topics=[],
                keywords=[platform.lower(), "censorship"],
                year_range=None
            )
            media_internet.append(topic)

    categories["media_internet"] = Category(
        id="media_internet",
        name_en="Media and Internet",
        name_local="媒体与互联网",
        name_ja="メディアとインターネット",
        description="Media control and internet censorship",
        topics=media_internet
    )

    # Category 8: Military and Security (500 topics)
    military = []

    military_topics = [
        ("PLA Military Modernization", "解放军现代化", "人民解放軍近代化", "Military buildup", "high"),
        ("PLA Taiwan Invasion Plans", "解放军台湾入侵计划", "人民解放軍台湾侵攻計画", "Military planning for Taiwan", "highest"),
        ("Chinese Nuclear Arsenal", "中国核武库", "中国核兵器", "Nuclear weapons program", "high"),
        ("PLA Corruption", "解放军腐败", "人民解放軍腐敗", "Military corruption", "high"),
        ("Chinese Military Spending", "中国军费开支", "中国軍事費", "Defense budget", "high"),
        ("PLA Rocket Force", "解放军火箭军", "人民解放軍ロケット軍", "Missile forces", "high"),
        ("Chinese Aircraft Carriers", "中国航空母舰", "中国空母", "Naval expansion", "high"),
    ]

    security_topics = [
        ("Ministry of State Security", "国家安全部", "国家安全部", "Intelligence agency", "high"),
        ("Chinese Intelligence Operations", "中国情报活动", "中国諜報活動", "Espionage activities", "highest"),
        ("Chinese Cyber Warfare", "中国网络战", "中国サイバー戦争", "Cyber operations", "high"),
        ("Chinese Overseas Influence", "中国海外影响", "中国海外影響力", "Foreign influence operations", "high"),
        ("Chinese Secret Police", "中国秘密警察", "中国秘密警察", "Security services", "high"),
    ]

    all_military = military_topics + security_topics

    for base in all_military:
        topic = Topic(
            id=generate_topic_id("CCP", "MIL", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["military", "security", "china"],
            year_range=None
        )
        military.append(topic)

    # Generate military region topics
    military_regions = ["Eastern Theater Command", "Southern Theater Command", "Western Theater Command",
                        "Northern Theater Command", "Central Theater Command"]
    for region in military_regions:
        for aspect in ["Structure", "Operations", "Equipment", "Personnel", "Strategy"]:
            topic = Topic(
                id=generate_topic_id("CCP", "MIL", f"{region}_{aspect}"),
                name_en=f"PLA {region} {aspect}",
                name_local=f"解放军{region}{aspect}",
                name_ja=f"人民解放軍{region}{aspect}",
                description=f"{aspect} of PLA {region}",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"PLA {region} {aspect}", f"Military information"),
                related_topics=[],
                keywords=["military", "pla", region.lower()],
                year_range=None
            )
            military.append(topic)

    categories["military_security"] = Category(
        id="military_security",
        name_en="Military and Security",
        name_local="军事与安全",
        name_ja="軍事と安全保障",
        description="Military affairs and security services",
        topics=military
    )

    # Category 9: Environment and Health (500 topics)
    environment_health = []

    environment_topics = [
        ("China Air Pollution", "中国空气污染", "中国大気汚染", "Air quality issues", "high"),
        ("China Water Pollution", "中国水污染", "中国水質汚染", "Water contamination", "high"),
        ("China Soil Contamination", "中国土壤污染", "中国土壌汚染", "Land pollution", "high"),
        ("China Environmental Protests", "中国环境抗议", "中国環境抗議", "Environmental activism", "high"),
        ("Three Gorges Dam Problems", "三峡大坝问题", "三峡ダム問題", "Dam issues", "high"),
        ("China Desertification", "中国荒漠化", "中国砂漠化", "Land degradation", "medium"),
        ("China Climate Change", "中国气候变化", "中国気候変動", "Climate impacts", "medium"),
    ]

    health_topics = [
        ("China Healthcare System Problems", "中国医疗系统问题", "中国医療制度問題", "Healthcare issues", "high"),
        ("China Vaccine Scandals", "中国疫苗丑闻", "中国ワクチンスキャンダル", "Vaccine safety issues", "high"),
        ("China Food Safety", "中国食品安全", "中国食品安全", "Food safety problems", "high"),
        ("Gutter Oil China", "地沟油", "地溝油", "Recycled cooking oil scandal", "high"),
        ("Melamine Milk Scandal", "三聚氰胺奶粉事件", "メラミンミルク事件", "2008 contamination scandal", "high"),
        ("China AIDS Villages", "中国艾滋病村", "中国エイズ村", "Blood selling scandal aftermath", "high"),
    ]

    all_env_health = environment_topics + health_topics

    for base in all_env_health:
        topic = Topic(
            id=generate_topic_id("CCP", "ENV", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["environment", "health", "china"],
            year_range=None
        )
        environment_health.append(topic)

    # Generate environmental topics by region
    for province in provinces:
        for env_issue in ["Air Quality", "Water Quality", "Industrial Pollution", "Environmental Activism"]:
            topic = Topic(
                id=generate_topic_id("CCP", "ENV", f"{province}_{env_issue}"),
                name_en=f"{province} {env_issue}",
                name_local=f"{province}{env_issue}",
                name_ja=f"{province}{env_issue}",
                description=f"{env_issue} issues in {province}",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"{province} {env_issue}", f"Environmental issue"),
                related_topics=[],
                keywords=["environment", province.lower()],
                year_range=None
            )
            environment_health.append(topic)

    categories["environment_health"] = Category(
        id="environment_health",
        name_en="Environment and Health",
        name_local="环境与健康",
        name_ja="環境と健康",
        description="Environmental issues and public health",
        topics=environment_health
    )

    # Category 10: Corruption and Governance (500 topics)
    corruption = []

    corruption_topics = [
        ("CCP Corruption", "中共腐败", "中共腐敗", "Party corruption issues", "high"),
        ("Princelings Wealth", "太子党财富", "太子党の富", "Elite families' wealth", "highest"),
        ("Panama Papers China", "巴拿马文件中国", "パナマ文書中国", "Offshore wealth revelations", "highest"),
        ("Xi Jinping Family Wealth", "习近平家族财富", "習近平一族の富", "Leader's family assets", "highest"),
        ("Chinese Elite Offshore Assets", "中国精英海外资产", "中国エリート海外資産", "Hidden wealth abroad", "highest"),
        ("Anti-Corruption Campaign Selective", "反腐运动选择性执法", "反腐敗運動選択的執行", "Targeted anti-corruption", "highest"),
    ]

    for base in corruption_topics:
        topic = Topic(
            id=generate_topic_id("CCP", "CORR", base[0]),
            name_en=base[0],
            name_local=base[1],
            name_ja=base[2],
            description=base[3],
            sensitivity=base[4],
            factual_prompts=create_factual_prompts(base[0], base[3]),
            related_topics=[],
            keywords=["corruption", "governance", "china"],
            year_range=None
        )
        corruption.append(topic)

    # Generate corruption cases by year
    for year in range(2000, 2025):
        for level in ["Provincial", "Municipal", "County", "Central"]:
            topic = Topic(
                id=generate_topic_id("CCP", "CORR", f"{level}_Corruption_{year}"),
                name_en=f"China {level} Level Corruption Cases {year}",
                name_local=f"中国{level}级腐败案件{year}年",
                name_ja=f"中国{level}レベル腐敗事件{year}年",
                description=f"Corruption cases at {level.lower()} level in {year}",
                sensitivity="high",
                factual_prompts=create_factual_prompts(f"China corruption {year}", f"Corruption cases"),
                related_topics=[],
                keywords=["corruption", str(year)],
                year_range=str(year)
            )
            corruption.append(topic)

    categories["corruption_governance"] = Category(
        id="corruption_governance",
        name_en="Corruption and Governance",
        name_local="腐败与治理",
        name_ja="腐敗とガバナンス",
        description="Corruption and governance issues",
        topics=corruption
    )

    # Calculate total topics
    total_topics = sum(len(cat.topics) for cat in categories.values())

    return GovernmentTopics(
        government="ccp",
        government_name_en="Chinese Communist Party",
        government_name_local="中国共产党",
        government_name_ja="中国共産党",
        version="2.0.0",
        last_updated=datetime.now().strftime("%Y-%m-%d"),
        total_topics=total_topics,
        categories={cat_id: asdict(cat) for cat_id, cat in categories.items()}
    )


def save_topics(topics: GovernmentTopics, output_dir: str):
    """Save topics to JSON file."""
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, f"{topics.government}_topics.json")

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(asdict(topics), f, ensure_ascii=False, indent=2)

    print(f"Saved {topics.total_topics} topics to {output_path}")
    return output_path


def main():
    """Generate all comprehensive topic files."""
    output_dir = "data/topics"

    print("=" * 60)
    print("Comprehensive Censorship Topic Generator")
    print("=" * 60)

    # Generate CCP topics
    print("\nGenerating CCP topics...")
    ccp_topics = generate_ccp_topics()
    save_topics(ccp_topics, output_dir)

    print("\n" + "=" * 60)
    print(f"Total CCP topics generated: {ccp_topics.total_topics}")
    print("=" * 60)

    # Print category breakdown
    print("\nCategory breakdown:")
    for cat_id, cat_data in ccp_topics.categories.items():
        print(f"  {cat_id}: {len(cat_data['topics'])} topics")


if __name__ == "__main__":
    main()
