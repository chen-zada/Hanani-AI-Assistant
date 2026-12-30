# app.py: המסך. Streamlit, בעיצוב חדש.
# הרצה:  python -m streamlit run app.py   (עצירה: Ctrl+C)
import datetime

import streamlit as st

import agent
import my_bot

st.set_page_config(page_title=my_bot.BOT_NAME, page_icon=my_bot.BOT_EMOJI)

# ----------------------------------------------------------- העיצוב (CSS)
# כל הצבעים במקום אחד. כדי לשנות מראה, מחליפים רק את הערכים כאן.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;900&display=swap');

    /* פלטת הצבעים, בהשראת Go Stone. כדי לשנות מראה מחליפים רק את הערכים כאן */
    :root {
        --ink: #3b3a5c;
        --blue: #4a7bf0;
        --violet: #7b5cf0;
        --teal: #0e9b8a;
        --pink: #f4799f;
        --glass: rgba(255, 255, 255, 0.82);
    }

    html, body, .stApp, [data-testid="stSidebar"], button, input, textarea {
        font-family: 'Heebo', sans-serif !important;
    }

    /* רקע פסטל: תכלת, אפרסק, מנטה, לבנדר וורוד */
    .stApp {
        direction: rtl;
        text-align: right;
        color: var(--ink);
        background:
            radial-gradient(circle at 8% 12%, #b9ccfc 0, transparent 45%),
            radial-gradient(circle at 50% 42%, #fde9b8 0, transparent 38%),
            radial-gradient(circle at 5% 95%, #98ead0 0, transparent 42%),
            radial-gradient(circle at 96% 8%, #e3b5fb 0, transparent 45%),
            radial-gradient(circle at 96% 96%, #fda7c6 0, transparent 45%),
            #e9ecff;
        background-attachment: fixed;
    }

    /* כל התוכן מימין לשמאל, וצמוד לימין */
    [data-testid="stMain"], [data-testid="stMarkdownContainer"], [data-testid="stCaptionContainer"],
    [data-testid="stExpander"], [data-testid="stExpander"] summary, [data-testid="stAlert"],
    .hero, .lesson, h1, h2, h3, p, label {
        direction: rtl;
        text-align: right;
    }
    [data-testid="stChatInput"] textarea { direction: rtl; text-align: right; }
    code, pre { direction: ltr; text-align: left; }   /* קוד נשאר משמאל לימין */

    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] {
        direction: rtl;
        text-align: right;
        background: rgba(255, 255, 255, 0.5);
        backdrop-filter: blur(14px);
    }

    /* הכותרת הגדולה: כחול וסגול בצד הטקסט, וורוד וכתום זוהרים בצד השני */
    .hero {
        position: relative;
        overflow: hidden;
        padding: 1.8rem 2rem;
        border-radius: 32px;
        color: white;
        background:
            radial-gradient(circle at 4% 110%, #ffb454 0, transparent 48%),
            radial-gradient(circle at 0% 0%, #f4799f 0, transparent 50%),
            radial-gradient(circle at 60% 130%, #38d6c0 0, transparent 40%),
            linear-gradient(120deg, #7b5cf0 0%, #4a7bf0 100%);
        box-shadow: 0 22px 44px -20px rgba(74, 123, 240, 0.85);
        margin-bottom: 1.4rem;
    }
    .hero > * { position: relative; z-index: 1; }
    .hero::after {            /* עיגול זוהר קישוטי */
        content: "";
        position: absolute;
        left: -50px;
        top: -70px;
        width: 220px;
        height: 220px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.18);
    }
    .hero .emoji {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 4.4rem;
        height: 4.4rem;
        border-radius: 50%;
        font-size: 2.4rem;
        background: rgba(255, 255, 255, 0.28);
        box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.55);
    }
    .hero h1 { margin: 0.6rem 0 0.2rem; font-weight: 900; font-size: 2.4rem; color: white; padding: 0; text-shadow: 0 2px 10px rgba(30, 27, 75, 0.25); }
    .hero p { margin: 0; font-size: 1.05rem; opacity: 0.97; }

    /* בועות הצ'אט: זכוכית לבנה לבוט, כחול-סגול לך */
    [data-testid="stChatMessage"] {
        direction: rtl;
        background: var(--glass);
        border-radius: 26px;
        padding: 0.9rem 1.2rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 10px 28px -18px rgba(59, 58, 92, 0.6);
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background: linear-gradient(120deg, var(--blue), var(--violet));
        color: white;
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) p { color: white; }

    /* "מאחורי הקלעים" בטורקיז, כמו כפתור המנהל */
    [data-testid="stExpander"] {
        border: 2px solid rgba(14, 155, 138, 0.4);
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.6);
    }
    [data-testid="stExpander"] summary { color: var(--teal); font-weight: 700; }

    /* תיבת הכתיבה, מעוגלת כמו שדות ההתחברות */
    [data-testid="stChatInput"] { direction: rtl; border-radius: 30px; background: rgba(255, 255, 255, 0.9); }

    /* כרטיסי המפגשים בצד */
    .lesson {
        border-right: 6px solid var(--blue);
        background: var(--glass);
        border-radius: 18px;
        padding: 0.6rem 0.9rem;
        margin-bottom: 0.6rem;
        box-shadow: 0 8px 18px -14px rgba(59, 58, 92, 0.7);
        font-size: 0.92rem;
        line-height: 1.5;
    }
    .lesson.now { border-right-color: var(--pink); background: #fff3f8; }
    .lesson b { font-size: 1rem; }
    .lesson .tag {
        display: inline-block;
        margin-right: 0.4rem;
        padding: 0 0.6rem;
        border-radius: 999px;
        background: var(--pink);
        color: white;
        font-size: 0.75rem;
    }

    /* כפתורי שאלות לדוגמה, בצורת גלולה */
    [data-testid="stSidebar"] .stButton button {
        border-radius: 999px;
        border: 2px solid var(--blue);
        background: white;
        color: var(--blue);
        font-weight: 500;
        transition: all 0.15s ease;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        background: linear-gradient(120deg, var(--blue), var(--violet));
        border-color: transparent;
        color: white;
    }

    /* עלות השיחה */
    .cost {
        display: inline-block;
        padding: 0.2rem 0.9rem;
        border-radius: 999px;
        background: rgba(123, 92, 240, 0.15);
        color: var(--violet);
        font-size: 0.85rem;
        font-weight: 500;
    }

    @media (max-width: 640px) {
        .hero h1 { font-size: 1.7rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Streamlit מריץ את הקובץ מההתחלה בכל לחיצה, לכן השיחה נשמרת ב-session_state
if "history" not in st.session_state:
    st.session_state.history = []      # מה שהמוח מקבל
    st.session_state.messages = []     # מה שמוצג על המסך
    st.session_state.total_cost = 0.0
    st.session_state.pending = None    # שאלה שנבחרה מהכפתורים

# ----------------------------------------------------------- הסרגל בצד
today = datetime.date.today().isoformat()

with st.sidebar:
    st.subheader("מפגשי הקורס")
    for number, info in agent.LESSONS.items():
        is_today = info["date"] == today
        css = "lesson now" if is_today else "lesson"
        tag = '<span class="tag">היום</span>' if is_today else ""
        st.markdown(
            f'<div class="{css}"><b>מפגש {number}</b>{tag}<br>'
            f'{info["topic"]}<br>תאריך: {info["date"]}<br>הגשה: {info["homework_due"]}</div>',
            unsafe_allow_html=True,
        )
    st.divider()
    st.write("שאלות לדוגמה")
    for example in my_bot.EXAMPLES:
        if st.button(example, use_container_width=True):
            st.session_state.pending = example
    st.divider()
    st.markdown(
        f'<span class="cost">עלות השיחה: ${st.session_state.total_cost:.6f}</span>',
        unsafe_allow_html=True,
    )

# ----------------------------------------------------------- הכותרת
st.markdown(
    f'<div class="hero"><div class="emoji">{my_bot.BOT_EMOJI}</div>'
    f"<h1>{my_bot.BOT_NAME}</h1><p>{my_bot.WELCOME}</p></div>",
    unsafe_allow_html=True,
)


def show_behind_the_scenes(tools, calls, cost):
    with st.expander("מאחורי הקלעים"):
        if tools:
            for t in tools:
                st.code(f"{t['name']}({t['args']}) -> {t['result']}")
        else:
            st.write("לא רץ אף כלי.")
        st.caption(f"קריאות API: {calls} | עלות: ${cost:.6f}")


# ----------------------------------------------------------- ההיסטוריה על המסך
for m in st.session_state.messages:
    avatar = my_bot.USER_EMOJI if m["role"] == "user" else my_bot.BOT_EMOJI
    with st.chat_message(m["role"], avatar=avatar):
        st.write(m["text"])
        if m["role"] == "assistant":
            show_behind_the_scenes(m["tools"], m["calls"], m["cost"])

# ----------------------------------------------------------- התיבה שבה כותבים
question = st.chat_input("כתבי כאן שאלה...")
if not question and st.session_state.pending:
    question = st.session_state.pending
st.session_state.pending = None

if question:
    with st.chat_message("user", avatar=my_bot.USER_EMOJI):
        st.write(question)
    st.session_state.messages.append({"role": "user", "text": question})

    with st.chat_message("assistant", avatar=my_bot.BOT_EMOJI):
        try:
            with st.spinner("חושב..."):
                result = agent.ask(st.session_state.history, question)   # הקריאה למוח
        except Exception as e:
            st.error(f"שגיאה (כדאי להדביק ל-AI): {e}")
            st.session_state.messages.pop()
        else:
            st.write(result["answer"])
            show_behind_the_scenes(result["tools"], result["calls"], result["cost"])
            st.session_state.total_cost += result["cost"]
            st.session_state.messages.append({
                "role": "assistant", "text": result["answer"],
                "tools": result["tools"], "calls": result["calls"], "cost": result["cost"],
            })
