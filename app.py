import streamlit as st
import random
import pandas as pd

# Set page config
st.set_page_config(page_title="Korean Mastery Hub", page_icon="🇰🇷", layout="wide")

# Initialize Session States for Gamification and Progress Tracking
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "mastered_vocab" not in st.session_state:
    st.session_state.mastered_vocab = []
if "mastered_grammar" not in st.session_state:
    st.session_state.mastered_grammar = []
if "current_question" not in st.session_state:
    st.session_state.current_question = None
if "feedback" not in st.session_state:
    st.session_state.feedback = None

# --- MOCK DATA EXTRACTION (Sourced from your curriculum files) ---
# Hardcoded to ensure zero-configuration deployment on free hosting tiers
VOCAB_DATA = {
    "1과 명소": [
        {"kr": "정자", "en": "summerhouse / resting place"},
        {"kr": "지명", "en": "nomination"},
        {"kr": "명소", "en": "sights / attraction"},
        {"kr": "먹자골목", "en": "food alley"},
        {"kr": "탐방로", "en": "hiking trail"},
        {"kr": "삼림욕", "en": "forest bathing"},
        {"kr": "석양", "en": "sunset"},
        {"kr": "고운 백사", "en": "Fine white sand"}
    ],
    "2과 의생활": [
        {"kr": "당 떨어지다", "en": "low blood sugar"},
        {"kr": "체지방", "en": "body fat"},
        {"kr": "흡수", "en": "absorption"},
        {"kr": "소화 불량", "en": "indigestion"},
        {"kr": "고혈압", "en": "high blood pressure"},
        {"kr": "만성 질환", "en": "chronic diseases"}
    ]
}

GRAMMAR_DATA = [
    {"chapter": "1과 명소", "grammar": "N만 해도", "meaning": "Even just N", "pattern": "{noun}만 해도"},
    {"chapter": "1과 명소", "grammar": "N은/는 N대로", "meaning": "Each in its own way", "pattern": "{noun}은 {noun}대로"},
    {"chapter": "1과 명소", "grammar": "V/A/N 탓에", "meaning": "Because of (negative result)", "pattern": "{noun} 탓에"},
    {"chapter": "2과 의생활", "grammar": "V-기 십상이다", "meaning": "Likely to / Easy to fall into a negative state", "pattern": "{verb}기 십상이다"},
    {"chapter": "2과 의생활", "grammar": "V/A-(으)므로", "meaning": "Because / Since", "pattern": "{verb}므로"}
]

# Simple structural templates for procedural large-scale dynamic challenge generation
SENTENCE_TEMPLATES = [
    "요즘 {vocab} 때문에 힘들어요. 그래서 이 {grammar} 패턴을 연습하고 있어요.",
    "한국의 유명한 {vocab}(을)를 보면, 이 {grammar} 표현이 바로 생각납니다.",
    "친구가 {vocab}에 대해 말할 때, {grammar}(을)를 사용해서 대답했습니다.",
    "주말에 {vocab} 관련 책을 읽었는데, 문법 {grammar} 구조가 자주 나오더라고요."
]

# --- APP LAYOUT ---
st.title("🇰🇷 Gamified Korean Exam Prep Hub")
st.write("An efficient, dynamic playground built directly from your custom grammar and vocabulary matrices.")

# Sidebar: Tracking & Level Stats
st.sidebar.header("🏆 Your Progress Status")
level = (st.session_state.xp // 100) + 1
st.sidebar.metric(label="Current Level", value=f"Lv. {level}")
st.sidebar.progress(min((st.session_state.xp % 100) / 100, 1.0))
st.sidebar.subheader(f"✨ Total XP: {st.session_state.xp}")
st.sidebar.caption("🔥 Current Daily Streak: " + str(st.session_state.streak) + " days")

# Tabs for Different Core Study Activities
tab1, tab2, tab3 = st.tabs(["🎯 Dynamic Practice Arena", "🃏 Core Vocabulary Deck", "📊 Growth Analytics"])

# --- TAB 1: DYNAMIC PRACTICE ARENA ---
with tab1:
    st.header("Algorithmic Sentence Challenge")
    st.write("Sentences are constructed programmatically using matching chapter elements.")
    
    # Core logic to generate a fresh dynamic puzzle
    if st.session_state.current_question is None:
        g_item = random.choice(GRAMMAR_DATA)
        v_list = VOCAB_DATA.get(g_item["chapter"], VOCAB_DATA["1과 명소"])
        v_item = random.choice(v_list)
        template = random.choice(SENTENCE_TEMPLATES)
        
        # Assemble structural prompts dynamically
        full_sentence = template.format(vocab=v_item["kr"], grammar=f"___({g_item['grammar']})___")
        solution = g_item["grammar"]
        
        st.session_state.current_question = {
            "sentence": full_sentence,
            "solution": solution,
            "vocab_hint": f"{v_item['kr']} ({v_item['en']})",
            "grammar_hint": f"{g_item['grammar']}: {g_item['meaning']}",
            "raw_grammar": g_item["grammar"]
        }

    q = st.session_state.current_question
    
    # Display the dynamic challenge card
    st.info(f"**Fill in the Blank Hint:** Look closely at the targeted grammar syntax requested.")
    st.subheader(f"📝 {q['sentence']}")
    
    with st.expander("💡 Reveal Hint Box"):
        st.write(f"**Vocab Used:** {q['vocab_hint']}")
        st.write(f"**Grammar Matrix:** {q['grammar_hint']}")
        
    # User Input Field
    user_ans = st.text_input("Type the target grammar rule precisely as shown inside the parentheses:", key="user_answer_input")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Submit Assessment", type="primary"):
            if user_ans.strip() == q["solution"]:
                st.session_state.feedback = "✅ Perfect! +25 XP awarded."
                st.session_state.xp += 25
                st.session_state.streak += 1
                if q["raw_grammar"] not in st.session_state.mastered_grammar:
                    st.session_state.mastered_grammar.append(q["raw_grammar"])
            else:
                st.session_state.feedback = f"❌ Not quite! Correct form target: {q['solution']}"
                st.session_state.streak = 0
    with col2:
        if st.button("Generate Next Dynamic Puzzle"):
            st.session_state.current_question = None
            st.session_state.feedback = None
            st.rerun()

    if st.session_state.feedback:
        st.write(st.session_state.feedback)

# --- TAB 2: CORE VOCABULARY DECK ---
with tab2:
    st.header("Linguistic Flashcard Sandbox")
    selected_ch = st.selectbox("Select Target Unit:", list(VOCAB_DATA.keys()))
    
    vocab_pool = VOCAB_DATA[selected_ch]
    
    cols = st.columns(3)
    for idx, item in enumerate(vocab_pool):
        with cols[idx % 3]:
            with st.container(border=True):
                st.markdown(f"### 🇰🇷 **{item['kr']}**")
                if st.button("Reveal English Definition", key=f"btn_{selected_ch}_{idx}"):
                    st.success(f"🇬🇧 {item['en']}")
                if st.button("Mark Cleanly Mastered (+10 XP)", key=f"master_{selected_ch}_{idx}"):
                    if item['kr'] not in st.session_state.mastered_vocab:
                        st.session_state.mastered_vocab.append(item['kr'])
                        st.session_state.xp += 10
                        st.rerun()

# --- TAB 3: GROWTH ANALYTICS ---
with tab3:
    st.header("Data Metric Tracker")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Total Unique Vocab Mastered", len(st.session_state.mastered_vocab))
        if st.session_state.mastered_vocab:
            st.json(st.session_state.mastered_vocab)
        else:
            st.caption("No vocabulary words checked off yet.")
            
    with col2:
        st.metric("Total Grammar Paradigms Mastered", len(st.session_state.mastered_grammar))
        if st.session_state.mastered_grammar:
            st.json(st.session_state.mastered_grammar)
        else:
            st.caption("No grammar structures solved successfully yet.")

