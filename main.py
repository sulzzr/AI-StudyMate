
import streamlit as st

# إعدادات الصفحة
st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# =====================================
# AI StudyMate - Modern UI Design
# =====================================


# =====================================
# AI StudyMate - Clear UI Colors
# =====================================
st.markdown("""
<style>

/* الخلفية العامة */
.stApp {
    background-color: #F7F8FA;
    color: #344054;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* العناوين */
h1, h2, h3, h4 {
    color: #344054 !important;
    font-weight: 700 !important;
}

/* النصوص */
p, label, li {
    color: #475467;
}

/* القائمة الجانبية */
/* القائمة الجانبية الاحترافية */
[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
    border-right: 1px solid #EAECF0 !important;
}

/* المسافة الداخلية */
[data-testid="stSidebar"] > div:first-child {
    padding: 25px 18px !important;
}

/* عنوان التطبيق */
[data-testid="stSidebar"] h1 {
    color: #344054 !important;
    font-size: 24px !important;
    font-weight: 700 !important;
}

/* عنوان القائمة */
[data-testid="stSidebar"] h2 {
    color: #344054 !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

/* خيارات التنقل */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 10px 12px !important;
    transition: all 0.2s ease !important;
}

/* إخفاء الدوائر */
[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
    display: none !important;
}

/* نصوص القائمة */
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #667085 !important;
    font-size: 15px !important;
    font-weight: 500 !important;
}

/* العنصر المحدد */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: #EDF1F5 !important;
    border: 1px solid #E1E7EF !important;
}

/* نص العنصر المحدد */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
    color: #435675 !important;
    font-weight: 700 !important;
}

/* تأثير المرور */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #F5F6F8 !important;
}

/* حقول الكتابة */
.stTextInput input,
.stTextArea textarea,
.stChatInput textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background-color: #FFFFFF !important;
    color: #344054 !important;
    -webkit-text-fill-color: #344054 !important;
    border: 1px solid #D0D5DD !important;
    border-radius: 10px !important;
    caret-color: #526681 !important;
}

/* النص التوضيحي */
input::placeholder,
textarea::placeholder {
    color: #667085 !important;
    -webkit-text-fill-color: #667085 !important;
    opacity: 1 !important;
}

/* القوائم المنسدلة */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #344054 !important;
    border-color: #D0D5DD !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

[data-baseweb="menu"] * {
    color: #344054 !important;
}

/* الأزرار بلون هادئ */
.stButton button,
.stButton button p,
.stButton button div,
.stButton button span {
    background-color: #526681 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

.stButton button {
    border: 1px solid #526681 !important;
    border-radius: 10px !important;
    min-height: 45px !important;
}

/* عند مرور الماوس */
.stButton button:hover,
.stButton button:hover p,
.stButton button:hover div,
.stButton button:hover span {
    background-color: #435675 !important;
}

/* بطاقات المحتوى */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border: 1px solid #EAECF0 !important;
    border-radius: 14px !important;
}

[data-testid="stVerticalBlockBorderWrapper"] h1,
[data-testid="stVerticalBlockBorderWrapper"] h2,
[data-testid="stVerticalBlockBorderWrapper"] h3,
[data-testid="stVerticalBlockBorderWrapper"] p,
[data-testid="stVerticalBlockBorderWrapper"] span {
    color: #344054 !important;
}

/* رسائل المحادثة */
[data-testid="stChatMessage"] {
    background-color: #FFFFFF;
    border: 1px solid #EAECF0;
    border-radius: 14px;
}

/* مربع كتابة المحادثة */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D0D5DD !important;
    border-radius: 12px !important;
}

/* رسائل التنبيه */
[data-testid="stAlert"] {
    background-color: #EDF2F7 !important;
    border: 1px solid #D9E2EC !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p {
    color: #435675 !important;
    font-size: 16px !important;
    line-height: 1.8 !important;
}

/* شريط التقدم */
.stProgress > div > div > div {
    background-color: #7186A3;
}

/* الفواصل */
hr {
    border-color: #EAECF0;
}

/* إخفاء عناصر Streamlit الافتراضية */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
/* =================================
   Professional Sidebar Design
================================= */

/* خلفية القائمة */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #EAECF0 !important;
}

/* المساحة الداخلية */
[data-testid="stSidebar"] > div:first-child {
    padding: 25px 18px !important;
}

/* اسم التطبيق */
[data-testid="stSidebar"] h1 {
    color: #344054 !important;
    font-size: 25px !important;
    font-weight: 750 !important;
    letter-spacing: -0.5px;
}

/* الوصف */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #98A2B3 !important;
    font-size: 13px !important;
}

/* عناوين القائمة */
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #344054 !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    margin-top: 18px !important;
}

/* المسافة بين عناصر التنقل */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 9px !important;
}

/* عناصر القائمة */
[data-testid="stSidebar"] [role="radio"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 10px 12px !important;
    min-height: 42px !important;
    transition: background 0.2s ease !important;
}

/* النص داخل القائمة */
[data-testid="stSidebar"] [role="radio"] p {
    color: #667085 !important;
    font-size: 14px !important;
    font-weight: 500 !important;
}

/* عند المرور على العنصر */
[data-testid="stSidebar"] [role="radio"]:hover {
    background: #F4F6F8 !important;
}

/* الصفحة المحددة */
[data-testid="stSidebar"] [role="radio"][aria-checked="true"] {
    background: #EDF1F5 !important;
    border: 1px solid #E3E8EF !important;
}

/* نص الصفحة المحددة */
[data-testid="stSidebar"] [role="radio"][aria-checked="true"] p {
    color: #435675 !important;
    font-weight: 700 !important;
}

/* لون مؤشر الاختيار */
[data-testid="stSidebar"] [role="radio"] > div:first-child {
    border-color: #8798AE !important;
}

/* القائمة المنسدلة للغة */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #F7F8FA !important;
    border-radius: 10px !important;
}
/* إزالة دوائر الاختيار الافتراضية */
[data-testid="stSidebar"] [data-testid="stRadio"] [data-baseweb="radio"] > div:first-child {
    display: none !important;
}

/* تحويل خيارات القائمة إلى عناصر أنيقة */
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 10px 14px !important;
    margin-bottom: 6px !important;
}

/* العنصر المحدد */
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"][aria-checked="true"] {
    background: #EDF1F5 !important;
    border: 1px solid #E1E7EF !important;
}

/* ألوان النصوص */
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"] p {
    color: #667085 !important;
    font-size: 15px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"][aria-checked="true"] p {
    color: #435675 !important;
    font-weight: 700 !important;
}
/* =================================
   Automatic Dark Mode
   ================================= */

@media (prefers-color-scheme: dark) {

    /* الخلفية والنصوص */
    .stApp {
        background-color: #151922 !important;
        color: #E4E7EC !important;
    }

    h1, h2, h3, h4 {
        color: #F2F4F7 !important;
    }

    p, label, li {
        color: #D0D5DD;
    }

    /* القائمة الجانبية */
    [data-testid="stSidebar"] {
        background-color: #1D2430 !important;
        border-right: 1px solid #344054 !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #F2F4F7 !important;
    }

    /* حقول الكتابة */
    .stTextInput input,
    .stTextArea textarea,
    .stChatInput textarea,
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        background-color: #252D3A !important;
        color: #F2F4F7 !important;
        -webkit-text-fill-color: #F2F4F7 !important;
        border-color: #475467 !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: #98A2B3 !important;
        -webkit-text-fill-color: #98A2B3 !important;
    }

    /* القوائم المنسدلة */
    [data-baseweb="select"] > div,
    [data-baseweb="popover"],
    [data-baseweb="menu"] {
        background-color: #252D3A !important;
        color: #F2F4F7 !important;
    }

    [data-baseweb="menu"] * {
        color: #F2F4F7 !important;
    }

    /* البطاقات */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #1D2430 !important;
        border-color: #344054 !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] * {
        color: #E4E7EC;
    }

    /* المحادثة */
    [data-testid="stChatMessage"] {
        background-color: #1D2430 !important;
        border-color: #344054 !important;
    }

    [data-testid="stChatInput"] {
        background-color: #252D3A !important;
        border-color: #475467 !important;
    }

    /* القائمة الجانبية - العنصر المحدد */
    [data-testid="stSidebar"] [role="radio"][aria-checked="true"] {
        background-color: #344054 !important;
        border-color: #526681 !important;
    }

    [data-testid="stSidebar"] [role="radio"][aria-checked="true"] p {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [role="radio"] p {
        color: #D0D5DD !important;
    }

    /* التنبيهات */
    [data-testid="stAlert"] {
        background-color: #252D3A !important;
        border-color: #475467 !important;
    }

    [data-testid="stAlert"] p {
        color: #D0D5DD !important;
    }

    /* الفواصل */
    hr {
        border-color: #344054 !important;
    }
}

</style>
""", unsafe_allow_html=True)

# تهيئة بيانات التطبيق قبل عرض أي صفحة
if "study_documents" not in st.session_state:
    st.session_state.study_documents = {}

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = []

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
# اختيار اللغة


# القائمة الجانبية الجديدة
with st.sidebar:

    st.title("📚 AI StudyMate")
    st.caption("Your Intelligent Study Assistant")

    st.divider()

    language = st.selectbox(
        "Language / اللغة",
        ["العربية", "English"]
    )

    st.divider()

    if language == "العربية":
        st.subheader("القائمة الرئيسية")

        nav_items = [
            ("home", "🏠  الرئيسية"),
            ("upload", "📄  رفع ملفات PDF"),
            ("assistant", "🤖  المساعد الذكي"),
            ("summary", "📝  التلخيص"),
            ("quiz", "🎯  الاختبارات")
        ]

    else:
        st.subheader("Main Menu")

        nav_items = [
            ("home", "🏠  Home"),
            ("upload", "📄  Upload PDF"),
            ("assistant", "🤖  AI Assistant"),
            ("summary", "📝  Summarization"),
            ("quiz", "🎯  Quizzes")
        ]

    if "current_page" not in st.session_state:
        st.session_state.current_page = "home"

    st.write("")

    for page_id, page_label in nav_items:
        if st.button(
            page_label,
            key=f"nav_{page_id}",
            use_container_width=True
        ):
            st.session_state.current_page = page_id
            st.rerun()

    # استقبال التنقل من أزرار الصفحة الرئيسية
    if "home_navigation" in st.session_state:

        home_target = st.session_state.pop("home_navigation")

        navigation_map = {
            "الرئيسية": "home",
            "رفع ملفات PDF": "upload",
            "المساعد الذكي": "assistant",
            "التلخيص": "summary",
            "الاختبارات": "quiz",
            "Home": "home",
            "Upload PDF": "upload",
            "AI Assistant": "assistant",
            "Summarization": "summary",
            "Quizzes": "quiz"
        }

        st.session_state.current_page = navigation_map.get(
            home_target,
            "home"
        )

# تحويل اسم الصفحة حسب اللغة
page_names = {
    "home": ("الرئيسية", "Home"),
    "upload": ("رفع ملفات PDF", "Upload PDF"),
    "assistant": ("المساعد الذكي", "AI Assistant"),
    "summary": ("التلخيص", "Summarization"),
    "quiz": ("الاختبارات", "Quizzes")
}

page = page_names[st.session_state.current_page][
    0 if language == "العربية" else 1
]

# الصفحة الرئيسية
if page == "الرئيسية" or page == "Home":

    if language == "العربية":

        st.title("مرحبًا بك في AI StudyMate 👋")
        st.markdown(
            "### رحلتك الدراسية أصبحت أكثر ذكاءً"
        )
        st.write(
            "منصة تعليمية تساعدك على فهم ملفاتك الدراسية، "
            "تلخيصها، واختبار معلوماتك باستخدام الذكاء الاصطناعي."
        )

        st.divider()

        # الإحصائيات
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "📚 الملفات الدراسية",
                len(st.session_state.study_documents)
            )

        with col2:
            st.metric(
                "📝 الأسئلة في آخر اختبار",
                len(st.session_state.quiz_data)
            )

        st.divider()

        st.subheader("ماذا تريد أن تفعل اليوم؟")

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.markdown("## 📄")
                st.markdown("### رفع ملفات PDF")
                st.write(
                    "ارفع ملفاتك الدراسية واستخرج محتواها."
                )

                if st.button(
                    "رفع الملفات ←",
                    key="home_upload",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "رفع ملفات PDF"
                    st.rerun()

            with st.container(border=True):
                st.markdown("## 📝")
                st.markdown("### التلخيص الذكي")
                st.write(
                    "حوّل ملفاتك الطويلة إلى ملخصات منظمة."
                )

                if st.button(
                    "إنشاء ملخص ←",
                    key="home_summary",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "التلخيص"
                    st.rerun()

        with col2:
            with st.container(border=True):
                st.markdown("## 🤖")
                st.markdown("### المساعد الذكي")
                st.write(
                    "اسأل عن دروسك واحصل على إجابات من ملفاتك."
                )

                if st.button(
                    "ابدأ المحادثة ←",
                    key="home_assistant",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "المساعد الذكي"
                    st.rerun()

            with st.container(border=True):
                st.markdown("## 🎯")
                st.markdown("### الاختبارات الذكية")
                st.write(
                    "أنشئ اختبارات تفاعلية واكتشف مستوى فهمك."
                )

                if st.button(
                    "ابدأ الاختبار ←",
                    key="home_quiz",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "الاختبارات"
                    st.rerun()

        st.divider()
        st.caption("AI StudyMate | مساعدك الدراسي الذكي")

    else:

        st.title("Welcome to AI StudyMate 👋")
        st.markdown("### Make your learning smarter")
        st.write(
            "An intelligent study platform to understand, "
            "summarize, and test your study materials."
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "📚 Study Documents",
                len(st.session_state.study_documents)
            )

        with col2:
            st.metric(
                "📝 Questions in Last Quiz",
                len(st.session_state.quiz_data)
            )

        st.divider()

        st.subheader("What would you like to do today?")

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.markdown("## 📄")
                st.markdown("### Upload PDF")
                st.write("Upload your study materials.")

                if st.button(
                    "Upload Files →",
                    key="home_upload_en",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "Upload PDF"
                    st.rerun()

            with st.container(border=True):
                st.markdown("## 📝")
                st.markdown("### Smart Summarization")
                st.write("Turn long documents into organized summaries.")

                if st.button(
                    "Create Summary →",
                    key="home_summary_en",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "Summarization"
                    st.rerun()

        with col2:
            with st.container(border=True):
                st.markdown("## 🤖")
                st.markdown("### AI Assistant")
                st.write("Ask questions about your study materials.")

                if st.button(
                    "Start Chat →",
                    key="home_assistant_en",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "AI Assistant"
                    st.rerun()

            with st.container(border=True):
                st.markdown("## 🎯")
                st.markdown("### Smart Quizzes")
                st.write("Test your knowledge with interactive quizzes.")

                if st.button(
                    "Start Quiz →",
                    key="home_quiz_en",
                    use_container_width=True
                ):
                    st.session_state.home_navigation = "Quizzes"
                    st.rerun()

        st.divider()
        st.caption("AI StudyMate | Your Intelligent Study Assistant")

# صفحة رفع ملفات PDF
if page == "رفع ملفات PDF" or page == "Upload PDF":

    import fitz

    if language == "العربية":
        st.title("📄 ملفاتك الدراسية")
        st.write("ارفع ملفات PDF لقراءتها واستخدامها مع المساعد الذكي.")
        uploaded_files = st.file_uploader(
            "اختر ملفات PDF",
            type=["pdf"],
            accept_multiple_files=True
        )
    else:
        st.title("📄 Your Study Materials")
        st.write("Upload PDF files to use them with your AI assistant.")
        uploaded_files = st.file_uploader(
            "Choose PDF files",
            type=["pdf"],
            accept_multiple_files=True
        )

    if uploaded_files:
        for uploaded_file in uploaded_files:
            try:
                pdf = fitz.open(
                    stream=uploaded_file.getvalue(),
                    filetype="pdf"
                )

                full_text = "\n".join(
                    p.get_text() for p in pdf
                )

                st.session_state.study_documents[uploaded_file.name] = full_text

                st.success(f"تم تحميل: {uploaded_file.name}")
                st.write(f"عدد الصفحات: {len(pdf)}")

                pdf.close()

            except Exception as error:
                st.error(f"حدث خطأ: {error}")

    if st.session_state.study_documents:
        st.divider()
        st.subheader("الملفات المحفوظة")

        for name, content in st.session_state.study_documents.items():
            st.write(f"📘 {name} — {len(content)} حرف")


# صفحة المساعد الذكي
if page == "المساعد الذكي" or page == "AI Assistant":

    st.title("🤖 المساعد الدراسي الذكي")

    if not st.session_state.study_documents:
        st.warning("ارفع ملف PDF أولاً من صفحة رفع الملفات.")
    else:
        if language == "العربية":
            st.write("اسألني عن محتوى ملفاتك الدراسية.")
        else:
            st.write("Ask me anything about your study materials.")

        # جمع محتوى الملفات
        context = "\n\n".join(
            f"Document: {name}\n{content}"
            for name, content in st.session_state.study_documents.items()
        )

        # عرض المحادثة السابقة
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # إدخال السؤال
        placeholder = (
            "اكتب سؤالك عن الملف هنا..."
            if language == "العربية"
            else "Ask a question about your documents..."
        )

        if prompt := st.chat_input(placeholder):

            st.session_state.chat_history.append({
                "role": "user",
                "content": prompt
            })

            with st.chat_message("user"):
                st.markdown(prompt)

            system_prompt = f"""
You are AI StudyMate, an intelligent study assistant.
Answer the student's questions using the provided documents.
If the answer is not found in the documents, say so clearly.
Answer in Arabic if the student uses Arabic, and English if they use English.
Explain concepts clearly and help the student learn.

DOCUMENT CONTENT:
{context[:18000]}
"""

            with st.chat_message("assistant"):
                with st.spinner("جاري التفكير..." if language == "العربية" else "Thinking..."):
                    try:
                        import ollama

                        response = ollama.chat(
                            model="qwen3.5:4b",
                            messages=[
                                {"role": "system", "content": system_prompt},
                                *st.session_state.chat_history
                            ]
                        )

                        answer = response["message"]["content"]
                        st.markdown(answer)

                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": answer
                        })

                    except Exception as error:
                        st.error(f"حدث خطأ أثناء الاتصال بالنموذج: {error}")

        if st.button("مسح المحادثة" if language == "العربية" else "Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()


# Smart Summarization Feature
if page == "التلخيص" or page == "Summarization":

    st.title("📝 التلخيص الذكي" if language == "العربية" else "📝 Smart Summarization")

    if not st.session_state.study_documents:
        st.warning(
            "ارفع ملف PDF أولاً."
            if language == "العربية"
            else "Please upload a PDF first."
        )

    else:
        document_names = list(st.session_state.study_documents.keys())

        selected_document = st.selectbox(
            "اختر الملف" if language == "العربية" else "Select document",
            document_names
        )

        summary_type = st.radio(
            "نوع الملخص" if language == "العربية" else "Summary type",
            ["مختصر", "تفصيلي"] if language == "العربية"
            else ["Short", "Detailed"],
            horizontal=True
        )

        summary_language = st.selectbox(
            "لغة الملخص" if language == "العربية" else "Summary language",
            ["العربية", "English"]
        )

        if st.button(
            "إنشاء الملخص ✨" if language == "العربية"
            else "Generate Summary ✨",
            type="primary"
        ):

            document_text = st.session_state.study_documents[selected_document]

            if summary_language == "العربية":
                output_language = "Arabic"
            else:
                output_language = "English"

            if summary_type in ["مختصر", "Short"]:
                detail_instruction = (
                    "Create a concise summary using the most important points."
                )
            else:
                detail_instruction = (
                    "Create a detailed summary with headings, explanations, "
                    "important concepts, and examples when available."
                )

            prompt = f"""
You are an expert academic study assistant.

Summarize the following study document.
{detail_instruction}

Write the summary in {output_language}.
Use clear headings and organized bullet points.
Use only information supported by the document.
Do not invent facts.

DOCUMENT:
{document_text[:18000]}
"""

            with st.spinner(
                "جاري إعداد الملخص..."
                if language == "العربية"
                else "Generating summary..."
            ):
                try:
                    import ollama

                    response = ollama.chat(
                        model="qwen3.5:4b",
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    )

                    summary = response["message"]["content"]

                    st.session_state["latest_summary"] = summary

                    st.success(
                        "تم إنشاء الملخص بنجاح!"
                        if language == "العربية"
                        else "Summary generated successfully!"
                    )

                    st.markdown(summary)

                except Exception as error:
                    st.error(f"Error: {error}")

# Smart Quiz Feature
if page == "الاختبارات" or page == "Quizzes":

    import json
    import re

    st.title("📝 الاختبارات الذكية" if language == "العربية" else "📝 Smart Quizzes")

    if not st.session_state.study_documents:
        st.warning(
            "ارفع ملف PDF أولاً."
            if language == "العربية"
            else "Please upload a PDF first."
        )

    else:
        document_names = list(st.session_state.study_documents.keys())

        selected_document = st.selectbox(
            "اختر الملف الدراسي" if language == "العربية" else "Select study document",
            document_names
        )

        number_of_questions = st.selectbox(
            "عدد الأسئلة" if language == "العربية" else "Number of questions",
            [5, 10, 15]
        )

        if st.button(
            "إنشاء الاختبار ✨" if language == "العربية" else "Generate Quiz ✨",
            type="primary"
        ):

            document_text = st.session_state.study_documents[selected_document]

            quiz_prompt = f"""
You are an expert educational quiz generator.

Create exactly {number_of_questions} multiple-choice questions
based ONLY on the study document below.

Return ONLY valid JSON. Do not use Markdown or code fences.

Use this exact structure:
{{
  "questions": [
    {{
      "question": "Question text",
      "options": [
        "Option A",
        "Option B",
        "Option C",
        "Option D"
      ],
      "answer": 0,
      "explanation": "Explanation based on the document"
    }}
  ]
}}

Rules:
- Every question must have exactly four options.
- The answer must be an integer from 0 to 3.
- The answer indicates the correct option's position.
- Questions must test understanding of the document.
- Do not invent facts.
- Write questions and options in {"Arabic" if language == "العربية" else "English"}.

- Each question must have exactly ONE clearly correct answer.
- The other three options must be clearly incorrect.
- Never include multiple correct answers.
- Avoid ambiguous or overlapping options.
- Do not use other valid applications of the same concept as wrong options.
- Make sure the explanation supports the correct answer.
- Review every question before returning the JSON.

DOCUMENT:
{document_text[:18000]}
"""
            
            with st.spinner(
                "جاري إنشاء الأسئلة..."
                if language == "العربية"
                else "Generating questions..."
            ):
                try:
                    import ollama

                    questions = None
                    last_error = "لم يتم إنشاء الأسئلة المطلوبة."

                    # محاولة إنشاء الاختبار حتى 3 مرات
                    for attempt in range(3):

                        response = ollama.chat(
                            model="qwen3.5:4b",
                            think=False,
                            messages=[
                                {
                                    "role": "user",
                                    "content": quiz_prompt
                                    + f"""

IMPORTANT:
You MUST generate EXACTLY {number_of_questions} questions.
Count the questions before returning the JSON.
Do not stop before completing all {number_of_questions} questions.
"""
                                }
                            ],
                            format="json",
                            options={
                                "temperature": 0.2,
                                "num_predict": 5000
                            }
                        )

                        try:
                            raw_result = response["message"]["content"]

                            quiz_data = json.loads(raw_result)

                            candidate_questions = quiz_data["questions"]

                            if len(candidate_questions) != number_of_questions:
                                last_error = (
                                    f"المطلوب {number_of_questions} أسئلة، "
                                    f"لكن النموذج أعاد {len(candidate_questions)}."
                                )
                                continue

                            # التحقق من صحة كل سؤال
                            for question in candidate_questions:

                                if (
                                    len(question["options"]) != 4
                                    or not isinstance(question["answer"], int)
                                    or isinstance(question["answer"], bool)
                                    or question["answer"] not in range(4)
                                ):
                                    raise ValueError("Invalid question format.")

                            questions = candidate_questions
                            break

                        except Exception as attempt_error:
                            last_error = str(attempt_error)
                            continue

                    # التأكد من نجاح إنشاء الاختبار
                    if questions is None:
                        raise ValueError(
                            f"فشل إنشاء الاختبار بعد 3 محاولات. {last_error}"
                        )

                    st.session_state.quiz_data = questions
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_submitted = False

                    for i in range(number_of_questions):
                        st.session_state.pop(f"quiz_answer_{i}", None)

                    st.success(
                        "تم إنشاء الاختبار بنجاح!"
                        if language == "العربية"
                        else "Quiz generated successfully!"
                    )

                except Exception as error:
                    st.error(f"حدث خطأ: {error}")

        # عرض الاختبار
        if st.session_state.get("quiz_data"):

            questions = st.session_state.quiz_data

            st.divider()
            st.subheader(
                "اختبر معلوماتك الآن 📚" if language == "العربية"
                else "Test Your Knowledge 📚"
            )

            total_questions = len(questions)
            submitted = st.session_state.get("quiz_submitted", False)

            # عدد الأسئلة المجاب عنها
            answered_count = sum(
                1 for i in range(total_questions)
                if st.session_state.quiz_answers.get(i)
            )

            # شريط التقدم
            st.write(
                f"تقدمك: {answered_count} من {total_questions} أسئلة"
                if language == "العربية"
                else f"Progress: {answered_count} of {total_questions} questions"
            )

            st.progress(answered_count / total_questions)

            st.divider()

            # عرض الأسئلة
            for i, question in enumerate(questions):

                st.markdown(
                    f"### السؤال {i + 1} من {total_questions}"
                    if language == "العربية"
                    else f"### Question {i + 1} of {total_questions}"
                )

                st.markdown(f"**{question['question']}**")

                answer = st.radio(
                    "اختر إجابتك" if language == "العربية" else "Choose your answer",
                    question["options"],
                    index=None,
                    key=f"quiz_answer_{i}",
                    disabled=submitted,
                    label_visibility="collapsed"
                )

                st.session_state.quiz_answers[i] = answer

                # إظهار التصحيح بعد تسليم الاختبار
                if submitted:

                    correct_answer = question["options"][question["answer"]]

                    if answer == correct_answer:
                        st.success(
                            "إجابة صحيحة ✓"
                            if language == "العربية"
                            else "Correct answer ✓"
                        )
                    else:
                        st.error(
                            "إجابة غير صحيحة ✗"
                            if language == "العربية"
                            else "Incorrect answer ✗"
                        )

                        st.info(
                            f"الإجابة الصحيحة: {correct_answer}"
                            if language == "العربية"
                            else f"Correct answer: {correct_answer}"
                        )

                st.divider()

            # زر تصحيح الاختبار
            if not submitted:

                if st.button(
                    "تصحيح الاختبار ✓" if language == "العربية"
                    else "Submit Quiz ✓",
                    type="primary",
                    use_container_width=True
                ):

                    unanswered = [
                        i for i in range(total_questions)
                        if not st.session_state.quiz_answers.get(i)
                    ]

                    if unanswered:
                        st.warning(
                            f"باقي {len(unanswered)} سؤال بدون إجابة."
                            if language == "العربية"
                            else f"You have {len(unanswered)} unanswered questions."
                        )
                    else:
                        st.session_state.quiz_submitted = True
                        st.rerun()

            # عرض النتيجة النهائية
            if submitted:

                score = sum(
                    1 for i, question in enumerate(questions)
                    if st.session_state.quiz_answers[i]
                    == question["options"][question["answer"]]
                )

                percentage = round(score / total_questions * 100)

                st.divider()

                st.subheader(
                    "نتيجتك النهائية 🏆"
                    if language == "العربية"
                    else "Your Final Result 🏆"
                )

                st.metric(
                    "الدرجة" if language == "العربية" else "Score",
                    f"{score} / {total_questions}"
                )

                st.metric(
                    "النسبة المئوية" if language == "العربية" else "Percentage",
                    f"{percentage}%"
                )

                st.progress(percentage / 100)

                if percentage >= 80:
                    st.success(
                        "ممتاز! أداء رائع، استمر! 🌟"
                        if language == "العربية"
                        else "Excellent work! Keep it up! 🌟"
                    )
                elif percentage >= 50:
                    st.info(
                        "جيد! راجع الأخطاء وحاول مرة أخرى."
                        if language == "العربية"
                        else "Good job! Review your mistakes and try again."
                    )
                else:
                    st.warning(
                        "لا تستسلم! راجع المادة وحاول مجددًا."
                        if language == "العربية"
                        else "Keep going! Review the material and try again."
                    )

                # زر إعادة الاختبار
                if st.button(
                    "إعادة الاختبار 🔄"
                    if language == "العربية"
                    else "Retry Quiz 🔄",
                    type="primary",
                    use_container_width=True
                ):

                    for i in range(total_questions):
                        st.session_state.pop(f"quiz_answer_{i}", None)

                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_submitted = False

                    st.rerun()
