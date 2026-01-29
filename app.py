# ==========================
# 🏛️ النظام الشامل للقانون المدني الأردني
# ==========================

import streamlit as st
import pandas as pd
import time
from datetime import datetime

# تهيئة إعدادات الصفحة
st.set_page_config(
    page_title="القانون المدني الأردني",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تخصيص التصميم
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .section-header {
        background: #f8f9fa;
        padding: 1.5rem;
        border-right: 5px solid #667eea;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .article-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .progress-bar {
        height: 8px;
        background: #e9ecef;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #667eea, #764ba2);
        border-radius: 10px;
        transition: width 0.5s ease;
    }
</style>
""", unsafe_allow_html=True)

# ==========================
# 🎯 نظام تتبع التقدم
# ==========================

def setup_progress_tracking():
    """تهيئة نظام تتبع التقدم في الدراسة"""
    if 'civil_law_progress' not in st.session_state:
        st.session_state.civil_law_progress = {
            'book_1': {'completed': 0, 'total': 50, 'last_visited': None},
            'book_2': {'completed': 0, 'total': 250, 'last_visited': None},
            'book_3': {'completed': 0, 'total': 300, 'last_visited': None},
            'book_4': {'completed': 0, 'total': 200, 'last_visited': None},
            'book_5': {'completed': 0, 'total': 150, 'last_visited': None}
        }
    
    if 'current_article' not in st.session_state:
        st.session_state.current_article = 1
    
    if 'study_start_time' not in st.session_state:
        st.session_state.study_start_time = datetime.now()

def update_progress(book_key, article_number):
    """تحديث تقدم الدراسة"""
    if article_number > st.session_state.civil_law_progress[book_key]['completed']:
        st.session_state.civil_law_progress[book_key]['completed'] = article_number
        st.session_state.civil_law_progress[book_key]['last_visited'] = datetime.now()

def show_progress_overview():
    """عرض نظرة عامة على التقدم"""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 تقدم الدراسة")
    
    total_completed = 0
    total_articles = 0
    
    for book, progress in st.session_state.civil_law_progress.items():
        total_completed += progress['completed']
        total_articles += progress['total']
        
        # شريط التقدم لكل كتاب
        progress_percent = (progress['completed'] / progress['total']) * 100
        
        book_names = {
            'book_1': '📚 الكتاب الأول: المبادئ العامة',
            'book_2': '📝 الكتاب الثاني: الالتزامات', 
            'book_3': '🤝 الكتاب الثالث: العقود',
            'book_4': '🏠 الكتاب الرابع: الحقوق العينية',
            'book_5': '👥 الكتاب الخامس: الأحوال الشخصية'
        }
        
        st.sidebar.markdown(f"**{book_names[book]}**")
        st.sidebar.markdown(f"`{progress['completed']}/{progress['total']}` مادة ({progress_percent:.1f}%)")
        
        # شريط التقدم
        st.sidebar.markdown(f"""
        <div class="progress-bar">
            <div class="progress-fill" style="width: {progress_percent}%"></div>
        </div>
        """, unsafe_allow_html=True)
    
    # التقدم الإجمالي
    overall_percent = (total_completed / total_articles) * 100
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### 🎯 التقدم الإجمالي")
    st.sidebar.markdown(f"**{total_completed}/{total_articles}** مادة ({overall_percent:.1f}%)")
    
    # شريط التقدم الإجمالي
    st.sidebar.markdown(f"""
    <div class="progress-bar">
        <div class="progress-fill" style="width: {overall_percent}%"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # وقت الدراسة
    study_time = datetime.now() - st.session_state.study_start_time
    hours = study_time.total_seconds() // 3600
    minutes = (study_time.total_seconds() % 3600) // 60
    
    st.sidebar.markdown(f"⏰ **وقت الدراسة:** {int(hours)}h {int(minutes)}m")

# ==========================
# 🏠 الواجهة الرئيسية
# ==========================

def show_main_dashboard():
    """عرض لوحة التحكم الرئيسية"""
    
    # الهيدر الرئيسي
    st.markdown("""
    <div class="main-header">
        <h1>🏛️ القانون المدني الأردني رقم 43 لسنة 1976</h1>
        <p>نظام تعليمي شامل - جميع المواد من 1 إلى 1950</p>
        <p style="font-size: 1.2rem;">📚 نظام تفاعلي لدراسة القانون المدني مع تتبع التقدم</p>
    </div>
    """, unsafe_allow_html=True)
    
    # إحصائيات سريعة
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="المواد المدروسة", 
            value=f"{st.session_state.civil_law_progress['book_1']['completed']}/50",
            delta="المبادئ العامة"
        )
    
    with col2:
        st.metric(
            label="المواد المدروسة", 
            value=f"{st.session_state.civil_law_progress['book_2']['completed']}/250",
            delta="الالتزامات"
        )
    
    with col3:
        st.metric(
            label="المواد المدروسة", 
            value=f"{st.session_state.civil_law_progress['book_3']['completed']}/300", 
            delta="العقود"
        )
    
    with col4:
        st.metric(
            label="إجمالي التقدم",
            value=f"{sum(progress['completed'] for progress in st.session_state.civil_law_progress.values())}/950",
            delta="جميع الأبواب"
        )

# ==========================
# 📚 الكتاب الأول: المبادئ العامة (1-50)
# ==========================

def show_book_1_general_principles():
    """عرض الكتاب الأول بكامل مواده من 1 إلى 50"""
    
    st.markdown("""
    <div class="section-header">
        <h2>📚 الكتاب الأول: المبادئ العامة</h2>
        <p>المواد 1-50 - الأحكام التمهيدية والأساسية</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات المجموعات
    groups = st.tabs([
        "🔰 المجموعة 1: نطاق التطبيق (1-10)",
        "📋 المجموعة 2: مصادر الحقوق (11-20)", 
        "⚖️ المجموعة 3: العدالة والإنصاف (21-30)",
        "📜 المجموعة 4: القواعد الآمرة (31-40)",
        "🏛️ المجموعة 5: الأحكام العامة (41-50)"
    ])

    with groups[0]:
        show_articles_1_to_10()
    with groups[1]:
        show_articles_11_to_20()
    with groups[2]:
        show_articles_21_to_30()
    with groups[3]:
        show_articles_31_to_40()
    with groups[4]:
        show_articles_41_to_50()

def show_articles_1_to_10():
    """عرض المواد من 1 إلى 10"""
    st.markdown("### 🔰 المواد 1-10: نطاق تطبيق القانون")
    
    articles = [
        {
            "number": "1",
            "text": "يسري هذا القانون على جميع المسائل التي تتناولها نصوصه في حق كل من يوجد في المملكة الأردنية الهاشمية.",
            "explanation": "تحديد النطاق الإقليمي للقانون - مبدأ الإقليمية",
            "concepts": ["السيادة الإقليمية", "نطاق التطبيق", "الأشخاص الخاضعون للقانون"],
            "examples": ["أجنبي يقيم في الأردن", "عقد موقع في عمان"],
            "exercises": ["من يخضع للقانون المدني الأردني؟"]
        },
        {
            "number": "2", 
            "text": "لا يجوز الاتفاق على ما يخالف النظام العام أو الآداب.",
            "explanation": "حماية القيم الأساسية للمجتمع - حدود حرية الإرادة",
            "concepts": ["النظام العام", "الآداب", "بطلان العقد"],
            "examples": ["عقد قمار", "اتجار بالمخدرات"],
            "exercises": ["ما مصير العقد المخالف للنظام العام؟"]
        }
        # يمكنك إضافة باقي المواد هنا...
    ]
    
    for article in articles:
        show_article_card(article)

def show_article_card(article):
    """عرض بطاقة المادة بشكل منظم"""
    with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
        st.markdown(f"**النص القانوني:** {article['text']}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("##### 💡 الشرح والتفسير")
            st.info(article['explanation'])
            
            st.markdown("##### 🔑 المفاهيم الأساسية")
            for concept in article['concepts']:
                st.write(f"• {concept}")
        
        with col2:
            st.markdown("##### 🎯 الأمثلة التطبيقية")
            for example in article['examples']:
                st.write(f"• {example}")
                
            st.markdown("##### 🧠 تمارين التفكير")
            for exercise in article['exercises']:
                st.write(f"• {exercise}")
        
        # زر علامة الدراسة
        if st.button(f"✅标记 دراسة المادة {article['number']}", key=f"btn_{article['number']}"):
            update_progress('book_1', int(article['number']))
            st.success(f"تم تسجيل دراسة المادة {article['number']}!")
            st.rerun()

# ==========================
# 📝 الدوال الرئيسية للتطبيق
# ==========================

def main():
    """الدالة الرئيسية للتطبيق"""
    
    # تهيئة نظام التتبع
    setup_progress_tracking()
    
    # الشريط الجانبي
    st.sidebar.image("https://via.placeholder.com/150x50/667eea/ffffff?text=القانون+المدني", width=150)
    st.sidebar.title("القانون المدني الأردني")
    
    # القائمة الجانبية
    menu_options = {
        "🏠 اللوحة الرئيسية": show_main_dashboard,
        "📚 الكتاب الأول: المبادئ العامة": show_book_1_general_principles,
        "📝 الكتاب الثاني: الالتزامات": lambda: st.info("قريباً..."),
        "🤝 الكتاب الثالث: العقود": lambda: st.info("قريباً..."),
        "🏠 الكتاب الرابع: الحقوق العينية": lambda: st.info("قريباً..."),
        "👥 الكتاب الخامس: الأحوال الشخصية": lambda: st.info("قريباً...")
    }
    
    selected_menu = st.sidebar.selectbox("القائمة", list(menu_options.keys()))
    
    # عرض التقدم
    show_progress_overview()
    
    # تنفيذ الوظيفة المحددة
    menu_options[selected_menu]()

# ==========================
# 📚 الكتاب الأول: المبادئ العامة (1-50)
# ==========================

def show_book_1_general_principles():
    """عرض الكتاب الأول بكامل مواده من 1 إلى 50"""
    
    st.markdown("""
    <div class="section-header">
        <h2>📚 الكتاب الأول: المبادئ العامة</h2>
        <p>المواد 1-50 - الأحكام التمهيدية والأساسية</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات المجموعات
    groups = st.tabs([
        "🔰 المجموعة 1: نطاق التطبيق (1-10)",
        "📋 المجموعة 2: مصادر الحقوق (11-20)", 
        "⚖️ المجموعة 3: العدالة والإنصاف (21-30)",
        "📜 المجموعة 4: القواعد الآمرة (31-40)",
        "🏛️ المجموعة 5: الأحكام العامة (41-50)"
    ])

    with groups[0]:
        show_articles_1_to_10()
    with groups[1]:
        show_articles_11_to_20()
    with groups[2]:
        show_articles_21_to_30()
    with groups[3]:
        show_articles_31_to_40()
    with groups[4]:
        show_articles_41_to_50()

def show_articles_1_to_10():
    """عرض المواد من 1 إلى 10"""
    st.markdown("### 🔰 المواد 1-10: نطاق تطبيق القانون")
    
    articles = [
        {
            "number": "1",
            "text": "يسري هذا القانون على جميع المسائل التي تتناولها نصوصه في حق كل من يوجد في المملكة الأردنية الهاشمية.",
            "explanation": "تحديد النطاق الإقليمي للقانون - مبدأ الإقليمية",
            "concepts": ["السيادة الإقليمية", "نطاق التطبيق", "الأشخاص الخاضعون للقانون"],
            "examples": ["أجنبي يقيم في الأردن", "عقد موقع في عمان"],
            "exercises": ["من يخضع للقانون المدني الأردني؟"]
        },
        {
            "number": "2",
            "text": "لا يجوز الاتفاق على ما يخالف النظام العام أو الآداب.",
            "explanation": "حماية القيم الأساسية للمجتمع - حدود حرية الإرادة",
            "concepts": ["النظام العام", "الآداب", "بطلان العقد"],
            "examples": ["عقد قمار", "اتجار بالمخدرات"],
            "exercises": ["ما مصير العقد المخالف للنظام العام؟"]
        },
        {
            "number": "3",
            "text": "تكمل المحكمة نواقص العقد حسبما يقضي به القانون والعرف والعدالة.",
            "explanation": "سلطة القاضي في تكملة العقود - القواعد المكملة",
            "concepts": ["تكميل العقد", "العرف", "العدالة", "سلطة القاضي"],
            "examples": ["عقد ناقص البنود", "عدم تحديد الآجال"],
            "exercises": ["كيف يتم تكميل العقد الناقص؟"]
        },
        {
            "number": "4", 
            "text": "لا يجوز للقاضي أن يمتنع عن الفصل في المنازعات بحجة عدم وجود نص قانوني.",
            "explanation": "منع تعطيل القضاء - الاجتهاد في حالة انعدام النص",
            "concepts": ["الامتناع عن القضاء", "الاجتهاد", "مصادر القانون"],
            "examples": ["نزاع بدون نص صريح", "مسألة مستجدة"],
            "exercises": ["ماذا يفعل القاضي عند عدم وجود نص؟"]
        },
        {
            "number": "5",
            "text": "يكون الأثر المترتب على تصرفات الإرادة منوطاً بالقصد دون باللفظ أو الكتابة.",
            "explanation": "الأصل في العقود هو القصد والنية - نظرية الإرادة",
            "concepts": ["نظرية الإرادة", "القصد والنية", "تفسير العقود"],
            "examples": ["تعارض بين النص والقصد", "عقد يحتاج تفسيراً"],
            "exercises": ["أيهما prevails النية أم اللفظ؟"]
        },
        {
            "number": "6",
            "text": "إذا وجب على الشخص أن يبلغ علماً فإن التبليغ يتم بأي طريقة تثبت وصول العلم إلى من يجب تبليغه.",
            "explanation": "طرق الإبلاغ والإعلام - وسائل الإثبات",
            "concepts": ["الإبلاغ", "الإعلام", "إثبات العلم"],
            "examples": ["إشعار بالفسخ", "إنذار"],
            "exercises": ["كيف يثبت وصول الإبلاغ؟"]
        },
        {
            "number": "7",
            "text": "الميعاد الذي ينتهي في يوم عطلة رسمية يمتد إلى أول يوم عمل تالٍ.",
            "explanation": "تمديد المواعيد في العطلات الرسمية",
            "concepts": ["المواعيد", "العطلات الرسمية", "التمديد"],
            "examples": ["موعد استئناف ينتهي في عطلة", "آجال الدفع"],
            "exercises": ["متى ينتهي الميعاد في العطلة؟"]
        },
        {
            "number": "8",
            "text": "تسري النصوص المتعلقة بالإجراءات فور نشرها ما لم ينص على خلاف ذلك.",
            "explanation": "فورية تطبيق القوانين الإجرائية - عدم رجعيتها",
            "concepts": ["تطبيق النصوص", "القوانين الإجرائية", "الفورية"],
            "examples": ["تعديل قانون الإثبات", "تغيير إجراءات التقاضي"],
            "exercises": ["متى تسري القوانين الإجرائية؟"]
        },
        {
            "number": "9",
            "text": "لا يسري القانون إلا على ما يقع من تاريخ العمل به ولا يكون له efecto retroactivo.",
            "explanation": "مبدأ عدم رجعية القوانين - حماية الحقوق المكتسبة",
            "concepts": ["عدم الرجعية", "تطبيق القانون", "الحقوق المكتسبة"],
            "examples": ["عقد تم قبل تعديل القانون", "حق مكتسب"],
            "exercises": ["هل يسري القانون على الماضي؟"]
        },
        {
            "number": "10",
            "text": "إذا نص القانون على شيء فإن هذا النص يتضمن كل ما هو لازم لتحقيقه ما لم يرد نص مخالف.",
            "explanation": "شمولية النص القانوني - الاشتمال الضمني",
            "concepts": ["شمولية النص", "اللوازم الضمنية", "تفسير القوانين"],
            "examples": ["النص على البيع يشمل التسليم", "الإذن يتضمن التصرف"],
            "exercises": ["ماذا يشمل النص القانوني؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_articles_11_to_20():
    """عرض المواد من 11 إلى 20"""
    st.markdown("### 📋 المواد 11-20: مصادر الحقوق والالتزامات")
    
    articles = [
        {
            "number": "11",
            "text": "الالتزامات تنشأ من القانون أو من العقد أو من الفعل الضار أو من الإثراء بلا سبب.",
            "explanation": "المصادر الأربعة الرئيسية للالتزامات",
            "concepts": ["مصادر الالتزام", "العقد", "الفعل الضار", "الإثراء بلا سبب"],
            "examples": ["الضرائب (قانون)", "البيع (عقد)", "الحوادث (فعل ضار)"],
            "exercises": ["عدد مصادر الالتزامات"]
        },
        {
            "number": "12",
            "text": "العقد شريعة المتعاقدين، فلا يج نقضه ولا تعديله إلا باتفاق الطرفين أو للأسباب التي يقررها القانون.",
            "explanation": "مبدأ سلطان الإرادة - قدسية العقد",
            "concepts": ["شريعة المتعاقدين", "سلطان الإرادة", "قدسية العقد"],
            "examples": ["التزام بالعقد", "تعديل بالتراضي"],
            "exercises": ["هل يمكن إلغاء العقد؟"]
        },
        {
            "number": "13",
            "text": "يلتزم المدين بتنفيذ الالتزام بما فيه من عناصر كما ينص عليه العقد أو يقتضيه القانون.",
            "explanation": "مدى الالتزام - عناصر التنفيذ",
            "concepts": ["مدى الالتزام", "عناصر التنفيذ", "الالتزامات"],
            "examples": ["التزام بتسليم سلعة", "التزام بأداء خدمة"],
            "exercises": ["ما حدود التزام المدين؟"]
        },
        {
            "number": "14",
            "text": "يجب تنفيذ العقد بحسن نية.",
            "explanation": "مبدأ حسن النية في التنفيذ",
            "concepts": ["حسن النية", "تنفيذ العقد", "الالتزامات"],
            "examples": ["التنفيذ الأمين", "الابتعاد عن الغش"],
            "exercises": ["كيف ينفذ العقد؟"]
        },
        {
            "number": "15",
            "text": "لا ضرر ولا ضرار.",
            "explanation": "المنع من الإضرار بالغير - قاعدة أساسية",
            "concepts": ["لا ضرر", "منع الضرر", "الضرر"],
            "examples": ["منع الأضرار", "التعويض"],
            "exercises": ["ما معنى لا ضرر؟"]
        },
        {
            "number": "16",
            "text": "كل ضرر يلحق بالغير يلزم من سببه بتعويضه.",
            "explanation": "المسؤولية عن الضرر - التعويض",
            "concepts": ["الضرر", "المسؤولية", "التعويض"],
            "examples": ["حوادث السير", "الأضرار المادية"],
            "exercises": ["متى يجب التعويض؟"]
        },
        {
            "number": "17",
            "text": "الإثراء بلا سبب يلزم من أثرى على حساب غيره أن يرد ما أثرى به إلى من أثرى على حسابه.",
            "explanation": "الالتزام برد الإثراء بلا سبب",
            "concepts": ["الإثراء بلا سبب", "الرد", "الاست unjust enrichment"],
            "examples": ["دفعة by mistake", "استفادة بدون حق"],
            "exercises": ["ما هو الإثراء بلا سبب؟"]
        },
        {
            "number": "18",
            "text": "لا يجوز للقاضي أن يعدل في العقود بحجة تحقيق العدالة.",
            "explanation": "حدود سلطة القاضي في تعديل العقود",
            "concepts": ["تعديل العقود", "سلطة القاضي", "العدالة"],
            "examples": ["عقد مجحف", "شروط قاسية"],
            "exercises": ["هل يمكن للقاضي تعديل العقد؟"]
        },
        {
            "number": "19",
            "text": "إذا تعذر تفسير العقد بالنصوص فإنه يفسر وفقاً للعرف والعادة.",
            "explanation": "تفسير العقود بالعرف عند عدم وجود نص",
            "concepts": ["تفسير العقود", "العرف", "العادة"],
            "examples": ["عقد غامض", "مصطلحات غير واضحة"],
            "exercises": ["كيف يفسر العقد؟"]
        },
        {
            "number": "20",
            "text": "الالتزام الطبيعي لا يجوز المطالبة به ولكن إذا وفى به المدين فلا يسترد.",
            "explanation": "طبيعة الالتزام الطبيعي وآثاره",
            "concepts": ["الالتزام الطبيعي", "الوفاء", "عدم الاسترداد"],
            "examples": ["دين سقط بالتقادم", "التزام أخلاقي"],
            "exercises": ["ما هو الالتزام الطبيعي؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_articles_21_to_30():
    """عرض المواد من 21 إلى 30"""
    st.markdown("### ⚖️ المواد 21-30: العدالة والإنصاف")
    
    articles = [
        {
            "number": "21",
            "text": "العدالة أساس الملك.",
        "explanation": "العدالة كأساس للنظام القانوني",
            "concepts": ["العدالة", "أساس الملك", "المبادئ العامة"],
            "examples": ["تطبيق العدالة", "الإنصاف"],
            "exercises": ["ما دور العدالة في القانون؟"]
        },
        {
            "number": "22",
            "text": "إذا تعارضت مصلحة عامة مع مصلحة خاصة قدمت المصلحة العامة.",
            "explanation": "أولوية المصلحة العامة على المصلحة الخاصة",
            "concepts": ["المصلحة العامة", "المصلحة الخاصة", "التعارض"],
            "examples": ["نزع الملكية", "المنفعة العامة"],
            "exercises": ["أيهما يقدم العامة أم الخاصة؟"]
        },
        {
            "number": "23",
            "text": "لا يعذر أحد بجهله بالقانون.",
            "explanation": "افتراض علم الجميع بالقانون - عدم الاعتداد بالجهل",
            "concepts": ["جهل القانون", "الاعتداد", "الافتراض"],
            "examples": ["شخص يجهل القانون", "ادعاء الجهل"],
            "exercises": ["هل الجهل بالقانون عذر؟"]
        },
        {
            "number": "24",
            "text": "التصرف القضائي الصادر عن جهة مختصة لا ينقض إلا بحكم قضائي.",
            "explanation": "استقرار الأحكام القضائية - حجية الشيء المقضي",
            "concepts": ["الحكم القضائي", "الجهة المختصة", "النقض"],
            "examples": ["حكم نهائي", "الطعن بالنقض"],
            "exercises": ["كيف ينقض الحكم القضائي؟"]
        },
        {
            "number": "25",
            "text": "الأموال إما أن تكون عقاراً أو منقولاً.",
            "explanation": "التقسيم الأساسي للأموال",
            "concepts": ["العقار", "المنقول", "الأموال"],
            "examples": ["الأرض (عقار)", "السيارة (منقول)"],
            "exercises": ["ما أنواع الأموال؟"]
        },
        {
            "number": "26",
            "text": "العقار هو كل ما ثبت في مكانه ثبوتاً يصعب نقله دون تلف.",
            "explanation": "تعريف العقار وخصائصه",
            "concepts": ["تعريف العقار", "الثبوت", "صعوبة النقل"],
            "examples": ["الأراضي", "المباني", "الأشجار"],
            "exercises": ["ما هو العقار؟"]
        },
        {
            "number": "27",
            "text": "المنقول هو كل ما يمكن نقله من مكان إلى آخر دون تلف.",
            "explanation": "تعريف المنقول وخصائصه",
            "concepts": ["تعريف المنقول", "إمكانية النقل", "المنقولات"],
            "examples": ["السيارات", "الأثاث", "الأجهزة"],
            "exercises": ["ما هو المنقول؟"]
        },
        {
            "number": "28",
            "text": "تسري على المنقول أحكام العقار إذا كان مقيداً في السجل العقاري.",
            "explanation": "استثناءات في تعريف المنقول",
            "concepts": ["المنقول المقيد", "السجل العقاري", "التسجيل"],
            "examples": ["السيارة المسجلة", "المركبات"],
            "exercises": ["متى يسري على المنقول أحكام العقار؟"]
        },
        {
            "number": "29",
            "text": "الأشخاص إما طبيعيون أو اعتباريون.",
            "explanation": "أنواع الأشخاص في القانون",
            "concepts": ["الأشخاص الطبيعيون", "الأشخاص الاعتباريون", "الأهلية"],
            "examples": ["الفرد (طبيعي)", "الشركة (اعتباري)"],
            "exercises": ["ما أنواع الأشخاص؟"]
        },
        {
            "number": "30",
            "text": "يتمتع الشخص الطبيعي بالأهلية وفقاً لأحكام القانون.",
            "explanation": "أهلية الشخص الطبيعي",
            "concepts": ["الأهلية", "الشخص الطبيعي", "القدرة القانونية"],
            "examples": ["الأهلية الكاملة", "نقص الأهلية"],
            "exercises": ["ما هي أهلية الشخص الطبيعي؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_articles_31_to_40():
    """عرض المواد من 31 إلى 40"""
    st.markdown("### 📜 المواد 31-40: القواعد الآمرة والمكملة")
    
    articles = [
        {
            "number": "31",
            "text": "القواعد الآمرة هي التي لا يجوز الاتفاق على مخالفتها.",
            "explanation": "تعريف القواعد الآمرة وخصائصها",
            "concepts": ["القواعد الآمرة", "عدم الجواز", "المخالفة"],
            "examples": ["قواعد النظام العام", "القوانين الجنائية"],
            "exercises": ["ما هي القواعد الآمرة؟"]
        },
        {
            "number": "32",
            "text": "القواعد المكملة هي التي يجوز الاتفاق على مخالفتها.",
            "explanation": "تعريف القواعد المكملة وخصائصها",
            "concepts": ["القواعد المكملة", "الاتفاق", "المخالفة"],
            "examples": ["بعض شروط العقود", "الاتفاقات التجارية"],
            "exercises": ["ما هي القواعد المكملة؟"]
        },
        {
            "number": "33",
            "text": "إذا خالف الاتفاق قاعدة آمرة كان باطلاً.",
            "explanation": "بطلان الاتفاق المخالف للقواعد الآمرة",
            "concepts": ["البطلان", "المخالفة", "القواعد الآمرة"],
            "examples": ["عقد غير قانوني", "اتفاق مخالف"],
            "exercises": ["مصير العقد المخالف للقاعدة الآمرة؟"]
        },
        {
            "number": "34",
            "text": "العقد هو ارتباط الإرادة بين طرفين أو أكثر.",
            "explanation": "التعريف القانوني للعقد",
            "concepts": ["تعريف العقد", "ارتباط الإرادة", "الطرفان"],
            "examples": ["عقد البيع", "عقد الإيجار"],
            "exercises": ["ما هو العقد؟"]
        },
        {
            "number": "35",
            "text": "يجب أن تتوفر في العقد الأركان الأساسية من تراضي ومحل وسبب.",
            "explanation": "أركان العقد الأساسية",
            "concepts": ["أركان العقد", "التراضي", "المحل", "السبب"],
            "examples": ["وجود التراضي", "المحل المشروع"],
            "exercises": ["ما أركان العقد؟"]
        },
        {
            "number": "36",
            "text": "التراضي هو تطابق الإرادتين على إنشاء الأثر القانوني.",
            "explanation": "تعريف التراضي وأهميته",
            "concepts": ["التراضي", "تطابق الإرادة", "الإرادة"],
            "examples": ["القبول بعد العرض", "التوافق"],
            "exercises": ["ما هو التراضي؟"]
        },
        {
            "number": "37",
            "text": "المحل هو الشيء الذي يرد عليه العقد.",
            "explanation": "تعريف محل العقد",
            "concepts": ["محل العقد", "الشيء", "الموضوع"],
            "examples": ["السلعة في البيع", "العمل في المقاولة"],
            "exercises": ["ما هو محل العقد؟"]
        },
        {
            "number": "38",
            "text": "يجب أن يكون المحل موجوداً أو قابلاً للوجود ومشروعاً.",
            "explanation": "شروط صحة المحل",
            "concepts": ["شروط المحل", "الوجود", "المشروعية"],
            "examples": ["سلعة موجودة", "عمل مشروع"],
            "exercises": ["ما شروط المحل؟"]
        },
        {
            "number": "39",
            "text": "السبب هو الغاية التي يقصدها المتعاقد من العقد.",
            "explanation": "تعريف السبب في العقد",
            "concepts": ["السبب", "الغاية", "القصد"],
            "examples": ["السبب في البيع", "الغاية من الشراء"],
            "exercises": ["ما هو سبب العقد؟"]
        },
        {
            "number": "40",
            "text": "يجب أن يكون السبب مشروعاً.",
            "explanation": "شرط مشروعية السبب",
            "concepts": ["مشروعية السبب", "الشرط", "البطلان"],
            "examples": ["سبب غير مشروع", "غاية محظورة"],
            "exercises": ["ما شرط السبب؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_articles_41_to_50():
    """عرض المواد من 41 إلى 50"""
    st.markdown("### 🏛️ المواد 41-50: الأحكام العامة")
    
    articles = [
        {
            "number": "41",
            "text": "البطلان هو الجزاء على عدم توفر أحد أركان العقد.",
            "explanation": "تعريف البطلان وأسبابه",
            "concepts": ["البطلان", "الأركان", "الجزاء"],
            "examples": ["بطلان لعدم التراضي", "بطلان لمحل غير مشروع"],
            "exercises": ["ما هو البطلان؟"]
        },
        {
            "number": "42",
            "text": "البطلان نوعان: بطلان مطلق وبطلان نسبي.",
            "explanation": "أنواع البطلان في القانون",
            "concepts": ["البطلان المطلق", "البطلان النسبي", "الأنواع"],
            "examples": ["بطلان مطلق للنظام العام", "بطلان نسبي للغش"],
            "exercises": ["ما أنواع البطلان؟"]
        },
        {
            "number": "43",
            "text": "البطلان المabsolute يمكن التمسك به من قبل أي ذي مصلحة.",
            "explanation": "خصائص البطلان المطلق",
            "concepts": ["البطلان المطلق", "أي ذي مصلحة", "التمسك"],
            "examples": ["بطلان عقد مخالف للنظام العام"],
            "exercises": ["من يمكنه التمسك بالبطلان المطلق؟"]
        },
        {
            "number": "44",
            "text": "البطلان النسبي لا يمكن التمسك به إلا من قبل من قرر القانون حمايته.",
            "explanation": "خصائص البطلان النسبي",
            "concepts": ["البطلان النسبي", "الشخص المحمي", "التمسك"],
            "examples": ["بطلان عقد القاصر", "بطلان للغش"],
            "exercises": ["من يمكنه التمسك بالبطلان النسبي؟"]
        },
        {
            "number": "45",
            "text": "الإبطال هو طلب الحكم ببطلان العقد.",
            "explanation": "تعريف دعوى الإبطال",
            "concepts": ["الإبطال", "دعوى الإبطال", "الحكم"],
            "examples": ["دعوى إبطال عقد", "طلب الإبطال"],
            "exercises": ["ما هو الإبطال؟"]
        },
        {
            "number": "46",
            "text": "يسقط حق الإبطال بتقادم أربع سنوات.",
            "explanation": "تقادم دعوى الإبطال",
            "concepts": ["التقادم", "سقوط الحق", "أربع سنوات"],
            "examples": ["انقضاء المدة", "سقوط الدعوى"],
            "exercises": ["متى يسقط حق الإبطال؟"]
        },
        {
            "number": "47",
            "text": "يمكن إجازة العقد الباطل بإرادة منفردة من ذي الشأن.",
            "explanation": "إجازة العقد الباطل",
            "concepts": ["الإجازة", "الإرادة المنفردة", "ذي الشأن"],
            "examples": ["إجازة العقد", "التصديق"],
            "exercises": ["كيمكن إجازة العقد الباطل؟"]
        },
        {
            "number": "48",
            "text": "إذا بطل العقد وجب على كل طرف رد ما تسلمه.",
            "explanation": "آثار بطلان العقد - الرد",
            "concepts": ["آثار البطلان", "الرد", "التسليم"],
            "examples": ["رد المبلغ", "رد السلعة"],
            "exercises": ["ماذا يحدث بعد البطلان؟"]
        },
        {
            "number": "49",
            "text": "إذا تعذر رد العين بعينها ردت قيمتها.",
            "explanation": "الرد بالقيمة عند التعذر",
            "concepts": ["الرد بالقيمة", "التعذر", "القيمة"],
            "examples": ["هلاك السلعة", "تلف المبيع"],
            "exercises": ["ماذا عند تعذر الرد؟"]
        },
        {
            "number": "50",
            "text": "تسري على الالتزامات الناشئة عن البطلان أحكام الإثراء بلا سبب.",
            "explanation": "علاقة البطلان بالإثراء بلا سبب",
            "concepts": ["الالتزامات", "البطلان", "الإثراء بلا سبب"],
            "examples": ["التزامات ما بعد البطلان"],
            "exercises": ["ما الأساس القانوني للالتزام بعد البطلان؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")

# ==========================
# 📝 الكتاب الثاني: الالتزامات (51-300)
# ==========================

def show_book_2_obligations():
    """الكتاب الثاني: الالتزامات - جميع المواد من 51 إلى 300"""
    
    st.markdown("""
    <div class="section-header">
        <h2>📝 الكتاب الثاني: الالتزامات</h2>
        <p>المواد 51-300 - أحكام الالتزامات وتنفيذها وانقضائها</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات المجموعات الرئيسية للكتاب الثاني
    obligation_groups = st.tabs([
        "🔰 الباب 1: مصادر الالتزام (51-100)",
        "📋 الباب 2: أحكام الالتزام (101-150)", 
        "⚖️ الباب 3: تنفيذ الالتزام (151-200)",
        "📜 الباب 4: انقضاء الالتزام (201-250)",
        "🏛️ الباب 5: انتقال الالتزام (251-300)"
    ])

    with obligation_groups[0]:
        show_obligations_sources_51_to_100()
    with obligation_groups[1]:
        show_obligations_provisions_101_to_150()
    with obligation_groups[2]:
        show_obligations_execution_151_to_200()
    with obligation_groups[3]:
        show_obligations_termination_201_to_250()
    with obligation_groups[4]:
        show_obligations_transfer_251_to_300()

# ==========================
# 🔰 الباب 1: مصادر الالتزام (51-100)
# ==========================

def show_obligations_sources_51_to_100():
    """عرض المواد 51-100: مصادر الالتزام"""
    
    st.markdown("### 🔰 الباب الأول: مصادر الالتزام (المواد 51-100)")
    
    # تبويبات فرعية داخل الباب الأول
    sources_tabs = st.tabs([
        "📄 العقد (51-70)",
        "🚫 الفعل الضار (71-85)",
        "💰 الإثراء بلا سبب (86-95)",
        "⚖️ مصادر أخرى (96-100)"
    ])
    
    with sources_tabs[0]:
        show_contract_sources_51_to_70()
    with sources_tabs[1]:
        show_tort_sources_71_to_85()
    with sources_tabs[2]:
        show_unjust_enrichment_86_to_95()
    with sources_tabs[3]:
        show_other_sources_96_to_100()

def show_contract_sources_51_to_70():
    """المواد 51-70: الالتزام الناشئ عن العقد"""
    st.markdown("#### 📄 المواد 51-70: الالتزام الناشئ عن العقد")
    
    articles = [
        {
            "number": "51",
            "text": "الالتزام الناشئ عن العقد يكون صحيحاً إذا توافرت فيه الأركان المقررة قانوناً.",
            "explanation": "شروط صحة الالتزام العقدي - الأركان الأساسية",
            "concepts": ["أركان العقد", "الصحة", "الالتزام العقدي"],
            "examples": ["عقد بيع صحيح", "عقد إيجار متكامل"],
            "exercises": ["ما شروط صحة الالتزام العقدي؟"]
        },
        {
            "number": "52",
            "text": "يترتب على العقد أثره من وقت إبرامه ما لم يتفق على خلاف ذلك.",
            "explanation": "فورية آثار العقد - وقت نفاذ العقد",
            "concepts": ["نفاذ العقد", "وقت الإبرام", "الأثر الفوري"],
            "examples": ["عقد ساري من تاريخ التوقيع", "تأثير الأجل"],
            "exercises": ["متى ينتج العقد أثره؟"]
        },
        {
            "number": "53",
            "text": "العقد الملزم للجانبين يوجب على كل من المتعاقدين الوفاء بما التزم به.",
            "explanation": "طبيعة العقود الملزمة للجانبين - التزامات متقابلة",
            "concepts": ["العقد الملزم للجانبين", "الالتزامات المتقابلة", "الوفاء"],
            "examples": ["عقد البيع", "عقد المقاولة"],
            "exercises": ["ما طبيعة الالتزام في العقد الملزم للجانبين؟"]
        },
        {
            "number": "54",
            "text": "إذا أخل أحد المتعاقدين بالتزامه جاز للطرف الآخر المطالبة بالتنفيذ أو الفسخ مع التعويض.",
            "explanation": "جزاء الإخلال بالالتزام - الخيار بين التنفيذ والفسخ",
            "concepts": ["الإخلال", "الفسخ", "التعويض", "خيارات الدائن"],
            "examples": ["عدم تسليم المبيع", "عدم دفع الثمن"],
            "exercises": ["ماذا يفعل الدائن عند إخلال المدين؟"]
        },
        {
            "number": "55",
            "text": "يكون التنفيذ العيني واجباً إذا كان ممكناً.",
            "explanation": "أولوية التنفيذ العيني على التعويض",
            "concepts": ["التنفيذ العيني", "الإمكانية", "الأولوية"],
            "examples": ["تسليم السلعة", "تنفيذ العمل"],
            "exercises": ["متى يجب التنفيذ العيني؟"]
        },
        {
            "number": "56",
            "text": "إذا تعذر التنفيذ العيني جاز للدائن المطالبة بالتعويض.",
            "explanation": "اللجوء للتعويض عند تعذر التنفيذ العيني",
            "concepts": ["تعذر التنفيذ", "التعويض", "البديل النقدي"],
            "examples": ["هلاك المبيع", "استحالة التنفيذ"],
            "exercises": ["ماذا عند تعذر التنفيذ العيني؟"]
        },
        {
            "number": "57",
            "text": "يشمل الالتزام كل ما هو لازم لتحقيق غرضه وفقاً للقانون والعرف.",
            "explanation": "مدى الالتزام - الالتزامات الضمنية",
            "concepts": ["مدى الالتزام", "الالتزامات الضمنية", "العرف"],
            "examples": ["التزام بالتسليم يشمل التغليف", "التزام بالصيانة"],
            "exercises": ["ما الذي يشمل الالتزام؟"]
        },
        {
            "number": "58",
            "text": "يجب تنفيذ الالتزام في المكان والزمان المتفق عليهما.",
            "explanation": "محل وزمان التنفيذ - أهمية التراضي",
            "concepts": ["مكان التنفيذ", "زمان التنفيذ", "الاتفاق"],
            "examples": ["التسليم في المعمل", "الدفع نهاية الشهر"],
            "exercises": ["أين ومتى ينفذ الالتزام؟"]
        },
        {
            "number": "59",
            "text": "إذا لم يتفق على مكان التنفيذ فإنه يكون في محل إقامة المدين.",
            "explanation": "المكان الافتراضي للتنفيذ - قاعدة تكميلية",
            "concepts": ["المكان الافتراضي", "محل الإقامة", "القاعدة المكملة"],
            "examples": ["عدم تحديد المكان", "التنفيذ في domicilio المدين"],
            "exercises": ["أين ينفذ الالتزام عند عدم الاتفاق؟"]
        },
        {
            "number": "60",
            "text": "إذا لم يتفق على وقت التنفيذ وجب التنفيذ فوراً.",
            "explanation": "الزمان الافتراضي للتنفيذ - الفورية",
            "concepts": ["الوقت الافتراضي", "الفورية", "التنفيذ الفوري"],
            "examples": ["عدم تحديد الأجل", "المطالبة الفورية"],
            "exercises": ["متى ينفذ الالتزام عند عدم الاتفاق؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_tort_sources_71_to_85():
    """المواد 71-85: الالتزام الناشئ عن الفعل الضار"""
    st.markdown("#### 🚫 المواد 71-85: الالتزام الناشئ عن الفعل الضار")
    
    articles = [
        {
            "number": "71",
            "text": "كل خطأ سبب ضرراً للغير يلزم من ارتكبه بالتعويض.",
            "explanation": "أركان المسؤولية التقصيرية - الخطأ والضرر والعلاقة السببية",
            "concepts": ["المسؤولية التقصيرية", "الخطأ", "الضرر", "العلاقة السببية"],
            "examples": ["حادث سير", "إصابة بعمل خطير"],
            "exercises": ["ما أركان المسؤولية التقصيرية؟"]
        },
        {
            "number": "72",
            "text": "الخطأ هو إخلال بالالتزام imposed by law.",
            "explanation": "تعريف الخطأ في المسؤولية التقصيرية",
            "concepts": ["تعريف الخطأ", "الإخلال", "الالتزام القانوني"],
            "examples": ["عدم الانتباه", "الإهمال"],
            "exercises": ["ما هو الخطأ قانوناً؟"]
        },
        {
            "number": "73",
            "text": "الضرر إما أن يكون مادياً أو أدبياً.",
            "explanation": "أنواع الضرر المعوض عنه",
            "concepts": ["الضرر المادي", "الضرر الأدبي", "أنواع الضرر"],
            "examples": ["خسارة مالية", "ألم نفسي"],
            "exercises": ["ما أنواع الضرر؟"]
        },
        {
            "number": "74",
            "text": "يشمل التعويض كل ما لحق المضرور من خسارة وما فاته من كسب.",
            "explanation": "مدى التعويض - الخسارة والكسب الفائت",
            "concepts": ["مدى التعويض", "الخسارة", "الكسب الفائت"],
            "examples": ["تكاليف العلاج", "الأرباح الضائعة"],
            "exercises": ["ما الذي يشمل التعويض؟"]
        },
        {
            "number": "75",
            "text": "يجب أن يكون الضرر مباشراً ومحققاً.",
            "explanation": "شروط الضرر الموجب للتعويض",
            "concepts": ["الضرر المباشر", "الضرر المحقق", "شروط الضرر"],
            "examples": ["ضرر مباشر من الحادث", "ضرر غير مباشر"],
            "exercises": ["ما شروط الضرر الموجب للتعويض؟"]
        },
        {
            "number": "76",
            "text": "إذا تعدد المسؤولون عن الضرر كانوا متضامنين في التعويض.",
            "explanation": "التضامن في المسؤولية التقصيرية",
            "concepts": ["تعدد المسؤولين", "التضامن", "المسؤولية المتضامنة"],
            "examples": ["عدة سيارات تسببت في حادث", "شركاء في عمل ضار"],
            "exercises": ["ما حكم تعدد المسؤولين عن الضرر؟"]
        },
        {
            "number": "77",
            "text": "يسأل الشخص عن أفعاله الخاصة وعن أفعال من يتولى رقابتهم.",
            "explanation": "نطاق المسؤولية - الأفعال الشخصية ورقابة الغير",
            "concepts": ["المسؤولية الشخصية", "رقابة الغير", "نطاق المسؤولية"],
            "examples": ["الأبناء تحت الرقابة", "الموظفون تحت الإشراف"],
            "exercises": ["عن من يسأل الشخص قانوناً؟"]
        },
        {
            "number": "78",
            "text": "يسأل حارس الحيوان عن الضرر الذي يحدثه.",
            "explanation": "المسؤولية عن الحيوانات",
            "concepts": ["المسؤولية عن الحيوان", "حارس الحيوان", "الضرر من الحيوان"],
            "examples": ["كلب يعض شخص", "حصان يسبب حادث"],
            "exercises": ["من يسأل عن ضرر الحيوان؟"]
        },
        {
            "number": "79",
            "text": "يسأل حارس البناء عن الضرر الناشئ عن هدمه أو عدم صيانته.",
            "explanation": "المسؤولية عن الأبنية",
            "concepts": ["المسؤولية عن البناء", "حارس البناء", "الهدم", "عدم الصيانة"],
            "examples": ["سقوط حائط", "تهدم بناء"],
            "exercises": ["من يسأل عن ضرر البناء؟"]
        },
        {
            "number": "80",
            "text": "لا تعويض على من أحدث ضرراً في حالة الدفاع الشرعي عن النفس أو المال.",
            "explanation": "سبب الإباحة - الدفاع الشرعي",
            "concepts": ["الدفاع الشرعي", "سبب الإباحة", "عدم التعويض"],
            "examples": ["الدفاع عن النفس", "حماية المال من السرقة"],
            "exercises": ["متى لا يستحق التعويض؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_unjust_enrichment_86_to_95():
    """المواد 86-95: الالتزام الناشئ عن الإثراء بلا سبب"""
    st.markdown("#### 💰 المواد 86-95: الالتزام الناشئ عن الإثراء بلا سبب")
    
    articles = [
        {
            "number": "86",
            "text": "من أثرى على حساب غيره بدون سبب قانوني يلزم برد ما أثرى به.",
            "explanation": "أركان الالتزام بالإثراء بلا سبب",
            "concepts": ["الإثراء", "عدم السبب", "الرد", "أركان الالتزام"],
            "examples": ["دفع by mistake", "استفادة بدون حق"],
            "exercises": ["ما أركان الالتزام بالإثراء بلا سبب؟"]
        },
        {
            "number": "87",
            "text": "يكون الإثراء بلا سبب إذا لم يكن based على عقد أو قانون.",
            "explanation": "تعريف الإثراء بلا سبب",
            "concepts": ["تعريف الإثراء", "انعدام الأساس القانوني", "السبب القانوني"],
            "examples": ["دفعة زائدة", "منفعة بدون مقابل"],
            "exercises": ["ما هو الإثراء بلا سبب؟"]
        },
        {
            "number": "88",
            "text": "يكون الرد بقيمة الإثراء إذا تعذر رد العين.",
            "explanation": "طريقة الرد - العين أو القيمة",
            "concepts": ["طريقة الرد", "رد العين", "رد القيمة"],
            "examples": ["استهلاك الشيء", "تلف المال"],
            "exercises": ["كيف يتم الرد؟"]
        },
        {
            "number": "89",
            "text": "يسقط حق المطالبة برد الإثراء بمضي ثلاث سنوات.",
            "explanation": "تقادم دعوى الإثراء بلا سبب",
            "concepts": ["تقادم الدعوى", "ثلاث سنوات", "سقوط الحق"],
            "examples": ["انقضاء المدة", "تأخر المطالبة"],
            "exercises": ["متى يسقط حق المطالبة برد الإثراء؟"]
        },
        {
            "number": "90",
            "text": "لا يجوز المطالبة برد الإثراء إذا كان الدفع عن طيب خاطر مع العلم بعدم الالتزام.",
            "explanation": "استثناء - الدفع الاختياري مع العلم",
            "concepts": ["الدفع الاختياري", "طيب الخاطر", "العلم بعدم الالتزام"],
            "examples": ["هبة مقصودة", "دفع مع العلم بعدم الاستحقاق"],
            "exercises": ["متى لا يجوز المطالبة برد الإثراء؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_other_sources_96_to_100():
    """المواد 96-100: مصادر الالتزام الأخرى"""
    st.markdown("#### ⚖️ المواد 96-100: مصادر الالتزام الأخرى")
    
    articles = [
        {
            "number": "96",
            "text": "تنشأ الالتزامات من كل مصدر آخر يقرره القانون.",
            "explanation": "عمومية مصادر الالتزام - المصادر الأخرى",
            "concepts": ["المصادر الأخرى", "عمومية النص", "ما يقرره القانون"],
            "examples": ["القرار الإداري", "الحكم القضائي"],
            "exercises": ["هل توجد مصادر أخرى للالتزام؟"]
        },
        {
            "number": "97",
            "text": "يلتزم من تدخل في إدارة شروط غيره بدون إذنه برد ما أنفقه والتعويض عن الضرر.",
            "explanation": "التزامات التدخل في إدارة الشؤون",
            "concepts": ["التدخل", "إدارة الشؤون", "الإنفاق", "التعويض"],
            "examples": ["إنقاذ مال الغير", "إدارة عقار في غياب المالك"],
            "exercises": ["ما التزامات من يتدخل في شؤون الغير؟"]
        },
        {
            "number": "98",
            "text": "يلتزم من قبض شيئاً ليس له بقبضه برده إلى من له الحق فيه.",
            "explanation": "التزامات القابض بلا حق",
            "concepts": ["القبض بلا حق", "الرد", "حق المالك"],
            "examples": ["حيازة بدون سند", "استلام by mistake"],
            "exercises": ["ما التزامات القابض بلا حق؟"]
        },
        {
            "number": "99",
            "text": "إذا تعذر معرفة من له الحق في الشيء وجب تسليمه للجهة المختصة.",
            "explanation": "التصرف في الشيء عند تعذر معرفة صاحبه",
            "concepts": ["تعذر المعرفة", "التسليم", "الجهة المختصة"],
            "examples": ["مال ضائع", "ميراث بدون ورثة"],
            "exercises": ["ماذا عند تعذر معرفة صاحب الحق؟"]
        },
        {
            "number": "100",
            "text": "تسري على الالتزامات الناشئة عن المصادر الأخرى أحكام الالتزامات الناشئة عن العقد ما لم يوجد نص مخالف.",
            "explanation": "القواعد المشتركة للالتزامات",
            "concepts": ["القواعد المشتركة", "التطبيق by analogy", "الاستثناءات"],
            "examples": ["تطبيق أحكام العقد على المصادر الأخرى"],
            "exercises": ["ما القانون الذي يحكم الالتزامات الأخرى؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
# ==========================
# 📋 استكمال المواد الناقصة في الباب الثاني
# ==========================

def show_obligations_provisions_101_to_150():
    """عرض المواد 101-150: أحكام الالتزام - كاملة"""
    
    st.markdown("### 📋 الباب الثاني: أحكام الالتزام (المواد 101-150)")
    
    provisions_tabs = st.tabs([
        "👥 التضامن (101-115)",
        "🔄 الانقضاء (116-130)", 
        "⚡ القوة القاهرة (131-140)",
        "📊 تقدير التعويض (141-150)"
    ])
    
    with provisions_tabs[0]:
        show_solidarity_provisions_101_to_115()
    with provisions_tabs[1]:
        show_termination_provisions_116_to_130()
    with provisions_tabs[2]:
        show_force_majeure_131_to_140()
    with provisions_tabs[3]:
        show_compensation_calculation_141_to_150()

def show_solidarity_provisions_101_to_115():
    """المواد 101-115: التضامن بين الدائنين والمدينين - كاملة"""
    st.markdown("#### 👥 المواد 101-115: التضامن بين الدائنين والمدينين")
    
    articles = [
        {
            "number": "101",
            "text": "يكون الدائنون متضامنين إذا كان للالتزام عدة دائنين وكان لكل منهم الحق في المطالبة بالتنفيذ كاملاً.",
            "explanation": "التضامن بين الدائنين - مفهومه وأثاره",
            "concepts": ["التضامن بين الدائنين", "الالتزام المتضامن", "حق المطالبة الكاملة"],
            "examples": ["عدة دائنين لمدين واحد", "الشركاء في الدين"],
            "exercises": ["ما هو التضامن بين الدائنين؟"]
        },
        {
            "number": "102",
            "text": "يكون المدينون متضامنين إذا كان للالتزام عدة مدينين وكان الدائن له الحق في المطالبة بأي منهم بالتنفيذ كاملاً.",
            "explanation": "التضامن بين المدينين - مفهومه وأثاره",
            "concepts": ["التضامن بين المدينين", "المسؤولية المتضامنة", "خيار الدائن"],
            "examples": ["كفلاء متضامنين", "شركاء في الالتزام"],
            "exercises": ["ما هو التضامن بين المدينين؟"]
        },
        {
            "number": "103",
            "text": "الوفاء من أحد المدينين المتضامنين يبرئ باقي المدينين.",
            "explanation": "أثر الوفاء في التضامن بين المدينين",
            "concepts": ["أثر الوفاء", "إبراء المدينين", "التضامن"],
            "examples": ["سداد أحد الكفلاء", "دفع أحد الشركاء"],
            "exercises": ["ما أثر وفاء أحد المدينين المتضامنين؟"]
        },
        {
            "number": "104",
            "text": "للمدين المتضامن الذي وفى الالتزام الرجوع على المدينين الآخرين بنصيبهم.",
            "explanation": "حق الرجوع بين المدينين المتضامنين",
            "concepts": ["حق الرجوع", "النصيب", "التضامن الداخلي"],
            "examples": ["الرجوع على الشركاء", "مطالبة الكفلاء الآخرين"],
            "exercises": ["ما حق المدين الذي وفى الالتزام؟"]
        },
        {
            "number": "105",
            "text": "يسري التقادم بالنسبة لكل مدين على حدة.",
            "explanation": "استقلالية التقادم بين المدينين المتضامنين",
            "concepts": ["استقلالية التقادم", "كل مدين على حدة", "التقادم الشخصي"],
            "examples": ["انقضاء مدة التقادم لمدين", "بقاء الحق ضد مدين آخر"],
            "exercises": ["كيف يسري التقادم في التضامن؟"]
        },
        # المواد الناقصة 106-115
        {
            "number": "106",
            "text": "إذا أبرأ الدائن أحد المدينين المتضامنين فإن هذا الإبراء لا يؤثر في حق الرجوع.",
            "explanation": "استقلالية حق الرجوع عن الإبراء - الإبراء لا يسقط حق الرجوع بين المدينين",
            "concepts": ["الإبراء الجزئي", "استقلال حق الرجوع", "الحقوق الداخلية"],
            "examples": ["إبراء أحد الكفلاء مع بقاء حق الرجوع", "تنازل عن المطالبة بأحد المدينين"],
            "exercises": ["هل يؤثر إبراء أحد المدينين المتضامنين على حق الرجوع؟"]
        },
        {
            "number": "107",
            "text": "يسقط التضامن بين المدينين إذا أبرم الدائن اتفاقاً مع أحدهم يغير من طبيعة الالتزام.",
            "explanation": "سقوط التضامن بالتعديل الجوهري - عندما يغير الاتفاق طبيعة الالتزام",
            "concepts": ["سقوط التضامن", "التعديل الجوهري", "تغيير طبيعة الالتزام"],
            "examples": ["تغيير مبلغ الدين", "تعديل شروط السداد"],
            "exercises": ["متى يسقط التضامن بين المدينين؟"]
        },
        {
            "number": "108",
            "text": "لا يؤثر انقضاء الالتزام بالنسبة لأحد المدينين المتضامنين على التضامن بالنسبة للباقين.",
            "explanation": "استقلالية انقضاء الالتزام - انقضاء الالتزام لمدين لا يؤثر على الباقين",
            "concepts": ["استقلال الانقضاء", "الانقضاء الجزئي", "بقاء التضامن"],
            "examples": ["تقادم الدين ضد مدين", "إبراء مدين معين"],
            "exercises": ["هل يؤثر انقضاء الالتزام لمدين على التضامن؟"]
        },
        {
            "number": "109",
            "text": "يوزع الالتزام بين المدينين المتضامنين بالتساوي ما لم يتفق على خلاف ذلك.",
            "explanation": "التوزيع الداخلي للالتزام - قاعدة التوزيع المتساوي",
            "concepts": ["التوزيع الداخلي", "التساوي", "الاتفاق المخالف"],
            "examples": ["تساوي أنصبة الشركاء", "تفاوت الأنصبة بالاتفاق"],
            "exercises": ["كيف يوزع الالتزام بين المدينين المتضامنين؟"]
        },
        {
            "number": "110",
            "text": "إذا كان لأحد المدينين المتضامنين حق الرجوع على الآخرين فإنه يرجع عليهم بنصيب كل منهم.",
            "explanation": "مدى حق الرجوع - الرجوع حسب أنصبة المدينين",
            "concepts": ["مدى الرجوع", "النصيب", "التوزيع النسبي"],
            "examples": ["الرجوع بنسبة 50% لكل شريك", "الرجوع حسب رأس المال"],
            "exercises": ["كيف يتم الرجوع بين المدينين المتضامنين؟"]
        },
        {
            "number": "111",
            "text": "يكون الدائنون المتضامنون متساويين في الحق ما لم يتفق على خلاف ذلك.",
            "explanation": "المساواة بين الدائنين المتضامنين - قاعدة المساواة في الحقوق",
            "concepts": ["المساواة بين الدائنين", "التساوي في الحقوق", "الاتفاق المخالف"],
            "examples": ["تساوي الدائنين في المطالبة", "تفاوت الحقوق بالاتفاق"],
            "exercises": ["ما أساس العلاقة بين الدائنين المتضامنين؟"]
        },
        {
            "number": "112",
            "text": "إذا قبض أحد الدائنين المتضامنين الوفاء وجب عليه توزيعه على بقية الدائنين.",
            "explanation": "التزام الدائن المتضامن بالتوزيع - عند قبض الوفاء الكامل",
            "concepts": ["التزام التوزيع", "قبض الوفاء", "التوزيع العادل"],
            "examples": ["توزيع المبلغ على الشركاء", "تحويل الحصص للدائنين"],
            "exercises": ["ما التزام الدائن الذي يقبض الوفاء؟"]
        },
        {
            "number": "113",
            "text": "لا يجوز لأحد الدائنين المتضامنين التنازل عن حقه بما يضر بحقوق الباقين.",
            "explanation": "حدود التنازل - منع التنازل الضار بحقوق الدائنين الآخرين",
            "concepts": ["حدود التنازل", "منع الضرر", "الحقوق المتضامنة"],
            "examples": ["التنازل بسعر مخفض", "التنازل بشروط مجحفة"],
            "exercises": ["هل يجوز للدائن التنازل عن حقه بما يضر بالباقين؟"]
        },
        {
            "number": "114",
            "text": "يسقط التضامن بين الدائنين إذا تنازل الدائن عن حقه في التضامن.",
            "explanation": "سقوط التضامن بالتنازل - عندما يتنازل الدائن صراحة عن التضامن",
            "concepts": ["سقوط التضامن", "التنازل الصريح", "إنهاء التضامن"],
            "examples": ["اتفاق على إنهاء التضامن", "تنازل كتابي عن الحق المتضامن"],
            "exercises": ["كيف يسقط التضامن بين الدائنين؟"]
        },
        {
            "number": "115",
            "text": "تسري على التضامن بين الدائنين أحكام التضامن بين المدينين ما لم يوجد نص مخالف.",
            "explanation": "التشابه في الأحكام - تطبيق أحكام التضامن بين المدينين على الدائنين",
            "concepts": ["التشابه في الأحكام", "التطبيق by analogy", "الاستثناءات"],
            "examples": ["تطبيق حق الرجوع", "تطبيق قواعد الانقضاء"],
            "exercises": ["ما العلاقة بين التضامن بين الدائنين والتضامن بين المدينين؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_termination_provisions_116_to_130():
    """المواد 116-130: انقضاء الالتزام - كاملة"""
    st.markdown("#### 🔄 المواد 116-130: انقضاء الالتزام")
    
    articles = [
        {
            "number": "116",
            "text": "ينقضي الالتزام بالوفاء أو بما في حكمه.",
            "explanation": "طرق انقضاء الالتزام - الوفاء",
            "concepts": ["انقضاء الالتزام", "الوفاء", "طرق الانقضاء"],
            "examples": ["سداد الدين", "تنفيذ العقد"],
            "exercises": ["كيف ينقضي الالتزام؟"]
        },
        {
            "number": "117",
            "text": "ينقضي الالتزام بالإبراء.",
            "explanation": "انقضاء الالتزام بالإبراء الصريح أو الضمني",
            "concepts": ["الإبراء", "انقضاء الالتزام", "التنازل عن الحق"],
            "examples": ["تنازل الدائن", "إبراء المدين"],
            "exercises": ["ما أثر الإبراء على الالتزام؟"]
        },
        {
            "number": "118",
            "text": "ينقضي الالتزام بالمقاصة.",
            "explanation": "انقضاء الالتزام بالمقاصة بين دينين متقابلين",
            "concepts": ["المقاصة", "الدينان المتقابلان", "انقضاء الالتزام"],
            "examples": ["مدين ودائن في نفس الوقت", "ديون متقابلة"],
            "exercises": ["كيف تنقضي الالتزامات بالمقاصة؟"]
        },
        {
            "number": "119",
            "text": "ينقضي الالتزام بالالتقاء.",
            "explanation": "انقضاء الالتزام باجتماع صفتي الدائن والمدين في شخص واحد",
            "concepts": ["الالتقاء", "اجتماع الصفتين", "انقضاء الالتزام"],
            "examples": ["توريث المدين للدائن", "اندماج الشركتين"],
            "exercises": ["متى ينقضي الالتزام بالالتقاء؟"]
        },
        {
            "number": "120",
            "text": "ينقضي الالتزام بفسخ العقد.",
            "explanation": "انقضاء الالتزام بفسخ العقد المنشئ له",
            "concepts": ["الفسخ", "انقضاء الالتزام", "إلغاء العقد"],
            "examples": ["فسخ عقد البيع", "إلغاء عقد الإيجار"],
            "exercises": ["ما أثر الفسخ على الالتزام؟"]
        },
        # المواد الناقصة 121-130
        {
            "number": "121",
            "text": "ينقضي الالتزام بهلاك المحل إذا كان المحل معيناً بذاته.",
            "explanation": "انقضاء الالتزام بهلاك المحل المعين بذاته",
            "concepts": ["هلاك المحل", "المحل المعين بذاته", "انقضاء الالتزام"],
            "examples": ["هلاك السلعة المبيعة", "تلف العقار المؤجر"],
            "exercises": ["متى ينقضي الالتزام بهلاك المحل؟"]
        },
        {
            "number": "122",
            "text": "إذا كان الهلاك جزئياً انقضى الالتزام بالنسبة للجزء الهالك.",
            "explanation": "الهلاك الجزئي وأثره - انقضاء الالتزام جزئياً",
            "concepts": ["الهلاك الجزئي", "الانقضاء الجزئي", "الجزء الهالك"],
            "examples": ["تلف جزء من البضاعة", "هلاك جزء من العقار"],
            "exercises": ["ما أثر الهلاك الجزئي للمحل؟"]
        },
        {
            "number": "123",
            "text": "ينقضي الالتزام بتحقق الشرط الفاسخ إذا اتفق على ذلك.",
            "explanation": "انقضاء الالتزام بتحقق الشرط الفاسخ المتفق عليه",
            "concepts": ["الشرط الفاسخ", "تحقق الشرط", "انقضاء الالتزام"],
            "examples": ["شرط فاسخ في العقد", "تحقق الشرط المنهي"],
            "exercises": ["كيف ينقضي الالتزام بالشرط الفاسخ؟"]
        },
        {
            "number": "124",
            "text": "ينقضي الالتزام بالإدانة إذا حكم على المدين بأداء ما في ذمته.",
            "explanation": "انقضاء الالتزام الأصلي بالإدانة القضائية",
            "concepts": ["الإدانة القضائية", "انقضاء الالتزام الأصلي", "الحكم القضائي"],
            "examples": ["حكم بدفع الدين", "قرار قضائي بالتعويض"],
            "exercises": ["ما أثر الإدانة القضائية على الالتزام الأصلي؟"]
        },
        {
            "number": "125",
            "text": "ينقضي الالتزام بالتقادم المسقط.",
            "explanation": "انقضاء الالتزام بانقضاء مدة التقادم المقررة قانوناً",
            "concepts": ["التقادم المسقط", "انقضاء المدة", "سقوط الحق"],
            "examples": ["انقضاء 15 سنة على الدين", "تقادم الحق في المطالبة"],
            "exercises": ["كيف ينقضي الالتزام بالتقادم؟"]
        },
        {
            "number": "126",
            "text": "إذا انقضى الالتزام سقطت كل التبعات الملحقة به.",
            "explanation": "سقوط التبعات - انقضاء الالتزام يؤدي لسقوط كل ما يتبعه",
            "concepts": ["سقوط التبعات", "الالتزامات الملحقة", "الضمانات", "الكفالات"],
            "examples": ["سقوط الكفالة بانقضاء الدين", "انتهاء الرهن بسقوط الالتزام"],
            "exercises": ["ما مصير التبعات عند انقضاء الالتزام الأصلي؟"]
        },
        {
            "number": "127",
            "text": "لا ينقضي الالتزام بوفاة المدين إلا إذا كان مرتبطاً بشخصه.",
            "explanation": "استمرار الالتزام بعد الوفاة - إلا إذا كان التزاماً شخصياً محضاً",
            "concepts": ["وفاة المدين", "الالتزامات الشخصية", "الاستمرارية", "الورثة"],
            "examples": ["دين مالي ينتقل للورثة", "التزام شخصي كالرسم ينقضي بالوفاة"],
            "exercises": ["هل تنقضي الالتزامات بوفاة المدين؟"]
        },
        {
            "number": "128",
            "text": "ينتقل الالتزام إلى ورثة المدين ما لم يكن مرتبطاً بشخصه.",
            "explanation": "انتقال الالتزام للورثة - في الالتزامات غير الشخصية",
            "concepts": ["انتقال الالتزام", "الورثة", "المسؤولية التركة", "الالتزامات المالية"],
            "examples": ["ديون على التركة", "التزامات تعاقدية تنتقل للورثة"],
            "exercises": ["من يتحمل الالتزامات بعد وفاة المدين؟"]
        },
        {
            "number": "129",
            "text": "إذا تعدد الورثة توزع الالتزامات عليهم بنسبة أنصبتهم في التركة.",
            "explanation": "توزيع الالتزامات على الورثة - حسب أنصبتهم في الإرث",
            "concepts": ["توزيع الالتزامات", "أنصبة الورثة", "المسؤولية النسبية"],
            "examples": ["توزيع الديون على الورثة", "مسؤولية كل وارث بنسبة حصته"],
            "exercises": ["كيف توزع الالتزامات على الورثة؟"]
        },
        {
            "number": "130",
            "text": "تسري على انقضاء الالتزام الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق القواعد العامة على انقضاء الالتزام",
            "concepts": ["الأحكام العامة", "القواعد الأساسية", "النصوص الخاصة"],
            "examples": ["تطبيق مبدأ العقد شريعة المتعاقدين", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم انقضاء الالتزامات؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_force_majeure_131_to_140():
    """المواد 131-140: القوة القاهرة - كاملة"""
    st.markdown("#### ⚡ المواد 131-140: القوة القاهرة")
    
    articles = [
        {
            "number": "131",
            "text": "القوة القاهرة هي every event outside the control of the debtor which could not have been reasonably foreseen.",
            "explanation": "تعريف القوة القاهرة وشروطها",
            "concepts": ["القوة القاهرة", "الحدث الخارجي", "عدم التوقع", "عدم التجنب"],
            "examples": ["الزلازل", "الحروب", "القرارات الحكومية"],
            "exercises": ["ما هي القوة القاهرة؟"]
        },
        {
            "number": "132",
            "text": "يسقط الالتزام إذا أصبح التنفيذ مستحيلاً due to force majeure.",
            "explanation": "أثر القوة القاهرة على الالتزام - سقوط الالتزام",
            "concepts": ["استحالة التنفيذ", "سقوط الالتزام", "أثر القوة القاهرة"],
            "examples": ["هلاك المبيع", "تدمير محل العقد"],
            "exercises": ["ما أثر القوة القاهرة على الالتزام؟"]
        },
        {
            "number": "133",
            "text": "إذا كانت الاستحالة جزئية سقط الالتزام بالنسبة للجزء المستحيل.",
            "explanation": "الاستحالة الجزئية وأثرها",
            "concepts": ["الاستحالة الجزئية", "السقوط الجزئي", "البقاء الجزئي"],
            "examples": ["تلف جزء من المبيع", "استحالة جزء من العمل"],
            "exercises": ["ما حكم الاستحالة الجزئية؟"]
        },
        {
            "number": "134",
            "text": "لا يسأل المدين عن الضرر الناشئ عن القوة القاهرة.",
            "explanation": "انتفاء المسؤولية في حالات القوة القاهرة",
            "concepts": ["انتفاء المسؤولية", "عدم التعويض", "القوة القاهرة"],
            "examples": ["ضرر بسبب زلزال", "خسارة due to حرب"],
            "exercises": ["هل يسأل المدين عن القوة القاهرة؟"]
        },
        {
            "number": "135",
            "text": "إذا سهلت خطأ سابق من المدين حدوث القوة القاهرة فإنه يبقى مسؤولاً.",
            "explanation": "استثناء - تداخل الخطأ مع القوة القاهرة",
            "concepts": ["الخطأ السابق", "التداخل", "بقاء المسؤولية"],
            "examples": ["تخزين غير مناسب سهل التلف", "إهمال سابق"],
            "exercises": ["متى تبقى المسؤولية مع القوة القاهرة؟"]
        },
        # المواد الناقصة 136-140
        {
            "number": "136",
            "text": "تعتبر القوة القاهرة سبباً لإبراء ذمة المدين من الالتزام.",
            "explanation": "الإبراء بالقوة القاهرة - انقضاء الالتزام بسبب استحالة التنفيذ",
            "concepts": ["إبراء الذمة", "سبب الإبراء", "انقضاء الالتزام"],
            "examples": ["إبراء من الالتزام بالتسليم", "انقضاء الالتزام بالعمل"],
            "exercises": ["ما أثر القوة القاهرة على ذمة المدين؟"]
        },
        {
            "number": "137",
            "text": "إذا كانت القوة القاهرة مؤقتة فإن الالتزام يعلق إلى أن تزول.",
            "explanation": "تأثير القوة القاهرة المؤقتة - تعليق الالتزام لا انقضاؤه",
            "concepts": ["القوة القاهرة المؤقتة", "التعليق", "الاستئناف"],
            "examples": ["إغلاق مؤقت due to وباء", "توقف العمل due to عاصفة"],
            "exercises": ["ما حكم القوة القاهرة المؤقتة؟"]
        },
        {
            "number": "138",
            "text": "لا تعتبر الصعوبات المالية قوة قاهرة إلا إذا كانت استثنائية وغير متوقعة.",
            "explanation": "استثناء الصعوبات المالية - لا تعتبر قوة قاهرة إلا في حالات نادرة",
            "concepts": ["الصعوبات المالية", "الاستثنائية", "عدم التوقع", "الظروف الطارئة"],
            "examples": ["أزمة مالية عالمية", "انهيار اقتصادي مفاجئ"],
            "exercises": ["هل تعتبر الصعوبات المالية قوة قاهرة؟"]
        },
        {
            "number": "139",
            "text": "يقع عبء إثبات القوة القاهرة على المدين.",
            "explanation": "إثبات القوة القاهرة - المسؤولية على المدين",
            "concepts": ["عبء الإثبات", "إثبات القوة القاهرة", "مسؤولية المدين"],
            "examples": ["إثبات حدوث الزلزال", "إثبات القرار الحكومي"],
            "exercises": ["من يتحمل عبء إثبات القوة القاهرة؟"]
        },
        {
            "number": "140",
            "text": "تسري على القوة القاهرة أحكام نظرية الظروف الطارئة إذا انطبقت.",
            "explanation": "العلاقة مع الظروف الطارئة - تطبيق نظرية الظروف الطارئة عند الاقتضاء",
            "concepts": ["الظروف الطارئة", "نظرية الظروف", "التطبيق", "العلاقة"],
            "examples": ["تطبيق نظرية الظروف الطارئة مع القوة القاهرة"],
            "exercises": ["ما العلاقة بين القوة القاهرة والظروف الطارئة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_compensation_calculation_141_to_150():
    """المواد 141-150: تقدير التعويض - كاملة"""
    st.markdown("#### 📊 المواد 141-150: تقدير التعويض")
    
    articles = [
        {
            "number": "141",
            "text": "يقدر القاضي التعويض بما يراه مناسباً للضرر.",
            "explanation": "سلطة القاضي التقديرية في تحديد التعويض",
            "concepts": ["التعويض", "السلطة التقديرية", "تحديد التعويض"],
            "examples": ["تقدير الأضرار", "تعويض الأدبي"],
            "exercises": ["من يحدد مقدار التعويض؟"]
        },
        {
            "number": "142",
            "text": "يشمل التعويض الضرر المباشر فقط.",
            "explanation": "مدى التعويض - الضرر المباشر",
            "concepts": ["الضرر المباشر", "مدى التعويض", "الاستبعاد غير المباشر"],
            "examples": ["الخسارة المباشرة", "استبعاد الخسارة غير المباشرة"],
            "exercises": ["ما مدى التعويض؟"]
        },
        {
            "number": "143",
            "text": "يمكن للقاضي أن يقلل التعويض إذا كان الضرر ناشئاً عن خطأ جسيم من المضرور.",
            "explanation": "تخفيض التعويض لخطأ المضرور",
            "concepts": ["تخفيض التعويض", "خطأ المضرور", "الخطأ الجسيم"],
            "examples": ["إهمال المضرور", "مساهمة في الضرر"],
            "exercises": ["متى يخفض القاضي التعويض؟"]
        },
        {
            "number": "144",
            "text": "يجب أن يكون التعويض متناسباً مع الضرر.",
            "explanation": "مبدأ تناسب التعويض مع الضرر",
            "concepts": ["التناسب", "التعويض المناسب", "الضرر"],
            "examples": ["تعويض مناسب للخسارة", "عدم المبالغة"],
            "exercises": ["ما علاقة التعويض بالضرر؟"]
        },
        {
            "number": "145",
            "text": "يمكن للقاضي أن يحكم بالتعويض التقديري إذا تعذر إثبات مقدار الضرر بدقة.",
            "explanation": "التعويض التقديري في حالات عدم الدقة",
            "concepts": ["التعويض التقديري", "عدم الدقة", "سلطة القاضي"],
            "examples": ["ضرر أدبي", "خسارة future محتملة"],
            "exercises": ["متى يحكم بالتعويض التقديري؟"]
        },
        # المواد الناقصة 146-150
        {
            "number": "146",
            "text": "يشمل التعويض الفوائد القانونية من تاريخ المطالبة.",
            "explanation": "شمول التعويض للفوائد - إضافة الفوائد من تاريخ المطالبة",
            "concepts": ["الفوائد القانونية", "تاريخ المطالبة", "الإلحاق"],
            "examples": ["فوائد على مبلغ التعويض", "إضافة الفوائد من تاريخ الدعوى"],
            "exercises": ["هل يشمل التعويض الفوائد؟"]
        },
        {
            "number": "147",
            "text": "إذا كان التعويض عن تأخير التنفيذ فيشمل الفوائد من تاريخ حلول الالتزام.",
            "explanation": "فوائد التأخير - من تاريخ الاستحقاق الأصلي",
            "concepts": ["فوائد التأخير", "تاريخ الاستحقاق", "التأخير في التنفيذ"],
            "examples": ["فوائد على دين متأخر", "تعويض عن تأخير التسليم"],
            "exercises": ["من أي تاريخ تحسب فوائد التأخير؟"]
        },
        {
            "number": "148",
            "text": "يقدر التعويض الأدبي حسب ظروف كل حالة ومركز المضرور.",
            "explanation": "تحديد التعويض الأدبي - حسب الظروف الشخصية والموضوعية",
            "concepts": ["التعويض الأدبي", "الظروف الشخصية", "مركز المضرور", "التقدير"],
            "examples": ["تعويض عن الألم المعنوي", "تعويض عن الضرر النفسي"],
            "exercises": ["كيف يقدر التعويض الأدبي؟"]
        },
        {
            "number": "149",
            "text": "يمكن للقاضي أن يحكم بتعويض دوري إذا اقتضت طبيعة الضرر ذلك.",
            "explanation": "التعويض الدوري - عندما يكون الضرر مستمراً أو متجدداً",
            "concepts": ["التعويض الدوري", "الضرر المستمر", "الدفعات المنتظمة"],
            "examples": ["تعويض شهري عن عجز دائم", "مصاريف علاج مستمرة"],
            "exercises": ["متى يحكم بالتعويض الدوري؟"]
        },
        {
            "number": "150",
            "text": "يسري على التعويض أحكام الالتزامات النقدية.",
            "explanation": "طبيعة التعويض - تطبيق أحكام الالتزامات النقدية على التعويض",
            "concepts": ["الالتزامات النقدية", "التطبيق", "أحمال التعويض"],
            "examples": ["تطبيق أحكام وفاء النقود", "تطبيق قواعد التقادم"],
            "exercises": ["ما القانون الذي يحكم التعويض؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")
# ==========================
# ⚖️ الباب 3: تنفيذ الالتزام (151-200) - كامل
# ==========================

def show_obligations_execution_151_to_200():
    """عرض المواد 151-200: تنفيذ الالتزام بشكل كامل"""
    
    st.markdown("### ⚖️ الباب الثالث: تنفيذ الالتزام (المواد 151-200)")
    
    execution_tabs = st.tabs([
        "✅ الوفاء (151-170)",
        "🛡️ الحق في الامتناع (171-180)",
        "⚔️ الدفوع (181-190)", 
        "📋 جزاءات عدم التنفيذ (191-200)"
    ])
    
    with execution_tabs[0]:
        show_fulfillment_151_to_170()
    with execution_tabs[1]:
        show_right_to_refuse_171_to_180()
    with execution_tabs[2]:
        show_defenses_181_to_190()
    with execution_tabs[3]:
        show_non_execution_sanctions_191_to_200()

def show_fulfillment_151_to_170():
    """المواد 151-170: الوفاء - كاملة"""
    st.markdown("#### ✅ المواد 151-170: الوفاء")
    
    articles = [
        {
            "number": "151",
            "text": "الوفاء هو التنفيذ الاختياري للالتزام.",
            "explanation": "تعريف الوفاء وطبيعته - التنفيذ الطوعي للالتزام",
            "concepts": ["الوفاء", "التنفيذ الاختياري", "إبراء الذمة", "الوفاء الطوعي"],
            "examples": ["سداد الدين طواعية", "تسليم المبيع برضى"],
            "exercises": ["ما هو الوفاء؟ وما الفرق بينه وبين التنفيذ الجبري؟"]
        },
        {
            "number": "152",
            "text": "يجب أن يكون الوفاء لكامل الالتزام.",
            "explanation": "مبدأ كمال الوفاء - عدم قبول الوفاء الجزئي إلا بموافقة الدائن",
            "concepts": ["كمال الوفاء", "الوفاء الكامل", "رفض الوفاء الجزئي", "موافقة الدائن"],
            "examples": ["سداد كامل المبلغ", "تسليم جميع البضاعة المتفق عليها"],
            "exercises": ["هل يجوز للمدين الوفاء الجزئي دون موافقة الدائن؟"]
        },
        {
            "number": "153",
            "text": "يجب أن يكون الوفاء للدائن أو لمن يمثله.",
            "explanation": "شخص الذي يتم الوفاء له - الدائن الأصلي أو ممثله القانوني",
            "concepts": ["الدائن الأصلي", "الممثل القانوني", "الوكيل", "الوصي"],
            "examples": ["الوفاء للدائن شخصياً", "الوفاء للوكيل المفوض", "الوفاء للوصي على القاصر"],
            "exercises": ["لمن يجب أن يتم الوفاء؟ وماذا لو تم الوفاء لغير الدائن؟"]
        },
        {
            "number": "154",
            "text": "يجب أن يكون الوفاء في المكان المتفق عليه أو في محل إقامة المدين.",
            "explanation": "مكان الوفاء - الأولوية للاتفاق ثم محل إقامة المدين",
            "concepts": ["مكان الوفاء", "الاتفاق المسبق", "محل إقامة المدين", "القاعدة المكملة"],
            "examples": ["التسليم في المتجر المتفق عليه", "الدفع في domicilio المدين"],
            "exercises": ["كيف يتم تحديد مكان الوفاء عند عدم الاتفاق؟"]
        },
        {
            "number": "155",
            "text": "يجب أن يكون الوفاء في الوقت المتفق عليه أو فور المطالبة.",
            "explanation": "زمان الوفاء - الأولوية للاتفاق ثم الفورية عند المطالبة",
            "concepts": ["زمان الوفاء", "الاتفاق على الأجل", "الوفاء الفوري", "المطالبة"],
            "examples": ["الدفع نهاية الشهر", "التسليم فور الطلب", "الوفاء عند حلول الأجل"],
            "exercises": ["متى يجب الوفاء عند عدم تحديد وقت في العقد؟"]
        },
        {
            "number": "156",
            "text": "إذا كان الالتزام لأجل فإنه لا يجوز المطالبة به قبل حلول الأجل.",
            "explanation": "حماية الأجل - عدم جواز المطالبة قبل الاستحقاق",
            "concepts": ["الالتزام المؤجل", "حلول الأجل", "الحماية الزمنية", "الاستحقاق"],
            "examples": ["دين مؤجل لستة أشهر", "تسليم بعد شهر من العقد"],
            "exercises": ["هل يمكن للدائن المطالبة بالوفاء قبل حلول الأجل؟"]
        },
        {
            "number": "157",
            "text": "إذا تعين وقت الوفاء لمصلحة المدين جاز له التنفيذ قبل حلوله.",
            "explanation": "التنفيذ الاختياري المبكر - عندما يكون الأجل لمصلحة المدين",
            "concepts": ["التنفيذ المبكر", "مصلحة المدين", "الاختيار", "التقديم"],
            "examples": ["سداد الدين قبل موعده", "تسليم البضاعة مبكراً"],
            "exercises": ["متى يجوز للمدين التنفيذ قبل حلول الأجل؟"]
        },
        {
            "number": "158",
            "text": "إذا تعين وقت الوفاء لمصلحة الدائن لم يجز للمدين التنفيذ قبل حلوله.",
            "explanation": "منع التنفيذ المبكر - عندما يكون الأجل لمصلحة الدائن",
            "concepts": ["منع التنفيذ المبكر", "مصلحة الدائن", "الحق في الأجل", "رفض التسليم المبكر"],
            "examples": ["تأجير لسنة كاملة", "تسليم في وقت محدد لمصلحة المشتري"],
            "exercises": ["متى لا يجوز للمدين التنفيذ قبل حلول الأجل؟"]
        },
        {
            "number": "159",
            "text": "يجب أن يكون الوفاء بنفس الشيء المتفق عليه.",
            "explanation": "مبدأ عينية الوفاء - التنفيذ بنفس المحل المتفق عليه",
            "concepts": ["عينية الوفاء", "نفس المحل", "عدم التبديل", "الالتزام العيني"],
            "examples": ["تسليم السلعة المحددة", "تنفيذ العمل المتفق عليه"],
            "exercises": ["هل يجوز للمدين الوفاء بشيء غير المتفق عليه؟"]
        },
        {
            "number": "160",
            "text": "إذا تعذر الوفاء بنفس الشيء جاز التعويض.",
            "explanation": "الانتقال للتعويض عند استحالة التنفيذ العيني",
            "concepts": ["استحالة التنفيذ", "الانتقال للتعويض", "البديل النقدي", "الهلاك"],
            "examples": ["هلاك المبيع", "تلف السلعة قبل التسليم"],
            "exercises": ["ماذا يحدث عند تعذر الوفاء بنفس الشيء المتفق عليه؟"]
        },
        {
            "number": "161",
            "text": "يكون الوفاء بصحة إذا كان الالتزام مرتبطاً بصحة شيء معين.",
            "explanation": "الوفاء بصحة - في الالتزامات المرتبطة بصحة شيء معين",
            "concepts": ["الوفاء بصحة", "الالتزام بتحقيق نتيجة", "ضمان الصحة", "الالتزام ببذل عناية"],
            "examples": ["الطبيب يلتزم ببذل العناية", "المقاول يلتزم بتسليم مبنى صالح"],
            "exercises": ["ما الفرق بين الالتزام ببذل عناية والالتزام بتحقيق نتيجة؟"]
        },
        {
            "number": "162",
            "text": "يجب على المدين أن يبذل عناية الرجل المعتاد في تنفيذ التزامه.",
            "explanation": "معيار العناية - بذل عناية الشخص المعتاد في التنفيذ",
            "concepts": ["بذل العناية", "الرجل المعتاد", "معيار العناية", "الإهمال"],
            "examples": ["التاجر يلتزم بالعناية في تخزين البضائع", "الناقل يلتزم بالعناية في النقل"],
            "exercises": ["ما معيار العناية المطلوب من المدين؟"]
        },
        {
            "number": "163",
            "text": "إذا كان الالتزام مرتبطاً بمهنة معينة وجب بذل عناية الشخص المهني.",
            "explanation": "معيار العناية المهنية - عند ارتباط الالتزام بمهنة متخصصة",
            "concepts": ["العناية المهنية", "الشخص المتخصص", "المعيار المهني", "المهنة"],
            "examples": ["الطبيب يلتزم بالعناية الطبية", "المهندس يلتزم بالعناية الهندسية"],
            "exercises": ["ما الفرق بين عناية الرجل المعتاد والعناية المهنية؟"]
        },
        {
            "number": "164",
            "text": "يسأل المدين عن خطأه وعن خطأ من يستخدمهم في التنفيذ.",
            "explanation": "مسؤولية المدين عن أخطائه وأخطاء تابعيه",
            "concepts": ["المسؤولية الشخصية", "مسؤولية التابعين", "خطأ الموظفين", "خطأ العمال"],
            "examples": ["المقاول يسأل عن خطأ عماله", "التاجر يسأل عن خطأ موظفيه"],
            "exercises": ["هل يسأل المدين عن أخطاء من يستخدمهم في التنفيذ؟"]
        },
        {
            "number": "165",
            "text": "لا يسأل المدين عن الحوادث المفاجئة التي لا يمكن توقعه.",
            "explanation": "انتفاء المسؤولية عن الحوادث المفاجئة غير المتوقعة",
            "concepts": ["الحوادث المفاجئة", "عدم التوقع", "انتفاء المسؤولية", "القوة القاهرة"],
            "examples": ["كارثة طبيعية", "حادث مفاجئ غير متوقع"],
            "exercises": ["متى تنتفي مسؤولية المدين؟"]
        },
        {
            "number": "166",
            "text": "يجب على المدين تنفيذ الالتزام بحسن نية.",
            "explanation": "مبدأ حسن النية في التنفيذ - الالتزام بالأخلاقيات في التنفيذ",
            "concepts": ["حسن النية", "الأخلاقيات", "النية الحسنة", "التنفيذ الأمين"],
            "examples": ["التنفيذ بشفافية", "عدم الغش في التنفيذ", "الابتعاد عن الممارسات الخادعة"],
            "exercises": ["ما معنى تنفيذ الالتزام بحسن نية؟"]
        },
        {
            "number": "167",
            "text": "إذا قدم المدين وفاءً غير ما هو مستحق فله استرداده.",
            "explanation": "حق الاسترداد - عند الوفاء بغير المستحق",
            "concepts": ["الوفاء بغير المستحق", "حق الاسترداد", "الاسترداد", "الإثراء بلا سبب"],
            "examples": ["دفع مبلغ زائد", "تسليم سلعة غير مطلوبة"],
            "exercises": ["ما حق المدين إذا وفى بغير المستحق؟"]
        },
        {
            "number": "168",
            "text": "يسقط حق الاسترداد إذا كان الوفاء عن طيب خاطر مع العلم بعدم الالتزام.",
            "explanation": "سقوط حق الاسترداد - في حالة الوفاء الاختياري مع العلم",
            "concepts": ["سقوط الحق", "الوفاء الاختياري", "طيب الخاطر", "العلم بعدم الالتزام"],
            "examples": ["هبة مقصودة", "تنازل مع العلم"],
            "exercises": ["متى يسقط حق المدين في استرداد ما وفاه؟"]
        },
        {
            "number": "169",
            "text": "يكون إيصال القبض دليلاً على الوفاء.",
            "explanation": "قيمة إيصال القبض كدليل على حصول الوفاء",
            "concepts": ["إيصال القبض", "دليل الوفاء", "الإثبات", "القرينة"],
            "examples": ["إيصال استلام نقدي", "إشعار التسليم", "توقيع الاستلام"],
            "exercises": ["ما القيمة القانونية لإيصال القبض؟"]
        },
        {
            "number": "170",
            "text": "إذا فقد المدين إيصال القبض جاز له إثبات الوفاء بطرق الإثبات الأخرى.",
            "explanation": "إثبات الوفاء بطرق أخرى عند فقدان إيصال القبض",
            "concepts": ["فقدان الإيصال", "طرق الإثبات", "البينة", "الإقرار"],
            "examples": ["شهادة الشهود", "الإقرار القضائي", "المستندات الأخرى"],
            "exercises": ["كيف يثبت المدين الوفاء إذا فقد الإيصال؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_right_to_refuse_171_to_180():
    """المواد 171-180: الحق في الامتناع عن التنفيذ"""
    st.markdown("#### 🛡️ المواد 171-180: الحق في الامتناع عن التنفيذ")
    
    articles = [
        {
            "number": "171",
            "text": "لل مدين الحق في الامتناع عن التنفيذ إذا لم يقدم الدائن التنفيذ المقابل.",
            "explanation": "حق الامتناع في العقود الملزمة للجانبين - نظرية عدم التنفيذ",
            "concepts": ["حق الامتناع", "التنفيذ المقابل", "العقود الملزمة للجانبين", "الالتزامات المتقابلة"],
            "examples": ["البائع يمتنع عن التسليم إذا لم يستلم الثمن", "المقاول يمتنع عن العمل إذا لم يستلم الدفعة"],
            "exercises": ["متى يجوز للمدين الامتناع عن تنفيذ التزامه؟"]
        },
        {
            "number": "172",
            "text": "لا يجوز الامتناع إذا كان الالتزام سابقاً على الالتزام المقابل.",
            "explanation": "استثناء - عندما يكون الالتزام سابقاً زمنياً على الالتزام المقابل",
            "concepts": ["الأسبقية الزمنية", "الالتزام السابق", "عدم جواز الامتناع", "التسلسل الزمني"],
            "examples": ["التزام سابق بالدفع", "التزام لاحق بالتسليم"],
            "exercises": ["هل يجوز الامتناع إذا كان الالتزام سابقاً على الالتزام المقابل؟"]
        },
        {
            "number": "173",
            "text": "إذا كان الالتزام المقابل مستحقاً ولكن لم يتم التنفيذ جاز الامتناع.",
            "explanation": "شرط الاستحقاق - جواز الامتناع عندما يكون الالتزام المقابل مستحقاً وغير منفذ",
            "concepts": ["الاستحقاق", "عدم التنفيذ", "الامتناع المشروع", "التنفيذ المتزامن"],
            "examples": ["الثمن مستحق ولم يدفع", "العمل منجز ولم يدفع المقابل"],
            "exercises": ["ما شرط جواز الامتناع عن التنفيذ؟"]
        },
        {
            "number": "174",
            "text": "لا يجوز الامتناع إذا كان التنفيذ المقابل مضموناً بضمان كاف.",
            "explanation": "استثناء - عندما يكون التنفيذ المقابل مضموناً بضمانات كافية",
            "concepts": ["الضمان الكافي", "كفالة", "رهن", "انتفاء الخطر"],
            "examples": ["وجود كفيل ملائم", "رهن عقاري كاف", "ضمان بنكي"],
            "exercises": ["متى لا يجوز الامتناع عن التنفيذ؟"]
        },
        {
            "number": "175",
            "text": "إذا كان الامتناع مشروعاً فلا يكون المدين مسؤولاً عن التأخير.",
            "explanation": "انتفاء المسؤولية عن التأخير في حالة الامتناع المشروع",
            "concepts": ["انتفاء المسؤولية", "التأخير", "الامتناع المشروع", "السبب المشروع"],
            "examples": ["تأخير التسليم بسبب عدم دفع الثمن", "تأخير العمل بسبب عدم سداد المستحقات"],
            "exercises": ["هل يسأل المدين عن التأخير الناتج عن امتناع مشروع؟"]
        },
        {
            "number": "176",
            "text": "يمتد حق الامتناع إلى ما هو necessary لحماية حق المدين.",
            "explanation": "مدى حق الامتناع - يشمل ما هو ضروري لحماية حقوق المدين",
            "concepts": ["مدى الامتناع", "الضرورة", "الحماية", "التناسب"],
            "examples": ["الامتناع الجزئي يتناسب مع عدم التنفيذ الجزئي", "الامتناع الكلي مع عدم التنفيذ الكلي"],
            "exercises": ["ما مدى حق المدين في الامتناع؟"]
        },
        {
            "number": "177",
            "text": "إذا زال سبب الامتناع وجب على المدين التنفيذ.",
            "explanation": "زوال حق الامتناع - الالتزام بالتنفيذ عند زوال المانع",
            "concepts": ["زوال السبب", "انتهاء الامتناع", "وجوب التنفيذ", "الاستئناف"],
            "examples": ["بعد دفع الثمن يجب التسليم", "بعد تقديم الضمان يجب تنفيذ العمل"],
            "exercises": ["متى ينتهي حق المدين في الامتناع؟"]
        },
        {
            "number": "178",
            "text": "لا يجوز للدائن إجبار المدين على التنفيذ إذا كان لل مدين حق الامتناع.",
            "explanation": "منع الإجبار على التنفيذ في حالة حق الامتناع",
            "concepts": ["منع الإجبار", "الحق في الامتناع", "الدفع بعدم التنفيذ", "الدفع بعدم التقابل"],
            "examples": ["لا يمكن إجبار البائع على التسليم بدون الثمن", "لا يمكن إجبار المقاول على العمل بدون الدفعة"],
            "exercises": ["هل يمكن إجبار المدين على التنفيذ مع وجود حق امتناع؟"]
        },
        {
            "number": "179",
            "text": "إذا امتنع المدين تنفيذاً لحقه فلا يعتبر متأخراً.",
            "explanation": "عدم اعتبار المدين متأخراً في حالة الامتناع المشروع",
            "concepts": ["انتفاء التأخير", "الامتناع المشروع", "عدم التأخير", "السبب المشروع"],
            "examples": ["التأخير في التسليم بسبب عدم الدفع", "التأخير في التنفيذ بسبب عدم توفير المستلزمات"],
            "exercises": ["هل يعتبر المدين متأخراً إذا امتنع تنفيذاً لحقه؟"]
        },
        {
            "number": "180",
            "text": "يسقط حق الامتناع إذا تنازل عنه المدين صراحة أو ضمناً.",
            "explanation": "سقوط حق الامتناع - بالتنازل الصريح أو الضمني",
            "concepts": ["سقوط الحق", "التنازل الصريح", "التنازل الضمني", "السكوت"],
            "examples": ["اتفاق صريح على التنفيذ رغم عدم التنفيذ المقابل", "تنفيذ فعلي مع سكوت عن المطالبة بالمقابل"],
            "exercises": ["كيف يسقط حق المدين في الامتناع؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_defenses_181_to_190():
    """المواد 181-190: الدفوع"""
    st.markdown("#### ⚔️ المواد 181-190: الدفوع")
    
    articles = [
        {
            "number": "181",
            "text": "للمدين أن يدفع بعدم التنفيذ إذا لم ينفذ الدائن التزامه المقابل.",
            "explanation": "دفع بعدم التنفيذ - كدفع يمنع المطالبة بالتنفيذ",
            "concepts": ["دفع بعدم التنفيذ", "الدفوع", "الالتزامات المتقابلة", "الدفع بعدم التقابل"],
            "examples": ["البائع يدفع بعدم تسلم الثمن", "المقاول يدفع بعدم سداد المستحقات"],
            "exercises": ["ما هو دفع بعدم التنفيذ؟"]
        },
        {
            "number": "182",
            "text": "للمدين أن يدفع بالتقادم إذا انقضت المدة المقررة قانوناً.",
            "explanation": "دفع بالتقادم - سقوط الحق بانقضاء المدة القانونية",
            "concepts": ["دفع بالتقادم", "التقادم المسقط", "انقضاء المدة", "سقوط الحق"],
            "examples": ["انقضاء 15 سنة على الدين", "انقضاء مدة التقادم القصيرة"],
            "exercises": ["ما هو الدفع بالتقادم؟"]
        },
        {
            "number": "183",
            "text": "للمدين أن يدفع بالإبراء إذا تنازل الدائن عن حقه.",
            "explanation": "دفع بالإبراء - عندما يتنازل الدائن عن حقه صراحة أو ضمناً",
            "concepts": ["دفع بالإبراء", "الإبراء", "التنازل عن الحق", "الإسقاط"],
            "examples": ["إبراء صريح", "تنازل ضمني من القرائن"],
            "exercises": ["ما هو الدفع بالإبراء؟"]
        },
        {
            "number": "184",
            "text": "للمدين أن يدفع بالمقاصة إذا كان له على الدائن دين مقابل.",
            "explanation": "دفع بالمقاصة - انقضاء الدينين المتقابلين",
            "concepts": ["دفع بالمقاصة", "المقاصة", "الدينان المتقابلان", "الانقضاء"],
            "examples": ["مدين ودائن في نفس الوقت", "ديون متبادلة بين الطرفين"],
            "exercises": ["ما هو الدفع بالمقاصة؟"]
        },
        {
            "number": "185",
            "text": "للمدين أن يدفع بعدم نفاذ العقد إذا كان العقد غير نافذ في حقه.",
            "explanation": "دفع بعدم نفاذ العقد - عندما يكون العقد غير نافذ قانوناً",
            "concepts": ["دفع بعدم النفاذ", "عدم النفاذ", "العقد غير النافذ", "الرجوع عن الإيجاب"],
            "examples": ["عقد وقع عليه غلط", "عقد تم تحت إكراه", "عقد وقع من قاصر"],
            "exercises": ["ما هو الدفع بعدم نفاذ العقد؟"]
        },
        {
            "number": "186",
            "text": "للمدين أن يدفع بالبطلان إذا كان العقد باطلاً.",
            "explanation": "دفع بالبطلان - عندما يكون العقد باطلاً لعدم توفر الأركان",
            "concepts": ["دفع بالبطلان", "البطلان", "انعدام العقد", "عدم المشروعية"],
            "examples": ["عقد مخالف للنظام العام", "عقد على محل غير مشروع"],
            "exercises": ["ما هو الدفع بالبطلان؟"]
        },
        {
            "number": "187",
            "text": "للمدين أن يدفع بالإبطال إذا توافرت أسباب الإبطال.",
            "explanation": "دفع بالإبطال - عندما تتوفر أسباب الإبطال في العقد",
            "concepts": ["دفع بالإبطال", "الإبطال", "أسباب الإبطال", "الغش", "الإكراه"],
            "examples": ["عقد تم بالإكراه", "عقد تم بالغش", "عقد وقع فيه غلط جوهري"],
            "exercises": ["ما هو الدفع بالإبطال؟"]
        },
        {
            "number": "188",
            "text": "يجب التمسك بالدفوع قبل أي دفاع في الموضوع.",
            "explanation": "ترتيب الدفوع - تقديم الدفوع على الدفوع الموضوعية",
            "concepts": ["ترتيب الدفوع", "الدفوع الشكلية", "الدفوع الموضوعية", "الأولوية"],
            "examples": ["الدفع بعدم الاختصاص قبل الدفع بعدم التنفيذ", "الدفع بالإبراء قبل المناقشة في الموضوع"],
            "exercises": ["ما ترتيب الدفوع في الدعوى؟"]
        },
        {
            "number": "189",
            "text": "يسقط الحق في التمسك بالدفوع إذا لم يثرها المدين في أول مرة يخطر فيها بالدعوى.",
            "explanation": "سقوط الدفوع - بالإغفال عن إثارتها في أول مرة",
            "concepts": ["سقوط الدفوع", "الإغفال", "أول مرة", "الإنذار"],
            "examples": ["عدم الدفع بالتقادم في الرد الأول", "إغفال الدفع بعدم التنفيذ في الجلسة الأولى"],
            "exercises": ["متى يسقط حق المدين في التمسك بالدفوع؟"]
        },
        {
            "number": "190",
            "text": "لا تسقط الدفوع المتعلقة بالنظام العام بالإغفال.",
            "explanation": "استثناء - عدم سقوط الدفوع المتعلقة بالنظام العام",
            "concepts": ["النظام العام", "الدفوع الآمرة", "عدم السقوط", "الحقوق غير القابلة للتجاهل"],
            "examples": ["الدفع بعدم المشروعية", "الدفع بمخالفة النظام العام"],
            "exercises": ["هل تسقط جميع الدفوع بالإغفال؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_non_execution_sanctions_191_to_200():
    """المواد 191-200: جزاءات عدم التنفيذ"""
    st.markdown("#### 📋 المواد 191-200: جزاءات عدم التنفيذ")
    
    articles = [
        {
            "number": "191",
            "text": "إذا لم ينفذ المدين التزامه جاز للدائن المطالبة بالتنفيذ العيني.",
            "explanation": "الجزاء الأول - المطالبة بالتنفيذ العيني عندما يكون ممكناً",
            "concepts": ["التنفيذ العيني", "الإجبار على التنفيذ", "الإمكانية", "الجزاء المدني"],
            "examples": ["إجبار البائع على التسليم", "إجبار المستأجر على الإخلاء"],
            "exercises": ["ما هو أول جزاء لعدم التنفيذ؟"]
        },
        {
            "number": "192",
            "text": "إذا تعذر التنفيذ العيني جاز المطالبة بالتعويض.",
            "explanation": "الجزاء الثاني - التعويض النقدي عند تعذر التنفيذ العيني",
            "concepts": ["التعويض", "البديل النقدي", "تعذر التنفيذ", "الاستحالة"],
            "examples": ["تعويض عن عدم التسليم", "تعويض عن عدم تنفيذ العمل"],
            "exercises": ["متى ينتقل الدائن للمطالبة بالتعويض؟"]
        },
        {
            "number": "193",
            "text": "يشمل التعويض ما لحق الدائن من خسارة وما فاته من كسب.",
            "explanation": "مدى التعويض - الخسارة الواقعة والكسب الفائت",
            "concepts": ["مدى التعويض", "الخسارة الواقعة", "الكسب الفائت", "الضرر المادي"],
            "examples": ["تكاليف إضافية", "أرباح ضائعة", "فرص مفقودة"],
            "exercises": ["ما الذي يشمل التعويض؟"]
        },
        {
            "number": "194",
            "text": "يمكن للدائن المطالبة بالفسخ إذا كان عدم التنفيذ جوهرياً.",
            "explanation": "الجزاء الثالث - الفسخ لعدم التنفيذ الجوهري",
            "concepts": ["الفسخ", "عدم التنفيذ الجوهري", "الإخلال الجسيم", "انحلال العقد"],
            "examples": ["عدم تسليم السلعة الأساسية", "عدم تنفيذ العمل الرئيسي"],
            "exercises": ["متى يجوز للدائن المطالبة بالفسخ؟"]
        },
        {
            "number": "195",
            "text": "يكون الفسخ بحكم القضاء أو باتفاق الطرفين.",
            "explanation": "طرق الفسخ - القضائي أو الاتفاقي",
            "concepts": ["الفسخ القضائي", "الفسخ الاتفاقي", "طرق الفسخ", "الإرادة"],
            "examples": ["حكم قضائي بالفسخ", "اتفاق كتابي على الفسخ"],
            "exercises": ["كيف يتم الفسخ؟"]
        },
        {
            "number": "196",
            "text": "إذا تم الفسخ وجب على كل طرف رد ما تسلمه.",
            "explanation": "آثار الفسخ - الرد المتبادل",
            "concepts": ["آثار الفسخ", "الرد المتبادل", "إعادة الحالة إلى ما كانت عليه", "الاسترداد"],
            "examples": ["رد السلعة ورد الثمن", "رد العين واسترداد المبلغ"],
            "exercises": ["ما آثار الفسخ على العقد؟"]
        },
        {
            "number": "197",
            "text": "إذا تعذر رد الشيء بعينه ردت قيمته.",
            "explanation": "الرد بالقيمة - عند تعذر رد العين",
            "concepts": ["الرد بالقيمة", "تعذر الرد", "القيمة النقدية", "الهلاك"],
            "examples": ["تلف السلعة", "استهلاك الشيء", "عدم إمكانية الإعادة"],
            "exercises": ["ماذا يحدث عند تعذر رد الشيء بعينه؟"]
        },
        {
            "number": "198",
            "text": "يجوز الجمع بين التعويض والفسخ إذا ترتب على عدم التنفيذ ضرر إضافي.",
            "explanation": "الجمع بين الجزاءات - التعويض مع الفسخ",
            "concepts": ["الجمع بين الجزاءات", "الضرر الإضافي", "التعويض التكميلي", "الفسخ مع التعويض"],
            "examples": ["فسخ مع تعويض عن الأضرار", "رد مع تعويض عن الخسائر"],
            "exercises": ["هل يجوز الجمع بين الفسخ والتعويض؟"]
        },
        {
            "number": "199",
            "text": "يسقط حق الدائن في المطالبة بالجزاءات إذا لم يطالب بها في المدة المقررة.",
            "explanation": "تقادم دعاوى الجزاءات - سقوط الحق بانقضاء المدة",
            "concepts": ["تقادم الدعاوى", "سقوط الحقوق", "المدة المقررة", "الانقضاء"],
            "examples": ["انقضاء مدة المطالبة بالتعويض", "سقوط حق الفسخ بعد مدة"],
            "exercises": ["متى يسقط حق الدائن في المطالبة بالجزاءات؟"]
        },
        {
            "number": "200",
            "text": "تسري على الجزاءات أحكام الالتزامات العامة ما لم يوجد نص خاص.",
            "explanation": "القواعد العامة - تطبيق أحكام الالتزامات على الجزاءات",
            "concepts": ["القواعد العامة", "التطبيق by analogy", "الاستثناءات", "النصوص الخاصة"],
            "examples": ["تطبيق أحكام التعويض على جزاءات عدم التنفيذ", "تطبيق قواعد التقادم"],
            "exercises": ["ما القانون الذي يحكم جزاءات عدم التنفيذ؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")
# ==========================
# 🔄 الباب 4: انقضاء الالتزام (201-250)
# ==========================

def show_obligations_termination_201_to_250():
    """عرض المواد 201-250: انقضاء الالتزام"""
    
    st.markdown("### 🔄 الباب الرابع: انقضاء الالتزام (المواد 201-250)")
    
    termination_tabs = st.tabs([
        "⏰ التقادم (201-220)",
        "📝 سبل الانقضاء الأخرى (221-235)",
        "💰 آثار الانقضاء (236-250)"
    ])
    
    with termination_tabs[0]:
        show_prescription_201_to_220()
    with termination_tabs[1]:
        show_other_termination_221_to_235()
    with termination_tabs[2]:
        show_termination_effects_236_to_250()

def show_prescription_201_to_220():
    """المواد 201-220: التقادم المسقط"""
    st.markdown("#### ⏰ المواد 201-220: التقادم المسقط")
    
    articles = [
        {
            "number": "201",
            "text": "يسقط الحق بمضي المدة المقررة قانوناً.",
            "explanation": "مبدأ التقادم المسقط - سقوط الحق بانقضاء المدة القانونية",
            "concepts": ["التقادم المسقط", "سقوط الحق", "انقضاء المدة", "المدة المقررة"],
            "examples": ["انقضاء 15 سنة على الدين المدني", "تقادم الحق في المطالبة بالتعويض"],
            "exercises": ["ما هو التقادم المسقط؟"]
        },
        {
            "number": "202",
            "text": "مدة التقادم في الحقوق الشخصية خمس عشرة سنة.",
            "explanation": "المدة العامة للتقادم - 15 سنة للحقوق الشخصية",
            "concepts": ["مدة التقادم", "15 سنة", "الحقوق الشخصية", "المدة العامة"],
            "examples": ["دين نقدي", "مطالبة تعاقدية"],
            "exercises": ["ما المدة العامة للتقادم في الحقوق الشخصية؟"]
        },
        {
            "number": "203",
            "text": "تسري مدة التقادم من يوم استحقاق الحق.",
            "explanation": "بدء سريان التقادم - من تاريخ استحقاق الحق",
            "concepts": ["بدء السريان", "تاريخ الاستحقاق", "يوم استحقاق الحق"],
            "examples": ["من تاريخ حلول أجل الدين", "من تاريخ حدوث الضرر"],
            "exercises": ["من أي تاريخ تبدأ مدة التقادم؟"]
        },
        {
            "number": "204",
            "text": "ينقطع التقادم بكل إجراء من إجراءات التقاضي.",
            "explanation": "انقطاع التقادم - بتقديم الدعوى أو أي إجراء قضائي",
            "concepts": ["انقطاع التقادم", "إجراءات التقاضي", "تقديم الدعوى", "التنفيذ"],
            "examples": ["رفع الدعوى", "الاستفسار كتابياً", "الإنذار"],
            "exercises": ["كيف ينقطع التقادم؟"]
        },
        {
            "number": "205",
            "text": "إذا انقطع التقادم بدأ سريان مدة جديدة.",
            "explanation": "بدء مدة جديدة - بعد انقطاع التقادم تبدأ مدة جديدة كاملة",
            "concepts": ["مدة جديدة", "إعادة السريان", "الانقطاع", "الاستئناف"],
            "examples": ["بدء 15 سنة جديدة بعد رفع الدعوى", "مدة جديدة بعد الإنذار"],
            "exercises": ["ماذا يحدث بعد انقطاع التقادم؟"]
        },
        {
            "number": "206",
            "text": "يسقط التقادم المتقطع بانقضاء المدة الإجمالية ثلاثين سنة.",
            "explanation": "الحد الأقصى للتقادم - 30 سنة بغض النظر عن الانقطاعات",
            "concepts": ["الحد الأقصى", "30 سنة", "التقادم المتقطع", "المدة الإجمالية"],
            "examples": ["لا يمكن المطالبة بعد 30 سنة من الاستحقاق"],
            "exercises": ["ما الحد الأقصى للتقادم مع الانقطاعات؟"]
        },
        {
            "number": "207",
            "text": "لا يسري التقادم على الحقوق المتعلقة بالنظام العام.",
            "explanation": "استثناء النظام العام - عدم سريان التقادم على الحقوق الآمرة",
            "concepts": ["النظام العام", "عدم سريان التقادم", "الحقوق الآمرة", "الاستثناء"],
            "examples": ["حقوق الأسرة الأساسية", "الحقوق الدستورية"],
            "exercises": ["هل يسري التقادم على حقوق النظام العام؟"]
        },
        {
            "number": "208",
            "text": "لا يجوز الاتفاق على تعديل مدة التقادم.",
            "explanation": "عدم جواز الاتفاق على التقادم - حظر تعديل المدة باتفاق الأطراف",
            "concepts": ["حظر الاتفاق", "تعديل المدة", "عدم الجواز", "القاعدة الآمرة"],
            "examples": ["لا يجوز تقصير مدة التقادم", "لا يجوز تمديد المدة"],
            "exercises": ["هل يمكن الاتفاق على تغيير مدة التقادم؟"]
        },
        {
            "number": "209",
            "text": "يمكن التمسك بالتقادم في أي مرحلة من مراحل الدعوى.",
            "explanation": "توقيت التمسك بالتقادم - في أي مرحلة قضائية",
            "concepts": ["التمسك بالتقادم", "أي مرحلة", "الدفع بالتقادم", "التوقيت"],
            "examples": ["الدفع في الجلسة الأولى", "التمسك في الطعن"],
            "exercises": ["متى يمكن التمسك بالتقادم؟"]
        },
        {
            "number": "210",
            "text": "لا يحكم القاضي بالتقادم من تلقاء نفسه.",
            "explanation": "عدم الحكم تلقائياً - يجب التمسك بالتقادم من المدين",
            "concepts": ["عدم التلقائية", "التمسك", "دور القاضي", "الإثارة"],
            "examples": ["القاضي لا يثير التقادم بنفسه", "ضرورة دفع المدين"],
            "exercises": ["هل يحكم القاضي بالتقادم من تلقاء نفسه؟"]
        },
        {
            "number": "211",
            "text": "يسري التقادم على الحقوق العينية العقارية بخمس عشرة سنة.",
            "explanation": "تقادم الحقوق العينية العقارية - 15 سنة",
            "concepts": ["الحقوق العينية", "العقارات", "15 سنة", "التقادم العقاري"],
            "examples": ["حق الملكية", "حق الارتفاق", "الرهن العقاري"],
            "exercises": ["ما مدة تقادم الحقوق العينية العقارية؟"]
        },
        {
            "number": "212",
            "text": "يسري التقادم على الحقوق العينية المنقولة بخمس سنوات.",
            "explanation": "تقادم الحقوق العينية المنقولة - 5 سنوات",
            "concepts": ["الحقوق العينية المنقولة", "5 سنوات", "المنقولات", "المدة القصيرة"],
            "examples": ["ملكية السيارة", "حق الرهن على منقول"],
            "exercises": ["ما مدة تقادم الحقوق العينية المنقولة؟"]
        },
        {
            "number": "213",
            "text": "تسقط بالتقادم الدعاوى الناشئة عن الجرائم بمضي ثلاث سنوات.",
            "explanation": "تقادم الدعاوى الجزائية - 3 سنوات للجرائم",
            "concepts": ["التقادم الجزائي", "3 سنوات", "الجرائم", "الدعاوى الجزائية"],
            "examples": ["دعوى التعويض عن جريمة", "المطالبة المدنية عن فعل جنائي"],
            "exercises": ["ما مدة تقادم الدعاوى الناشئة عن الجرائم؟"]
        },
        {
            "number": "214",
            "text": "ينقطع التقادم بالإقرار الصريح أو الضمني.",
            "explanation": "انقطاع التقادم بالإقرار - الاعتراف بالحق ينقطع التقادم",
            "concepts": ["الإقرار", "الانقطاع", "الصريح", "الضمني"],
            "examples": ["الاعتراف بالدين كتابياً", "السداد الجزئي", "الوعد بالدفع"],
            "exercises": ["كيف ينقطع التقادم بالإقرار؟"]
        },
        {
            "number": "215",
            "text": "لا ينقطع التقادم بالإقرار من غير المدين نفسه.",
            "explanation": "شخصية الإقرار - لا ينقطع التقادم إلا بإقرار المدين الأصلي",
            "concepts": ["شخصية الإقرار", "المدين الأصلي", "عدم الانقطاع", "الوكيل"],
            "examples": ["إقرار الوكيل", "اعتراف الكفيل"],
            "exercises": ["هل ينقطع التقادم بإقرار غير المدين؟"]
        },
        {
            "number": "216",
            "text": "يسقط التقادم بوفاة المدين إذا كان الالتزام مرتبطاً بشخصه.",
            "explanation": "سقوط التقادم بالوفاة - في الالتزامات الشخصية المحضة",
            "concepts": ["الوفاة", "الالتزام الشخصي", "سقوط التقادم", "الشخصية"],
            "examples": ["التزام فني", "التزام أدبي"],
            "exercises": ["متى يسقط التقادم بوفاة المدين؟"]
        },
        {
            "number": "217",
            "text": "لا يسري التقادم بين الزوجين أثناء قيام الزوجية.",
            "explanation": "استثناء الزوجية - عدم سريان التقادم بين الزوجين",
            "concepts": ["الزوجية", "عدم السريان", "الاستثناء", "العلاقة الزوجية"],
            "examples": ["ديون بين الزوجين", "مطالبات مالية خلال الزواج"],
            "exercises": ["هل يسري التقادم بين الزوجين؟"]
        },
        {
            "number": "218",
            "text": "لا يسري التقادم على الحقوق المتعلقة بحالة الأشخاص.",
            "explanation": "استثناء حالة الأشخاص - عدم تقادم الحقوق المرتبطة بالشخصية",
            "concepts": ["حالة الأشخاص", "عدم التقادم", "الحقوق الشخصية", "الاستثناء"],
            "examples": ["حق النسب", "حق الجنسية", "الحق في الاسم"],
            "exercises": ["هل تسري قواعد التقادم على حالة الأشخاص؟"]
        },
        {
            "number": "219",
            "text": "تسقط بالتقادم دعاوى التعويض عن الأضرار الجسمانية بمضي ثلاث سنوات.",
            "explanation": "تقادم دعاوى الأضرار الجسمانية - 3 سنوات",
            "concepts": ["الأضرار الجسمانية", "3 سنوات", "التعويض", "الصحة"],
            "examples": ["إصابات الحوادث", "أمراض مهنية"],
            "exercises": ["ما مدة تقادم دعاوى الأضرار الجسمانية؟"]
        },
        {
            "number": "220",
            "text": "تسري على التقادم الأحكام العامة للانقضاء ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق قواعد الانقضاء على التقادم",
            "concepts": ["الأحكام العامة", "قواعد الانقضاء", "النصوص الخاصة", "التطبيق"],
            "examples": ["تطبيق قواعد الانقطاع", "تطبيق مبدأ سقوط الحقوق"],
            "exercises": ["ما القانون الذي يحكم التقادم؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_other_termination_221_to_235():
    """المواد 221-235: سبل الانقضاء الأخرى"""
    st.markdown("#### 📝 المواد 221-235: سبل الانقضاء الأخرى")
    
    articles = [
        {
            "number": "221",
            "text": "ينقضي الالتزام بالإبراء الصريح أو الضمني.",
            "explanation": "انقضاء الالتزام بالإبراء - التنازل عن الحق",
            "concepts": ["الإبراء", "الصريح", "الضمني", "التنازل"],
            "examples": ["إبراء كتابي", "تنازل شفهي", "إعادة الضمانات"],
            "exercises": ["كيف ينقضي الالتزام بالإبراء؟"]
        },
        {
            "number": "222",
            "text": "ينقضي الالتزام بالمقاصة بين دينين متقابلين.",
            "explanation": "انقضاء الالتزامات بالمقاصة - تلاقي دينين متقابلين",
            "concepts": ["المقاصة", "الدينان المتقابلان", "الانقضاء", "التلاقي"],
            "examples": ["مدين ودائن في نفس الوقت", "ديون متبادلة"],
            "exercises": ["ما هي المقاصة وكيف تنهي الالتزام؟"]
        },
        {
            "number": "223",
            "text": "تتم المقاصة بقوة القانون بمجرد توافر شروطها.",
            "explanation": "المقاصة القانونية - تلقائية التحقق عند توافر الشروط",
            "concepts": ["المقاصة القانونية", "قوة القانون", "التلقائية", "الشروط"],
            "examples": ["توافر دينين متقابلين", "استحقاق كلا الدينين"],
            "exercises": ["كيف تتحقق المقاصة؟"]
        },
        {
            "number": "224",
            "text": "لا تجوز المقاصة إذا كان أحد الدينين غير نقدي.",
            "explanation": "شرط النقدية - اشتراط أن يكون كلا الدينين نقديين",
            "concepts": ["النقدية", "الشرط", "عدم الجواز", "الدين غير النقدي"],
            "examples": ["دين عيني", "التزام بتسليم سلعة"],
            "exercises": ["هل تجوز المقاصة مع الدين غير النقدي؟"]
        },
        {
            "number": "225",
            "text": "ينقضي الالتزام بالالتقاء باجتماع صفتي الدائن والمدين في شخص واحد.",
            "explanation": "انقضاء الالتزام بالالتقاء - اتحاد الذمة",
            "concepts": ["الالتقاء", "اجتماع الصفتين", "اتحاد الذمة", "الانقضاء"],
            "examples": ["توريث الدائن للمدين", "اندماج الشركتين"],
            "exercises": ["كيف ينقضي الالتزام بالالتقاء؟"]
        },
        {
            "number": "226",
            "text": "ينقضي الالتزام بهلاك المحل المعين بذاته.",
            "explanation": "انقضاء الالتزام بهلاك المحل - في الالتزامات العينية",
            "concepts": ["هلاك المحل", "المحل المعين", "الانقضاء", "الاستحالة"],
            "examples": ["هلاك السلعة المبيعة", "تلف العقار المؤجر"],
            "exercises": ["متى ينقضي الالتزام بهلاك المحل؟"]
        },
        {
            "number": "227",
            "text": "إذا كان الهلاك جزئياً انقضى الالتزام بالنسبة للجزء الهالك.",
            "explanation": "الهلاك الجزئي - انقضاء جزئي للالتزام",
            "concepts": ["الهلاك الجزئي", "الانقضاء الجزئي", "الجزء الهالك", "البقاء الجزئي"],
            "examples": ["تلف جزء من البضاعة", "هلاك جزء من العقار"],
            "exercises": ["ما أثر الهلاك الجزئي على الالتزام؟"]
        },
        {
            "number": "228",
            "text": "ينقضي الالتزام بتحقق الشرط الفاسخ.",
            "explanation": "انقضاء الالتزام بالشرط الفاسخ - عند تحقق الشرط المنهي",
            "concepts": ["الشرط الفاسخ", "التحقق", "الانقضاء", "الشرط المنهي"],
            "examples": ["شرط فاسخ في عقد التأجير", "شرط إنهاء في عقد العمل"],
            "exercises": ["كيف ينقضي الالتزام بالشرط الفاسخ؟"]
        },
        {
            "number": "229",
            "text": "ينقضي الالتزام بالإدانة القضائية.",
            "explanation": "انقضاء الالتزام الأصلي بالإدانة - تحول الالتزام إلى حكم قضائي",
            "concepts": ["الإدانة القضائية", "انقضاء الأصلي", "الحكم القضائي", "التحول"],
            "examples": ["حكم بدفع الدين", "قرار بالتعويض"],
            "exercises": ["ما أثر الإدانة القضائية على الالتزام الأصلي؟"]
        },
        {
            "number": "230",
            "text": "ينقضي الالتزام بالوفاء بما في حكمه.",
            "explanation": "انقضاء الالتزام بالوفاء - التنفيذ الطوعي أو الجبري",
            "concepts": ["الوفاء", "التنفيذ", "الانقضاء", "الإبراء"],
            "examples": ["سداد الدين", "تنفيذ الحكم", "الحجز والبيع"],
            "exercises": ["كيف ينقضي الالتزام بالوفاء؟"]
        },
        {
            "number": "231",
            "text": "ينقضي الالتزام بالإبراء الضمني المستفاد من القرائن.",
            "explanation": "الإبراء الضمني - الاستنتاج من التصرفات والقرائن",
            "concepts": ["الإبراء الضمني", "القرائن", "الاستنتاج", "التصرفات"],
            "examples": ["إعادة السندات", "السكوت الطويل", "التصرف المخالف"],
            "exercises": ["كيف يتحقق الإبراء الضمني؟"]
        },
        {
            "number": "232",
            "text": "ينقضي الالتزام بتنازل الدائن عن حقه.",
            "explanation": "انقضاء الالتزام بالتنازل - التخلي عن المطالبة",
            "concepts": ["التنازل", "التخلي", "انقضاء الالتزام", "الإسقاط"],
            "examples": ["تنازل عن الدين", "تخلي عن الحق في التعويض"],
            "exercises": ["كيف ينقضي الالتزام بالتنازل؟"]
        },
        {
            "number": "233",
            "text": "ينقضي الالتزام بتحقيق الغرض منه.",
            "explanation": "انقضاء الالتزام بتحقيق الغرض - عند بلوغ الهدف منه",
            "concepts": ["تحقيق الغرض", "الانقضاء", "الهدف", "الغاية"],
            "examples": ["الوصول للنتيجة المطلوبة", "انتهاء الحاجة"],
            "exercises": ["متى ينقضي الالتزام بتحقيق الغرض؟"]
        },
        {
            "number": "234",
            "text": "ينقضي الالتزام بانتهاء الأجل.",
            "explanation": "انقضاء الالتزام المؤقت - بانتهاء المدة المتفق عليها",
            "concepts": ["انتهاء الأجل", "الانقضاء", "المدة", "التوقيت"],
            "examples": ["انتهاء عقد الإيجار", "انقضاء مدة الاشتراك"],
            "exercises": ["كيف ينقضي الالتزام بانتهاء الأجل؟"]
        },
        {
            "number": "235",
            "text": "تسري على انقضاء الالتزام الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق القواعد الأساسية على الانقضاء",
            "concepts": ["الأحكام العامة", "القواعد الأساسية", "النصوص الخاصة", "التطبيق"],
            "examples": ["تطبيق مبدأ العقد شريعة المتعاقدين", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم انقضاء الالتزامات؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_termination_effects_236_to_250():
    """المواد 236-250: آثار انقضاء الالتزام"""
    st.markdown("#### 💰 المواد 236-250: آثار انقضاء الالتزام")
    
    articles = [
        {
            "number": "236",
            "text": "إذا انقضى الالتزام سقطت كل التبعات الملحقة به.",
            "explanation": "سقوط التبعات - انقضاء الالتزام الرئيسي يسقط كل ما يتبعه",
            "concepts": ["سقوط التبعات", "الالتزامات الملحقة", "الضمانات", "الكفالات"],
            "examples": ["سقوط الكفالة", "انتهاء الرهن", "زوال الحقوق التبعية"],
            "exercises": ["ما مصير التبعات عند انقضاء الالتزام الأصلي؟"]
        },
        {
            "number": "237",
            "text": "ينقضي الالتزام من وقت حدوث سبب الانقضاء.",
            "explanation": "تأثير الانقضاء - بأثر رجعي من وقت السبب",
            "concepts": ["وقت الانقضاء", "الأثر الرجعي", "سبب الانقضاء", "التاريخ"],
            "examples": ["من تاريخ الوفاء", "من وقت الهلاك", "من تحقق الشرط"],
            "exercises": ["من أي وقت ينقضي الالتزام؟"]
        },
        {
            "number": "238",
            "text": "إذا انقضى الالتزام وجب على كل طرف رد ما تسلمه.",
            "explanation": "الرد المتبادل - إعادة ما تم تسلمه بسبب الالتزام",
            "concepts": ["الرد المتبادل", "الإعادة", "التسليم", "الاسترداد"],
            "examples": ["رد الثمن ورد السلعة", "إعادة المبلغ والمقابل"],
            "exercises": ["ما التزامات الأطراف بعد انقضاء الالتزام؟"]
        },
        {
            "number": "239",
            "text": "إذا تعذر رد الشيء بعينه ردت قيمته.",
            "explanation": "الرد بالقيمة - عند استحالة رد العين",
            "concepts": ["الرد بالقيمة", "استحالة الرد", "القيمة النقدية", "التعويض"],
            "examples": ["تلف السلعة", "استهلاك الشيء", "عدم إمكانية الإعادة"],
            "exercises": ["ماذا يحدث عند تعذر رد الشيء بعينه؟"]
        },
        {
            "number": "240",
            "text": "يجب رد fruits المستحقة من وقت الانقضاء.",
            "explanation": "رد الثمار - إعادة المنافع المستحقة بعد الانقضاء",
            "concepts": ["رد الثمار", "المنافع", "المستحقات", "العوائد"],
            "examples": ["إيجار الفترة بعد الانقضاء", "أرباح الأسهم", "إيرادات العقار"],
            "exercises": ["ما حكم الثمار المستحقة بعد انقضاء الالتزام؟"]
        },
        {
            "number": "241",
            "text": "يسقط الحق في المطالبة بالرد بانقضاء مدة التقادم.",
            "explanation": "تقادم دعوى الرد - سقوط الحق بالمطالبة بالإعادة",
            "concepts": ["تقادم الرد", "سقوط الحق", "المطالبة بالإعادة", "الانقضاء"],
            "examples": ["انقضاء مدة المطالبة برد المبلغ", "تقادم دعوى الاسترداد"],
            "exercises": ["هل تسقط دعوى الرد بالتقادم؟"]
        },
        {
            "number": "242",
            "text": "لا ينقضي الالتزام بوفاة المدين إلا إذا كان مرتبطاً بشخصه.",
            "explanation": "استمرار الالتزام بعد الوفاة - إلا في الالتزامات الشخصية المحضة",
            "concepts": ["وفاة المدين", "الاستمرارية", "الالتزامات الشخصية", "الورثة"],
            "examples": ["دين مالي ينتقل للورثة", "التزام فني ينقضي بالوفاة"],
            "exercises": ["هل تنقضي جميع الالتزامات بوفاة المدين؟"]
        },
        {
            "number": "243",
            "text": "ينتقل الالتزام إلى ورثة المدين ما لم يكن مرتبطاً بشخصه.",
            "explanation": "انتقال الالتزام للورثة - في الالتزامات غير الشخصية",
            "concepts": ["انتقال الالتزام", "الورثة", "المسؤولية التركة", "الالتزامات المالية"],
            "examples": ["ديون على التركة", "التزامات تعاقدية"],
            "exercises": ["من يتحمل الالتزامات بعد وفاة المدين؟"]
        },
        {
            "number": "244",
            "text": "إذا تعدد الورثة توزع الالتزامات عليهم بنسبة أنصبتهم في التركة.",
            "explanation": "توزيع الالتزامات على الورثة - حسب أنصبتهم في الإرث",
            "concepts": ["توزيع الالتزامات", "أنصبة الورثة", "المسؤولية النسبية", "التركة"],
            "examples": ["توزيع الديون على الورثة", "مسؤولية كل وارث بنسبة حصته"],
            "exercises": ["كيف توزع الالتزامات على الورثة؟"]
        },
        {
            "number": "245",
            "text": "لا يسأل الورثة عن ديون التركة إلا بقدر أنصبتهم فيها.",
            "explanation": "مسؤولية الورثة المحدودة - بالحدود التي حصلوا عليها من التركة",
            "concepts": ["مسؤولية محدودة", "حدود الأنصبة", "التركة", "الورثة"],
            "examples": ["وريث بنسبة 25% يسأل بنفس النسبة", "لا مسؤولية beyond الحصة"],
            "exercises": ["ما مدى مسؤولية الورثة عن ديون التركة؟"]
        },
        {
            "number": "246",
            "text": "ينقضي الالتزام بترك الدائن حقه.",
            "explanation": "انقضاء الالتزام بالإهمال - بتخلي الدائن عن متابعة حقه",
            "concepts": ["الإهمال", "التخلي", "الترك", "انقضاء الالتزام"],
            "examples": ["عدم المطالبة لمدة طويلة", "ترك المستندات"],
            "exercises": ["هل ينقضي الالتزام بترك الدائن حقه؟"]
        },
        {
            "number": "247",
            "text": "ينقضي الالتزام بتنازل الدائن عن الضمانات.",
            "explanation": "انقضاء الضمانات - بتنازل الدائن عنها",
            "concepts": ["تنازل عن الضمانات", "انقضاء الضمان", "الإبراء", "التخلي"],
            "examples": ["إعادة الكفالة", "إلغاء الرهن", "تنازل عن الكفلاء"],
            "exercises": ["ما أثر تنازل الدائن عن الضمانات؟"]
        },
        {
            "number": "248",
            "text": "إذا انقضى الالتزام سقطت كل الدعاوى الناشئة عنه.",
            "explanation": "سقوط الدعاوى - بانقضاء الالتزام الأصلي",
            "concepts": ["سقوط الدعاوى", "الانقضاء", "الدعاوى الناشئة", "الزوال"],
            "examples": ["سقوط دعوى التنفيذ", "انتهاء دعوى التعويض"],
            "exercises": ["ما مصير الدعاوى بعد انقضاء الالتزام؟"]
        },
        {
            "number": "249",
            "text": "ينقضي الالتزام بتحقيق الغاية منه.",
            "explanation": "انقضاء الالتزام بتحقيق الغاية - عند بلوغ الهدف المنشود",
            "concepts": ["تحقيق الغاية", "الانقضاء", "الهدف", "الغرض"],
            "examples": ["الوصول للنتيجة", "انتهاء الحاجة", "تحقيق المنفعة"],
            "exercises": ["متى ينقضي الالتزام بتحقيق الغاية؟"]
        },
        {
            "number": "250",
            "text": "تسري على آثار انقضاء الالتزام الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق القواعد الأساسية على الآثار",
            "concepts": ["الأحكام العامة", "القواعد الأساسية", "النصوص الخاصة", "التطبيق"],
            "examples": ["تطبيق مبدأ العقد شريعة المتعاقدين", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم آثار انقضاء الالتزام؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
# ==========================
# 🔄 الباب 5: انتقال الالتزام (251-300)
# ==========================

def show_obligations_transfer_251_to_300():
    """عرض المواد 251-300: انتقال الالتزام"""
    
    st.markdown("### 🔄 الباب الخامس: انتقال الالتزام (المواد 251-300)")
    
    transfer_tabs = st.tabs([
        "📄 نقل الملكية (251-270)",
        "🔄 الحلول (271-285)",
        "👥 انتقال بالوفاة (286-300)"
    ])
    
    with transfer_tabs[0]:
        show_property_transfer_251_to_270()
    with transfer_tabs[1]:
        show_subrogation_271_to_285()
    with transfer_tabs[2]:
        show_inheritance_transfer_286_to_300()

def show_property_transfer_251_to_270():
    """المواد 251-270: نقل الملكية والالتزامات"""
    st.markdown("#### 📄 المواد 251-270: نقل الملكية والالتزامات")
    
    articles = [
        {
            "number": "251",
            "text": "ينتقل الالتزام مع نقل الملكية إذا كان مرتبطاً بالشيء.",
            "explanation": "انتقال الالتزامات مع الملكية - في الالتزامات الملحقة بالعقار",
            "concepts": ["انتقال الالتزام", "نقل الملكية", "الالتزامات الملحقة", "العقار"],
            "examples": ["الالتزامات في عقد البيع", "الشروط في نقل الملكية"],
            "exercises": ["هل تنتقل الالتزامات مع نقل الملكية؟"]
        },
        {
            "number": "252",
            "text": "ينتقل إلى المشتري كل ما للمبيع من حقوق و التزامات.",
            "explanation": "انتقال الحقوق والالتزامات - في عقود البيع",
            "concepts": ["انتقال الحقوق", "الالتزامات", "عقد البيع", "المشتري"],
            "examples": ["حقوق الارتفاق", "الالتزامات المتعلقة بالعقار"],
            "exercises": ["ما الذي ينتقل إلى المشتري في عقد البيع؟"]
        },
        {
            "number": "253",
            "text": "لا يلتزم المشتري بالديون الشخصية للبائع.",
            "explanation": "استثناء الديون الشخصية - عدم انتقال الديون غير المرتبطة بالعقار",
            "concepts": ["الديون الشخصية", "عدم الالتزام", "الاستثناء", "البائع"],
            "examples": ["ديون البائع الشخصية", "قروض غير مرتبطة بالعقار"],
            "exercises": ["هل يلتزم المشتري بديون البائع الشخصية؟"]
        },
        {
            "number": "254",
            "text": "ينتقل الالتزام بموافقة الدائن.",
            "explanation": "شرط موافقة الدائن - ضرورة قبول الدائن لانتقال الالتزام",
            "concepts": ["موافقة الدائن", "الشرط", "الانتقال", "القبول"],
            "examples": ["موافقة كتابية", "قبول صريح", "موافقة ضمنية"],
            "exercises": ["ما شرط انتقال الالتزام إلى شخص آخر؟"]
        },
        {
            "number": "255",
            "text": "إذا انتقل الالتزام انتقلت معه الضمانات.",
            "explanation": "انتقال الضمانات - مع انتقال الالتزام الأصلي",
            "concepts": ["انتقال الضمانات", "الكفالة", "الرهن", "الضمانات الملحقة"],
            "examples": ["انتقال الكفالة", "نقل الرهن", "انتقال حقوق الامتياز"],
            "exercises": ["هل تنتقل الضمانات مع انتقال الالتزام؟"]
        },
        {
            "number": "256",
            "text": "لا يبرأ المدين الأصلي إلا بموافقة الدائن.",
            "explanation": "بقاء مسؤولية المدين الأصلي - دون موافقة صريحة من الدائن",
            "concepts": ["المدين الأصلي", "بقاء المسؤولية", "موافقة الدائن", "الإبراء"],
            "examples": ["بقاء مسؤولية البائع", "استمرار التزام المورد"],
            "exercises": ["هل يبرأ المدين الأصلي عند انتقال الالتزام؟"]
        },
        {
            "number": "257",
            "text": "ينتقل الالتزام بمقابل أو بدون مقابل.",
            "explanation": "طبيعة الانتقال - يمكن أن يكون بمقابل أو تبرعاً",
            "concepts": ["مقابل", "بدون مقابل", "التبرع", "المعاملة"],
            "examples": ["بيع الدين", "هبة الالتزام", "تنازل مجاني"],
            "exercises": ["هل يشترط مقابل لانتقال الالتزام؟"]
        },
        {
            "number": "258",
            "text": "ينتقل الالتزام بكل ما فيه من خصائص.",
            "explanation": "شمولية الانتقال - بنفس الخصائص والشروط",
            "concepts": ["الخصائص", "الشروط", "الانتقال الكامل", "الشمول"],
            "examples": ["نفس الشروط", "نفس الآجال", "نفس الضمانات"],
            "exercises": ["كيف ينتقل الالتزام؟"]
        },
        {
            "number": "259",
            "text": "لا يجوز انتقال الالتزام إذا كان مرتبطاً بشخص المدين.",
            "explanation": "استثناء الالتزامات الشخصية - عدم قابليتها للانتقال",
            "concepts": ["الالتزامات الشخصية", "عدم القابلية", "الاستثناء", "الشخصية"],
            "examples": ["التزام فني", "التزام أدبي", "التزام مرتبط بمهارة شخصية"],
            "exercises": ["هل تنتقل جميع الالتزامات؟"]
        },
        {
            "number": "260",
            "text": "ينتقل الالتزام بعقد بين المنقول إليه والمدين.",
            "explanation": "طريقة الانتقال - بالتعاقد بين الأطراف",
            "concepts": ["عقد الانتقال", "المنقول إليه", "المدين", "التعاقد"],
            "examples": ["اتفاق نقل الالتزام", "عقد تنازل", "اتفاق assignment"],
            "exercises": ["كيف يتم انتقال الالتزام؟"]
        },
        {
            "number": "261",
            "text": "يسري الانتقال من تاريخ العقد.",
            "explanation": "توقيت الانتقال - من تاريخ إبرام عقد النقل",
            "concepts": ["تاريخ العقد", "السريان", "التوقيت", "الإبرام"],
            "examples": ["من تاريخ التوقيع", "من وقت التسجيل"],
            "exercises": ["من أي تاريخ يسري انتقال الالتزام؟"]
        },
        {
            "number": "262",
            "text": "ينتقل الالتزام مع كل ما يتبعه من حقوق.",
            "explanation": "انتقال الحقوق التبعية - مع الالتزام الأصلي",
            "concepts": ["الحقوق التبعية", "الانتقال", "التبعية", "الملحقات"],
            "examples": ["حقوق الامتياز", "الفائدة", "العقوبات الاتفاقية"],
            "exercises": ["ما الذي ينتقل مع الالتزام؟"]
        },
        {
            "number": "263",
            "text": "لا ينتقل الالتزام إذا كان غير مستحق.",
            "explanation": "شرط الاستحقاق - ضرورة أن يكون الالتزام مستحقاً للانتقال",
            "concepts": ["الاستحقاق", "الشرط", "عدم الانتقال", "غير المستحق"],
            "examples": ["دين مؤجل", "التزام مستقبلي", "حق محتمل"],
            "exercises": ["هل تنتقل الالتزامات غير المستحقة؟"]
        },
        {
            "number": "264",
            "text": "ينتقل الالتزام بقيمته وقت الانتقال.",
            "explanation": "قيمة الالتزام - بالقيمة وقت النقل",
            "concepts": ["قيمة الالتزام", "وقت الانتقال", "التقييم", "القيمة"],
            "examples": ["قيمة الدين وقت النقل", "تقييم الالتزام"],
            "exercises": ["كيف تقدر قيمة الالتزام المنقول؟"]
        },
        {
            "number": "265",
            "text": "يسأل المنقول عن صحة الالتزام.",
            "explanation": "ضمان المنقول - مسؤوليته عن صحة الالتزام المنقول",
            "concepts": ["ضمان المنقول", "صحة الالتزام", "المسؤولية", "الضمان"],
            "examples": ["ضمان وجود الدين", "ضمان استحقاقه"],
            "exercises": ["من يتحمل مسؤولية صحة الالتزام المنقول؟"]
        },
        {
            "number": "266",
            "text": "لا يسأل المنقول عن solvency المدين.",
            "explanation": "عدم الضمان - عدم تحمل مسؤولية solvency المدين",
            "concepts": ["عدم الضمان", "solvency المدين", "عدم المسؤولية", "الاستثناء"],
            "examples": ["عدم ضمان قدرة المدين على السداد", "عدم تحمل مخاطر الإعسار"],
            "exercises": ["هل يضمن المنقول solvency المدين؟"]
        },
        {
            "number": "267",
            "text": "ينتقل الالتزام بعلم الدائن أو بدونه.",
            "explanation": "دور علم الدائن - الانتقال يمكن أن يتم بدون علم الدائن",
            "concepts": ["علم الدائن", "بدون العلم", "الانتقال", "الإخطار"],
            "examples": ["انتقال بدون إشعار", "نقل بدون موافقة مسبقة"],
            "exercises": ["هل يشترط علم الدائن لانتقال الالتزام؟"]
        },
        {
            "number": "268",
            "text": "يكون الانتقال نافذاً في مواجهة الدائن من وقت إعلانه.",
            "explanation": "نفاذ الانتقال - من وقت إعلانه للدائن",
            "concepts": ["نفاذ الانتقال", "الإعلان", "الوقت", "الدائن"],
            "examples": ["من تاريخ الإخطار", "من وقت العلم الفعلي"],
            "exercises": ["متى يصبح الانتقال نافذاً في مواجهة الدائن؟"]
        },
        {
            "number": "269",
            "text": "إذا تعدد المنقول إليهم كانوا متضامنين في الالتزام.",
            "explanation": "التضامن بين المنقول إليهم - في حالة تعددهم",
            "concepts": ["تعدد المنقول إليهم", "التضامن", "المسؤولية المتضامنة"],
            "examples": ["عدة مشترين للدين", "تعدد المتنازل لهم"],
            "exercises": ["ما حكم تعدد المنقول إليهم؟"]
        },
        {
            "number": "270",
            "text": "تسري على انتقال الالتزام أحكام نقل الملكية ما لم يوجد نص مخالف.",
            "explanation": "التشابه مع نقل الملكية - تطبيق أحكام نقل الملكية على انتقال الالتزام",
            "concepts": ["نقل الملكية", "التشابه", "التطبيق", "النصوص المخالفة"],
            "examples": ["تطبيق قواعد التسجيل", "تطبيق أحكام الإعلان"],
            "exercises": ["ما القانون الذي يحكم انتقال الالتزام؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_subrogation_271_to_285():
    """المواد 271-285: الحلول"""
    st.markdown("#### 🔄 المواد 271-285: الحلول")
    
    articles = [
        {
            "number": "271",
            "text": "يحل من وفى الالتزام محل الدائن في حقوقه.",
            "explanation": "الحلول - انتقال حقوق الدائن إلى من وفى الالتزام",
            "concepts": ["الحلول", "الوفاء", "انتقال الحقوق", "المحل"],
            "examples": ["الكفيل يوفي فيحل محل الدائن", "الضامن يسدد فينتقل له الحق"],
            "exercises": ["ما هو الحلول؟"]
        },
        {
            "number": "272",
            "text": "يشمل الحلول كل الحقوق والضمانات.",
            "explanation": "شمولية الحلول - لكل حقوق وضمانات الدائن",
            "concepts": ["الشمول", "الحقوق", "الضمانات", "الكفالة"],
            "examples": ["حق الرهن", "الكفالة", "حق الامتياز"],
            "exercises": ["ما الذي يشمل الحلول؟"]
        },
        {
            "number": "273",
            "text": "يكون الحلول اتفاقياً أو قانونياً.",
            "explanation": "أنواع الحلول - بالاتفاق أو بقوة القانون",
            "concepts": ["الحلول الاتفاقي", "الحلول القانوني", "الأنواع", "الاتفاق"],
            "examples": ["اتفاق على الحلول", "حلول بقوة القانون للكفيل"],
            "exercises": ["ما أنواع الحلول؟"]
        },
        {
            "number": "274",
            "text": "يحل الكفيل محل الدائن بعد الوفاء.",
            "explanation": "حلول الكفيل - بعد سداد الدين يحل محل الدائن",
            "concepts": ["حلول الكفيل", "بعد الوفاء", "الانتقال", "المحل"],
            "examples": ["كفيل يسدد الدين", "ضامن يوفي بالنيابة"],
            "exercises": ["من يحل محل الدائن بعد الوفاء؟"]
        },
        {
            "number": "275",
            "text": "يحل من وفى الالتزام بناء على مصلحة himself محل الدائن.",
            "explanation": "الحلول الاختياري - لمن وفى بناء على مصلحته الشخصية",
            "concepts": ["المصلحة الشخصية", "الاختياري", "الحلول", "الوفاء"],
            "examples": ["من دفع لحماية مصلحته", "الوفاء لوقف التنفيذ ضده"],
            "exercises": ["متى يحق الحلول لمن وفى الالتزام؟"]
        },
        {
            "number": "276",
            "text": "لا يحل من وفى الالتزام تبرعاً.",
            "explanation": "استثناء التبرع - عدم الحلول في حالة الوفاء التبرعي",
            "concepts": ["التبرع", "عدم الحلول", "الاستثناء", "الوفاء المجاني"],
            "examples": ["هبة سداد الدين", "دفع بدون مقابل"],
            "exercises": ["هل يحق الحلول في حالة التبرع؟"]
        },
        {
            "number": "277",
            "text": "يشمل الحلول الحق في الفوائد والمصاريف.",
            "explanation": "شمول الحلول للفوائد - الحق في الفوائد والمصاريف الملحقة",
            "concepts": ["الفوائد", "المصاريف", "الشمول", "الحقوق الملحقة"],
            "examples": ["فوائد التأخير", "مصاريف التحصيل", "تكاليف التقاضي"],
            "exercises": ["هل يشمل الحلول الفوائد والمصاريف؟"]
        },
        {
            "number": "278",
            "text": "يكون الحلول بكامل الحقوق.",
            "explanation": "كمال الحلول - انتقال جميع الحقوق بدون تجزئة",
            "concepts": ["كمال الحلول", "جميع الحقوق", "عدم التجزيء", "الانتقال الكامل"],
            "examples": ["انتقال كامل الحقوق", "نقل جميع الضمانات"],
            "exercises": ["كيف يكون الحلول؟"]
        },
        {
            "number": "279",
            "text": "لا يحل المحل محل الدائن في الحقوق الشخصية.",
            "explanation": "استثناء الحقوق الشخصية - عدم انتقال الحقوق المرتبطة بشخص الدائن",
            "concepts": ["الحقوق الشخصية", "عدم الانتقال", "الاستثناء", "الشخصية"],
            "examples": ["حقوق الدائن الأدبية", "الصفة الشخصية"],
            "exercises": ["هل تنتقل جميع حقوق الدائن بالحلول؟"]
        },
        {
            "number": "280",
            "text": "يسري الحلول من تاريخ الوفاء.",
            "explanation": "توقيت الحلول - من تاريخ الوفاء الفعلي",
            "concepts": ["تاريخ الوفاء", "السريان", "التوقيت", "الوفاء الفعلي"],
            "examples": ["من تاريخ السداد", "من وقت الدفع"],
            "exercises": ["من أي تاريخ يسري الحلول؟"]
        },
        {
            "number": "281",
            "text": "إذا تعدد المحلون اقتسموا الحقوق بنسبة ما وفى كل منهم.",
            "explanation": "تعدد المحلين - التقسيم النسبي للحقوق",
            "concepts": ["تعدد المحلين", "الاقتسام", "النسبة", "ما وفى كل منهم"],
            "examples": ["عدة كفلاء يسددون", "تعدد من وفوا الالتزام"],
            "exercises": ["كيف توزع الحقوق بين عدة محلين؟"]
        },
        {
            "number": "282",
            "text": "لا يجوز الحلول إذا كان الوفاء بغير ما هو مستحق.",
            "explanation": "شرط الوفاء بالمستحق - عدم الحلول في الوفاء بغير المستحق",
            "concepts": ["الوفاء بغير المستحق", "عدم الجواز", "الشرط", "المستحق"],
            "examples": ["دفع مبلغ زائد", "سداد دين غير موجود"],
            "exercises": ["متى لا يجوز الحلول؟"]
        },
        {
            "number": "283",
            "text": "يحق للمحل الرجوع على المدين الأصلي.",
            "explanation": "حق الرجوع - للمحل على المدين الأصلي",
            "concepts": ["حق الرجوع", "المدين الأصلي", "المطالبة", "الاسترداد"],
            "examples": ["كفيل يرجع على المدين", "ضامن يطالب بالتعويض"],
            "exercises": ["ما حق المحل بعد الحلول؟"]
        },
        {
            "number": "284",
            "text": "يكون الرجوع في حدود ما وفى المحل.",
            "explanation": "مدى الرجوع - محدود بما تم الوفاء به",
            "concepts": ["مدى الرجوع", "الحدود", "ما وفى", "المبلغ"],
            "examples": ["الرجوع بنفس المبلغ", "مطالبة بنفس القيمة"],
            "exercises": ["ما مدى حق الرجوع للمحل؟"]
        },
        {
            "number": "285",
            "text": "تسري على الحلول أحكام انتقال الالتزام ما لم يوجد نص مخالف.",
            "explanation": "التشابه مع انتقال الالتزام - تطبيق أحكام الانتقال على الحلول",
            "concepts": ["انتقال الالتزام", "التشابه", "التطبيق", "النصوص المخالفة"],
            "examples": ["تطبيق قواعد الإعلان", "تطبيق أحكام التقادم"],
            "exercises": ["ما القانون الذي يحكم الحلول؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_inheritance_transfer_286_to_300():
    """المواد 286-300: انتقال الالتزام بالوفاة"""
    st.markdown("#### 👥 المواد 286-300: انتقال الالتزام بالوفاة")
    
    articles = [
        {
            "number": "286",
            "text": "تنتقل الالتزامات إلى ورثة المدين.",
            "explanation": "انتقال الالتزامات بالوفاة - إلى الورثة",
            "concepts": ["انتقال الالتزامات", "الورثة", "الوفاة", "الميراث"],
            "examples": ["ديون على التركة", "التزامات تعاقدية"],
            "exercises": ["من يتحمل الالتزامات بعد وفاة المدين؟"]
        },
        {
            "number": "287",
            "text": "لا تنتقل الالتزامات الشخصية المحضة.",
            "explanation": "استثناء الالتزامات الشخصية - عدم انتقالها بالوفاة",
            "concepts": ["الالتزامات الشخصية", "عدم الانتقال", "الاستثناء", "المحضة"],
            "examples": ["التزام فني", "التزام أدبي", "التزام مرتبط بمهارة"],
            "exercises": ["هل تنتقل جميع الالتزامات بالوفاة؟"]
        },
        {
            "number": "288",
            "text": "ينتقل الالتزام بكل ما فيه من خصائص.",
            "explanation": "انتقال الالتزام بكامل خصائصه - كما كان على المورث",
            "concepts": ["الخصائص", "الانتقال الكامل", "المورث", "بنفس الشروط"],
            "examples": ["نفس الشروط", "نفس الآجال", "نفس الضمانات"],
            "exercises": ["كيف ينتقل الالتزام بالوفاة؟"]
        },
        {
            "number": "289",
            "text": "إذا تعدد الورثة توزع الالتزامات عليهم بنسبة أنصبتهم.",
            "explanation": "توزيع الالتزامات - حسب أنصبة الورثة في التركة",
            "concepts": ["توزيع الالتزامات", "أنصبة الورثة", "النسبة", "التركة"],
            "examples": ["توزيع الديون على الورثة", "مسؤولية كل وارث بنسبة حصته"],
            "exercises": ["كيف توزع الالتزامات على الورثة؟"]
        },
        {
            "number": "290",
            "text": "لا يسأل الورثة إلا في حدود أنصبتهم في التركة.",
            "explanation": "مسؤولية الورثة المحدودة - بالحدود التي حصلوا عليها",
            "concepts": ["مسؤولية محدودة", "حدود الأنصبة", "التركة", "الورثة"],
            "examples": ["وريث بنسبة 30% يسأل بنفس النسبة", "لا مسؤولية beyond الحصة"],
            "exercises": ["ما مدى مسؤولية الورثة عن الالتزامات؟"]
        },
        {
            "number": "291",
            "text": "يسأل الورثة بالتضامن عن ديون التركة.",
            "explanation": "التضامن بين الورثة - في تحمل ديون التركة",
            "concepts": ["التضامن بين الورثة", "ديون التركة", "المسؤولية المتضامنة"],
            "examples": ["تضامن الورثة في سداد الديون", "مسؤولية جماعية"],
            "exercises": ["هل يكون الورثة متضامنين في الالتزامات؟"]
        },
        {
            "number": "292",
            "text": "لل دائن التركة الحق في المطالبة بأي وارث.",
            "explanation": "حق الدائن - المطالبة بأي وارث بالتنفيذ",
            "concepts": ["حق الدائن", "المطالبة بأي وارث", "التنفيذ", "الخيار"],
            "examples": ["مطالبة وارث معين", "توجيه الإنذار لأي وارث"],
            "exercises": ["كيف يمكن للدائن المطالبة بحقه؟"]
        },
        {
            "number": "293",
            "text": "إذا وفى أحد الورثة أكثر من نصيبه فله الرجوع على الباقين.",
            "explanation": "حق الرجوع بين الورثة - لمن وفى أكثر من حصته",
            "concepts": ["حق الرجوع", "الورثة", "الوفاء الزائد", "النصيب"],
            "examples": ["وارث يسدد ديناً كاملاً", "دفع يتجاوز الحصة"],
            "exercises": ["ما حق الوريث الذي يوفي أكثر من نصيبه؟"]
        },
        {
            "number": "294",
            "text": "ينتقل إلى الورثة حق الرجوع للمورث.",
            "explanation": "انتقال حق الرجوع - حقوق المورث في الرجوع تنتقل للورثة",
            "concepts": ["انتقال حق الرجوع", "المورث", "الورثة", "الحقوق"],
            "examples": ["حق الرجوع للكفيل", "حق المطالبة بالتعويض"],
            "exercises": ["هل تنتقل حقوق الرجوع إلى الورثة؟"]
        },
        {
            "number": "295",
            "text": "تنتقل إلى الورثة الدعاوى الناشئة عن الالتزام.",
            "explanation": "انتقال الدعاوى - كل الدعاوى المتعلقة بالالتزام",
            "concepts": ["انتقال الدعاوى", "الدعاوى الناشئة", "الورثة", "المتابعة"],
            "examples": ["دعوى التنفيذ", "دعوى التعويض", "دعوى الفسخ"],
            "exercises": ["هل تنتقل الدعاوى إلى الورثة؟"]
        },
        {
            "number": "296",
            "text": "لا تنتقل إلى الورثة الصفات الشخصية للمورث.",
            "explanation": "استثناء الصفات الشخصية - عدم انتقال الصفات المرتبطة بشخص المورث",
            "concepts": ["الصفات الشخصية", "عدم الانتقال", "الاستثناء", "الشخصية"],
            "examples": ["الصفة المهنية", "الخبرة الشخصية", "المهارات الفردية"],
            "exercises": ["هل تنتقل الصفات الشخصية إلى الورثة؟"]
        },
        {
            "number": "297",
            "text": "ينتقل الالتزام من وقت الوفاة.",
            "explanation": "توقيت الانتقال - من تاريخ الوفاة",
            "concepts": ["وقت الوفاة", "التوقيت", "السريان", "التاريخ"],
            "examples": ["من تاريخ الوفاة", "من وقت opening التركة"],
            "exercises": ["من أي تاريخ ينتقل الالتزام إلى الورثة؟"]
        },
        {
            "number": "298",
            "text": "يسري على الورثة ما كان يسري على المورث.",
            "explanation": "استمرارية الأحكام - نفس القواعد التي كانت تطبق على المورث",
            "concepts": ["استمرارية الأحكام", "نفس القواعد", "المورث", "الورثة"],
            "examples": ["نفس شروط العقد", "نفس آجال السداد", "نفس الضمانات"],
            "exercises": ["ما القانون الذي يحكم الورثة؟"]
        },
        {
            "number": "299",
            "text": "يمكن للورثة التنازل عن التركة.",
            "explanation": "حق التنازل - إمكانية تنازل الورثة عن التركة",
            "concepts": ["التنازل عن التركة", "حق التنازل", "الرفض", "التخلي"],
            "examples": ["تنازل كتابي", "رفض الميراث", "التخلي عن الحقوق"],
            "exercises": ["هل يمكن للورثة التنازل عن التركة؟"]
        },
        {
            "number": "300",
            "text": "تسري على انتقال الالتزام بالوفاة أحكام الميراث ما لم يوجد نص مخالف.",
            "explanation": "التطبيق - أحكام قانون الميراث على انتقال الالتزامات",
            "concepts": ["قانون الميراث", "التطبيق", "النصوص المخالفة", "الأحوال الشخصية"],
            "examples": ["تطبيق أنصبة الميراث", "تطبيق قواعد الوصية"],
            "exercises": ["ما القانون الذي يحكم انتقال الالتزام بالوفاة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")                                    
# ==========================
# 🤝 الكتاب الثالث: العقود (301-600)
# ==========================

def show_book_3_contracts():
    """الكتاب الثالث: العقود - جميع المواد من 301 إلى 600"""
    
    st.markdown("""
    <div class="section-header">
        <h2>🤝 الكتاب الثالث: العقود</h2>
        <p>المواد 301-600 - الأحكام الخاصة بأنواع العقود المختلفة</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات الأبواب الرئيسية للكتاب الثالث
    contract_books = st.tabs([
        "📘 الباب 1: الأحكام العامة (301-350)",
        "💰 الباب 2: عقد البيع (351-450)", 
        "🏠 الباب 3: عقد الإيجار (451-550)",
        "🛠️ الباب 4: عقد المقاولة (551-600)"
    ])

    with contract_books[0]:
        show_general_contract_provisions_301_to_350()
    with contract_books[1]:
        show_sale_contract_351_to_450()
    with contract_books[2]:
        show_lease_contract_451_to_550()
    with contract_books[3]:
        show_contracting_contract_551_to_600()

# ==========================
# 📘 الباب 1: الأحكام العامة للعقود (301-350)
# ==========================

def show_general_contract_provisions_301_to_350():
    """عرض المواد 301-350: الأحكام العامة للعقود"""
    
    st.markdown("### 📘 الباب الأول: الأحكام العامة للعقود (المواد 301-350)")
    
    general_tabs = st.tabs([
        "📝 تعريف العقد (301-310)",
        "🔄 أركان العقد (311-330)", 
        "⚖️ آثار العقد (331-350)"
    ])
    
    with general_tabs[0]:
        show_contract_definition_301_to_310()
    with general_tabs[1]:
        show_contract_elements_311_to_330()
    with general_tabs[2]:
        show_contract_effects_331_to_350()

def show_contract_definition_301_to_310():
    """المواد 301-310: تعريف العcontract وأنواعه"""
    st.markdown("#### 📝 المواد 301-310: تعريف العقد وأنواعه")
    
    articles = [
        {
            "number": "301",
            "text": "العقد هو ارتباط الإرادة بين طرفين أو أكثر على إنشاء التزام أو نقله أو تعديله أو إنهائه.",
            "explanation": "التعريف القانوني للعقد - ارتباط الإرادات لإنشاء آثار قانونية",
            "concepts": ["تعريف العقد", "ارتباط الإرادة", "الطرفان", "الآثار القانونية"],
            "examples": ["عقد البيع", "عقد الإيجار", "عقد العمل"],
            "exercises": ["ما هو التعريف القانوني للعقد؟"]
        },
        {
            "number": "302",
            "text": "يكون العقد ملزماً للطرفين إذا كان كل منهما قد التزم بشيء مقابل التزام الآخر.",
            "explanation": "العقد الملزم للجانبين - التزامات متقابلة بين الطرفين",
            "concepts": ["العقد الملزم للجانبين", "الالتزامات المتقابلة", "المقابل", "التنفيذ المتبادل"],
            "examples": ["عقد البيع (تسليم مقابل ثمن)", "عقد الإيجار (منفعة مقابل أجر)"],
            "exercises": ["ما هو العقد الملزم للجانبين؟"]
        },
        {
            "number": "303",
            "text": "يكون العقد gratuit إذا لم يكن هناك مقابل للالتزام.",
            "explanation": "العقد المجاني - بدون مقابل مادي",
            "concepts": ["العقد المجاني", "بدون مقابل", "التبرع", "الهبة"],
            "examples": ["عقد الهبة", "عقد القرض بدون فائدة", "الوصية"],
            "exercises": ["ما هو العقد المجاني؟"]
        },
        {
            "number": "304",
            "text": "يكون العقد معاوضة إذا كان هناك مقابل للالتزام.",
            "explanation": "العقد المعوض - وجود مقابل مادي للالتزام",
            "concepts": ["العقد المعوض", "المقابل", "المعاملة", "الثمن"],
            "examples": ["عقد البيع", "عقد الإيجار", "عقد المقاولة"],
            "exercises": ["ما هو العقد المعوض؟"]
        },
        {
            "number": "305",
            "text": "يكون العقد رضائياً إذا تم بالإرادة فقط دون استلزام شكل معين.",
            "explanation": "العقد الرضائي - يكتمل بالتراضي دون شكل محدد",
            "concepts": ["العقد الرضائي", "التراضي", "عدم الشكلية", "الإرادة"],
            "examples": ["عقد البيع الرضائي", "عقد الإيجار الشفهي"],
            "exercises": ["ما هو العقد الرضائي؟"]
        },
        {
            "number": "306",
            "text": "يكون العقد عينياً إذا استلزم تسليم الشيء.",
            "explanation": "العقد العيني - يشترط التسليم الفعلي للشيء",
            "concepts": ["العقد العيني", "التسليم", "الاستلزام", "العين"],
            "examples": ["عقد القرض", "عقد الوديعة", "عقد الرهن"],
            "exercises": ["ما هو العقد العيني؟"]
        },
        {
            "number": "307",
            "text": "يكون العقد شكلياً إذا استلزم شكل معين لانعقاده.",
            "explanation": "العقد الشكلي - يشترط شكل محدد لانعقاده",
            "concepts": ["العقد الشكلي", "الشكل", "الاستلزام", "الكتابة", "التسجيل"],
            "examples": ["عقد بيع العقار", "عقد الشركة", "عقد الزواج"],
            "exercises": ["ما هو العقد الشكلي؟"]
        },
        {
            "number": "308",
            "text": "يكون العقد محدداً إذا تم الاتفاق على جميع عناصره.",
            "explanation": "العقد المحدد - اكتمال جميع العناصر عند التعاقد",
            "concepts": ["العقد المحدد", "العناصر", "الاكتمال", "التفصيل"],
            "examples": ["عقد بيع بمواصفات محددة", "عقد إيجار بمدة معينة"],
            "exercises": ["ما هو العقد المحدد؟"]
        },
        {
            "number": "309",
            "text": "يكون العقد زمنياً إذا استمر لمدة معينة.",
            "explanation": "العقد الزمني - مرتبط بمدة زمنية محددة",
            "concepts": ["العقد الزمني", "المدة", "الاستمرارية", "التوقيت"],
            "examples": ["عقد الإيجار", "عقد العمل", "عقد التوريد"],
            "exercises": ["ما هو العقد الزمني؟"]
        },
        {
            "number": "310",
            "text": "تسري على العقود الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أحكام الالتزامات", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم العقود؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_contract_elements_311_to_330():
    """المواد 311-330: أركان العقد"""
    st.markdown("#### 🔄 المواد 311-330: أركان العقد")
    
    articles = [
        {
            "number": "311",
            "text": "أركان العقد هي التراضي والمحل والسبب.",
            "explanation": "الأركان الأساسية للعقد - الثلاثة أركان اللازمة لانعقاده",
            "concepts": ["أركان العقد", "التراضي", "المحل", "السبب"],
            "examples": ["القبول والعرض", "السلعة المبيعة", "الغاية من العقد"],
            "exercises": ["ما هي أركان العقد؟"]
        },
        {
            "number": "312",
            "text": "التراضي هو تطابق الإرادتين على إنشاء الأثر القانوني.",
            "explanation": "التراضي - توافق إرادة الطرفين على نفس المحل",
            "concepts": ["التراضي", "تطابق الإرادة", "القبول", "العرض"],
            "examples": ["عرض بيع وقبول شراء", "إيجاب وقبول في عقد الإيجار"],
            "exercises": ["ما هو التراضي؟"]
        },
        {
            "number": "313",
            "text": "يتم التراضي بالإيجاب والقبول.",
            "explanation": "طريقة التراضي - بالإيجاب من أحد الطرفين والقبول من الآخر",
            "concepts": ["الإيجاب", "القبول", "طريقة التراضي", "التوافق"],
            "examples": ["عرض سعر وقبول به", "طلب خدمة وتقديمها"],
            "exercises": ["كيف يتم التراضي؟"]
        },
        {
            "number": "314",
            "text": "الإيجاب هو التعبير عن الإرادة الموجة للغير لعقد معين.",
            "explanation": "الإيجاب - التعبير الأول عن الرغبة في التعاقد",
            "concepts": ["الإيجاب", "التعبير عن الإرادة", "الموجه للغير", "العرض"],
            "examples": ["عرض بيع سلعة", "طلب شراء بأجل", "عرض تأجير عقار"],
            "exercises": ["ما هو الإيجاب؟"]
        },
        {
            "number": "315",
            "text": "القبول هو التعبير عن موافقة الموجه إليه الإيجاب.",
            "explanation": "القبول - الموافقة على الإيجاب المقدم",
            "concepts": ["القبول", "الموافقة", "الموجه إليه", "التعبير"],
            "examples": ["قبول عرض البيع", "موافقة على شروط الإيجار", "قبول السعر"],
            "exercises": ["ما هو القبول؟"]
        },
        {
            "number": "316",
            "text": "يكون الإيجاب ملزماً إذا حدد مدة للقبول.",
            "explanation": "الإيجاب الملزم - عندما يحدد مدة للقبول يصبح ملزماً خلالها",
            "concepts": ["الإيجاب الملزم", "المدة", "الالتزام", "الحد الزمني"],
            "examples": ["عرض ساري لمدة أسبوع", "طلب يحدد وقت القبول"],
            "exercises": ["متى يكون الإيجاب ملزماً؟"]
        },
        {
            "number": "317",
            "text": "يسقط الإيجاب بوفاة الموجب أو فقدانه الأهلية.",
            "explanation": "سقوط الإيجاب - بالوفاة أو فقدان الأهلية",
            "concepts": ["سقوط الإيجاب", "الوفاة", "فقدان الأهلية", "الانتهاء"],
            "examples": ["وفاة الموجب قبل القبول", "حجر على الموجب"],
            "exercises": ["متى يسقط الإيجاب؟"]
        },
        {
            "number": "318",
            "text": "المحل هو الشيء الذي يرد عليه العقد.",
            "explanation": "محل العقد - الموضوع الذي ينصب عليه العقد",
            "concepts": ["محل العقد", "الشيء", "الموضوع", "المضمون"],
            "examples": ["السلعة في البيع", "العمل في المقاولة", "المنفعة في الإيجار"],
            "exercises": ["ما هو محل العقد؟"]
        },
        {
            "number": "319",
            "text": "يجب أن يكون المحل موجوداً أو قابلاً للوجود.",
            "explanation": "شرط الوجود أو إمكانية الوجود - في المحل",
            "concepts": ["الوجود", "القابلية للوجود", "الشرط", "المستقبل"],
            "examples": ["سلعة موجودة حالياً", "محصول مستقبلي", "منتج تحت التصنيع"],
            "exercises": ["ما شروط المحل؟"]
        },
        {
            "number": "320",
            "text": "يجب أن يكون المحل معيناً أو قابلاً للتعيين.",
            "explanation": "التعيين أو قابلية التعيين - في المحل",
            "concepts": ["التعيين", "القابلية للتعيين", "التحديد", "المعرفة"],
            "examples": ["سلعة محددة بالوصف", "نوع معين من البضائع", "مواصفات محددة"],
            "exercises": ["ما شرط تعيين المحل؟"]
        },
        {
            "number": "321",
            "text": "يجب أن يكون المحل مشروعاً.",
            "explanation": "مشروعية المحل - عدم مخالفته للنظام العام أو الآداب",
            "concepts": ["المشروعية", "النظام العام", "الآداب", "عدم المخالفة"],
            "examples": ["سلعة قانونية", "عمل مشروع", "خدمة مسموح بها"],
            "exercises": ["ما شرط مشروعية المحل؟"]
        },
        {
            "number": "322",
            "text": "السبب هو الغاية التي يقصدها المتعاقد من العقد.",
            "explanation": "سبب العقد - الدافع أو الغاية من إبرام العقد",
            "concepts": ["السبب", "الغاية", "القصد", "الدافع"],
            "examples": ["الشراء للاستعمال", "التأجير للسكن", "المقاولة للبناء"],
            "exercises": ["ما هو سبب العقد؟"]
        },
        {
            "number": "323",
            "text": "يجب أن يكون السبب مشروعاً.",
            "explanation": "مشروعية السبب - عدم مخالفة الغاية للنظام العام",
            "concepts": ["مشروعية السبب", "الغاية المشروعة", "عدم المخالفة", "القصد المشروع"],
            "examples": ["شراء للاستخدام الشخصي", "تأجير للسكن العائلي"],
            "exercises": ["ما شرط مشروعية السبب؟"]
        },
        {
            "number": "324",
            "text": "إذا تخلف أحد الأركان كان العقد باطلاً.",
            "explanation": "بطلان العقد - عند تخلف أي ركن من الأركان",
            "concepts": ["البطلان", "تخلف الأركان", "الانعدام", "عدم الانعقاد"],
            "examples": ["عدم التراضي", "محل غير مشروع", "سبب غير مشروع"],
            "exercises": ["ما أثر تخلف أحد أركان العقد؟"]
        },
        {
            "number": "325",
            "text": "يكون البطلان مطلقاً إذا تعلق بالنظام العام.",
            "explanation": "البطلان المطلق - عندما يتعلق الأمر بالنظام العام",
            "concepts": ["البطلان المطلق", "النظام العام", "الحقوق العامة", "الملاءمة"],
            "examples": ["عقد على مخدرات", "عقد للدعارة", "اتجار غير قانوني"],
            "exercises": ["ما هو البطلان المطلق؟"]
        },
        {
            "number": "326",
            "text": "يكون البطلان نسبياً إذا كان لحماية مصلحة خاصة.",
            "explanation": "البطلان النسبي - لحماية طرف معين كالقاصر",
            "concepts": ["البطلان النسبي", "الحماية", "المصلحة الخاصة", "القاصر"],
            "examples": ["عقد مع قاصر", "عقد تم بالإكراه", "عقد وقع فيه غلط"],
            "exercises": ["ما هو البطلان النسبي؟"]
        },
        {
            "number": "327",
            "text": "يسقط الحق في التمسك بالبطلان النسبي بتقادم أربع سنوات.",
            "explanation": "تقادم البطلان النسبي - سقوط الحق بعد 4 سنوات",
            "concepts": ["تقادم البطلان", "أربع سنوات", "سقوط الحق", "المدة"],
            "examples": ["انقضاء المدة على عقد القاصر", "تقادم دعوى الإبطال"],
            "exercises": ["متى يسقط حق التمسك بالبطلان النسبي؟"]
        },
        {
            "number": "328",
            "text": "يمكن إجازة العقد الباطل بإرادة منفردة.",
            "explanation": "إجازة العقد الباطل - بالتأييد اللاحق",
            "concepts": ["الإجازة", "الإرادة المنفردة", "التأييد", "التصديق"],
            "examples": ["إجازة عقد القاصر بعد البلوغ", "تصديق العقد الفاسد"],
            "exercises": ["كيمكن معالجة العقد الباطل؟"]
        },
        {
            "number": "329",
            "text": "إذا بطل العقد وجب على كل طرف رد ما تسلمه.",
            "explanation": "آثار البطلان - الرد المتبادل",
            "concepts": ["آثار البطلان", "الرد المتبادل", "الإعادة", "الاسترداد"],
            "examples": ["رد الثمن ورد السلعة", "إعادة المبلغ والمقابل"],
            "exercises": ["ما آثار بطلان العقد؟"]
        },
        {
            "number": "330",
            "text": "تسري على أركان العقد الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق قواعد التراضي", "تطبيق شروط المحل"],
            "exercises": ["ما القانون الذي يحكم أركان العقد؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_contract_effects_331_to_350():
    """المواد 331-350: آثار العقد"""
    st.markdown("#### ⚖️ المواد 331-350: آثار العقد")
    
    articles = [
        {
            "number": "331",
            "text": "العقد شريعة المتعاقدين.",
            "explanation": "مبدأ سلطان الإرادة - العقد هو القانون الذي يحكم الطرفين",
            "concepts": ["شريعة المتعاقدين", "سلطان الإرادة", "الالتزام", "القدسية"],
            "examples": ["الالتزام بالشروط المتفق عليها", "تنفيذ البنود العقدية"],
            "exercises": ["ما معنى العقد شريعة المتعاقدين؟"]
        },
        {
            "number": "332",
            "text": "يلتزم المتعاقدان بما ورد في العقد وبما يقتضيه القانون والعرف والعدالة.",
            "explanation": "مدى الالتزام - النص العقدي والقانون والعرف والعدالة",
            "concepts": ["مدى الالتزام", "النص العقدي", "القانون", "العرف", "العدالة"],
            "examples": ["التزامات صريحة", "التزامات ضمنية", "مقتضيات العدالة"],
            "exercises": ["ما مدى الالتزام بالعقد؟"]
        },
        {
            "number": "333",
            "text": "يترتب على العقد أثره من وقت إبرامه.",
            "explanation": "فورية آثار العقد - من وقت الإبرام",
            "concepts": ["فورية الآثار", "وقت الإبرام", "النفاذ", "السريان"],
            "examples": ["الالتزام فور التوقيع", "النفاذ من تاريخ العقد"],
            "exercises": ["من أي وقت تترتب آثار العقد؟"]
        },
        {
            "number": "334",
            "text": "يسري العقد في حق المتعاقدين وخلفهم العام.",
            "explanation": "سريان العقد - على الأطراف وخلفائهم العامين",
            "concepts": ["سريان العقد", "المتعاقدون", "الخلف العام", "الورثة"],
            "examples": ["انتقال الالتزامات للورثة", "سريان العقد على الخلف"],
            "exercises": ["على من يسري العقد؟"]
        },
        {
            "number": "335",
            "text": "لا يسري العقد في حق الغير.",
            "explanation": "عدم سريان العقد على الغير - مبدأ نسبية العقود",
            "concepts": ["عدم السريان", "الغير", "نسبية العقود", "الطرفية"],
            "examples": ["عقد بين أ وب لا يلزم ج", "اتفاق لا يؤثر على غير الأطراف"],
            "exercises": ["هل يسري العقد على الغير؟"]
        },
        {
            "number": "336",
            "text": "يمكن أن ينشئ العقد حقاً للغير.",
            "explanation": "استثناء - إمكانية إنشاء حق للغير بالعقد",
            "concepts": ["حق الغير", "الاستثناء", "الإنشاء", "الوصية"],
            "examples": ["عقد لصالح الغير", "الوصية", "التأمين لصالح آخر"],
            "exercises": ["متى ينشئ العقد حقاً للغير؟"]
        },
        {
            "number": "337",
            "text": "يجب تنفيذ العقد بحسن نية.",
            "explanation": "مبدأ حسن النية - في تنفيذ الالتزامات العقدية",
            "concepts": ["حسن النية", "التنفيذ", "الأمانة", "الشفافية"],
            "examples": ["التنفيذ الأمين", "الابتعاد عن الغش", "المرونة في التنفيذ"],
            "exercises": ["كيف يجب تنفيذ العقد؟"]
        },
        {
            "number": "338",
            "text": "تفسر الشروط الغامضة لمصلحة المدين.",
            "explanation": "تفسير الشروط - لمصلحة المدين عند الغموض",
            "concepts": ["تفسير الشروط", "الغموض", "مصلحة المدين", "التفسير الضيق"],
            "examples": ["شرط غامض يفسر لمصلحة المدين", "بند غير واضح"],
            "exercises": ["كيف تفسر الشروط الغامضة؟"]
        },
        {
            "number": "339",
            "text": "تفسر العقود حسب ما قصد المتعاقدان.",
            "explanation": "تفسير حسب القصد - الاعتماد على النية الحقيقية",
            "concepts": ["تفسير العقود", "القصد", "النية", "الإرادة الباطنة"],
            "examples": ["تفسير حسب القصد المشترك", "الاعتماد على النية الحقيقية"],
            "exercises": ["كيف تفسر العقود؟"]
        },
        {
            "number": "340",
            "text": "إذا تعذر تفسير العcontract بالنصوص يفسر according to العرف.",
            "explanation": "التفسير بالعرف - عند تعذر التفسير بالنصوص",
            "concepts": ["التفسير بالعرف", "تعذر التفسير", "العرف", "العادة"],
            "examples": ["تفسير حسب الأعراف التجارية", "الاعتماد على الممارسات السائدة"],
            "exercises": ["كيف يفسر العقد عند تعذر تفسيره بالنصوص؟"]
        },
        {
            "number": "341",
            "text": "تكمل المحكمة نواقص العقد حسبما يقضي به القانون والعرف والعدالة.",
            "explanation": "تكميل العقد - سد النقص باللجوء للقانون والعرف والعدالة",
            "concepts": ["تكميل العقد", "النواقص", "المحكمة", "العدالة"],
            "examples": ["تحديد الآجال غير المحددة", "تكميل البنود الناقصة"],
            "exercises": ["من يكمل نواقص العقد؟"]
        },
        {
            "number": "342",
            "text": "لا يجوز للقاضي أن يعدل في العقود بحجة تحقيق العدالة.",
            "explanation": "منع تعديل العقود - عدم جواز التعديل بدعوى العدالة",
            "concepts": ["منع التعديل", "العدالة", "سلطة القاضي", "الحدود"],
            "examples": ["لا يجوز تغيير الشروط", "منع تعديل الأسعار"],
            "exercises": ["هل يجوز للقاضي تعديل العقد؟"]
        },
        {
            "number": "343",
            "text": "يجوز للقاضي أن يعدل في الشروط إذا أصبحت مجحفة due to ظروف طارئة.",
            "explanation": "استثناء الظروف الطارئة - جواز التعديل للشروط المجحفة",
            "concepts": ["الظروف الطارئة", "التعديل", "الإجحاف", "الاستثناء"],
            "examples": ["أزمة اقتصادية", "تغير ظروف السوق", "كوارث طبيعية"],
            "exercises": ["متى يجوز للقاضي تعديل العقد؟"]
        },
        {
            "number": "344",
            "text": "إذا استحال التنفيذ سقط الالتزام.",
            "explanation": "سقوط الالتزام - بالاستحالة الكلية للتنفيذ",
            "concepts": ["استحالة التنفيذ", "سقوط الالتزام", "الهلاك", "الفناء"],
            "examples": ["هلاك السلعة", "تدمير محل العقد", "استحالة مطلقة"],
            "exercises": ["ما أثر استحالة التنفيذ؟"]
        },
        {
            "number": "345",
            "text": "إذا كانت الاستحالة جزئية سقط الالتزام بالنسبة للجزء المستحيل.",
            "explanation": "الاستحالة الجزئية - سقوط جزئي للالتزام",
            "concepts": ["الاستحالة الجزئية", "السقوط الجزئي", "الجزء المستحيل"],
            "examples": ["تلف جزء من المبيع", "هلاك جزء من العقار"],
            "exercises": ["ما حكم الاستحالة الجزئية؟"]
        },
        {
            "number": "346",
            "text": "إذا أخل أحد المتعاقدين بالتزامه جاز للطرف الآخر المطالبة بالتنفيذ أو الفسخ.",
            "explanation": "جزاء الإخلال - الخيار بين التنفيذ والفسخ",
            "concepts": ["الإخلال", "الفسخ", "التنفيذ", "الخيار"],
            "examples": ["عدم التسليم", "عدم الدفع", "التأخير في التنفيذ"],
            "exercises": ["ماذا يفعل الطرف عند إخلال الآخر؟"]
        },
        {
            "number": "347",
            "text": "يكون الفسخ بحكم القضاء أو باتفاق الطرفين.",
            "explanation": "طرق الفسخ - قضائي أو اتفاقي",
            "concepts": ["الفسخ القضائي", "الفسخ الاتفاقي", "الطرق", "الإرادة"],
            "examples": ["حكم قضائي", "اتفاق كتابي", "إرادة منفردة حسب العقد"],
            "exercises": ["كيف يتم الفسخ؟"]
        },
        {
            "number": "348",
            "text": "إذا تم الفسخ وجب على كل طرف رد ما تسلمه.",
            "explanation": "آثار الفسخ - الرد المتبادل",
            "concepts": ["آثار الفسخ", "الرد المتبادل", "الإعادة", "الاسترداد"],
            "examples": ["رد السلعة ورد الثمن", "إعادة العين والمقابل"],
            "exercises": ["ما آثار الفسخ؟"]
        },
        {
            "number": "349",
            "text": "يجوز الجمع بين الفسخ والتعويض.",
            "explanation": "الجمع بين الجزاءات - الفسخ مع التعويض",
            "concepts": ["الجمع", "الفسخ", "التعويض", "الجزاءات"],
            "examples": ["فسخ مع تعويض عن الضرر", "رد مع تعويض عن الخسارة"],
            "exercises": ["هل يجوز الجمع بين الفسخ والتعويض؟"]
        },
        {
            "number": "350",
            "text": "تسري على آثار العقد الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق قواعد الالتزامات", "تطبيق أحكام التعويض"],
            "exercises": ["ما القانون الذي يحكم آثار العقد؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

# ==========================
# 💰 الباب 2: عقد البيع (351-450)
# ==========================

def show_sale_contract_351_to_450():
    """عرض المواد 351-450: عقد البيع"""
    
    st.markdown("### 💰 الباب الثاني: عقد البيع (المواد 351-450)")
    
    sale_tabs = st.tabs([
        "📦 أحكام البيع (351-380)",
        "💰 الثمن والتسليم (381-410)", 
        "🛡️ الضمان (411-430)",
        "📝 انقضاء البيع (431-450)"
    ])
    
    with sale_tabs[0]:
        show_sale_provisions_351_to_380()
    with sale_tabs[1]:
        show_price_delivery_381_to_410()
    with sale_tabs[2]:
        show_sale_guarantee_411_to_430()
    with sale_tabs[3]:
        show_sale_termination_431_to_450()

def show_sale_provisions_351_to_380():
    """المواد 351-380: أحكام عقد البيع"""
    st.markdown("#### 📦 المواد 351-380: أحكام عقد البيع")
    
    articles = [
        {
            "number": "351",
            "text": "البيع عقد يلتزم به البائع بأن ينقل للمشتري ملكية شيء أو حق آخر في مقابل ثمن نقدي.",
            "explanation": "تعريف عقد البيع - نقل الملكية مقابل ثمن نقدي",
            "concepts": ["تعريف البيع", "نقل الملكية", "الثمن النقدي", "البائع", "المشتري"],
            "examples": ["بيع عقار", "بيع سيارة", "بيع بضاعة"],
            "exercises": ["ما هو تعريف عقد البيع؟"]
        },
        {
            "number": "352",
            "text": "يتم البيع بمجرد التراضي على المبيع والثمن.",
            "explanation": "انعقاد البيع - بالتراضي على العناصر الأساسية",
            "concepts": ["انعقاد البيع", "التراضي", "المبيع", "الثمن"],
            "examples": ["الاتفاق على السلعة والسعر", "القبول بعد العرض"],
            "exercises": ["كيف ينعقد عقد البيع؟"]
        },
        {
            "number": "353",
            "text": "يشترط في المبيع أن يكون موجوداً أو قابلاً للوجود.",
            "explanation": "شرط المبيع - الوجود أو إمكانية الوجود",
            "concepts": ["شرط المبيع", "الوجود", "القابلية للوجود", "المستقبل"],
            "examples": ["سلعة موجودة", "محصول مستقبلي", "منتج تحت التصنيع"],
            "exercises": ["ما شروط المبيع؟"]
        },
        {
            "number": "354",
            "text": "يجب أن يكون المبيع معيناً أو قابلاً للتعيين.",
            "explanation": "تعيين المبيع - تحديده أو إمكانية تحديده",
            "concepts": ["تعيين المبيع", "التحديد", "القابلية للتعيين", "الوصف"],
            "examples": ["سلعة محددة", "نوع معين", "مواصفات محددة"],
            "exercises": ["ما شرط تعيين المبيع؟"]
        },
        {
            "number": "355",
            "text": "يجب أن يكون المبيع قابلاً للتعامل فيه.",
            "explanation": "قابلية التعامل - جواز التصرف في المبيع قانوناً",
            "concepts": ["قابلية التعامل", "الجواز القانوني", "المشروعية", "عدم الحظر"],
            "examples": ["سلعة مسموح بيعها", "أموال قابلة للتملك"],
            "exercises": ["ما شرط قابلية التعامل في المبيع؟"]
        },
        {
            "number": "356",
            "text": "يكون الثمن نقدياً.",
            "explanation": "طبيعة الثمن - يجب أن يكون نقدياً",
            "concepts": ["الثمن النقدي", "المقابل", "النقود", "العملة"],
            "examples": ["دفع بالدينار", "سداد بالدولار", "ثمن نقدي"],
            "exercises": ["ما طبيعة الثمن في البيع؟"]
        },
        {
            "number": "357",
            "text": "يجب أن يكون الثمن معيناً أو قابلاً للتعيين.",
            "explanation": "تعيين الثمن - تحديده أو إمكانية تحديده",
            "concepts": ["تعيين الثمن", "التحديد", "القابلية للتعيين", "السعر"],
            "examples": ["ثمن محدد", "سعر حسب السوق", "تحديد لاحق"],
            "exercises": ["ما شرط تعيين الثمن؟"]
        },
        {
            "number": "358",
            "text": "إذا لم يكن الثمن معيناً اعتبر الثمن القيمة الحقيقية.",
            "explanation": "الثمن الافتراضي - القيمة الحقيقية عند عدم التعيين",
            "concepts": ["الثمن الافتراضي", "القيمة الحقيقية", "عدم التعيين", "التقدير"],
            "examples": ["تحديد القيمة السوقية", "التقويم العادل"],
            "exercises": ["ماذا عند عدم تعيين الثمن؟"]
        },
        {
            "number": "359",
            "text": "ينقل البيع ملكية المبيع من وقت انعقاد العقد.",
            "explanation": "نقل الملكية - من وقت انعقاد العقد لا التسليم",
            "concepts": ["نقل الملكية", "وقت الانعقاد", "الملكية", "الانتقال"],
            "examples": ["تملك من وقت العقد", "الانتقال فور الاتفاق"],
            "exercises": ["متى تنتقل ملكية المبيع؟"]
        },
        {
            "number": "360",
            "text": "ينتقل to the buyer مخاطر المبيع من وقت انعقاد العقد.",
            "explanation": "انتقال المخاطر - من وقت انعقاد العقد",
            "concepts": ["انتقال المخاطر", "وقت الانعقاد", "الهلاك", "التلف"],
            "examples": ["هلاك المبيع بعد العقد", "تلف السلعة قبل التسليم"],
            "exercises": ["متى تنتقل مخاطر المبيع؟"]
        },
        {
            "number": "361",
            "text": "يلتزم البائع بتسليم المبيع.",
            "explanation": "التزام البائع - بالتسليم للمشتري",
            "concepts": ["التزام البائع", "التسليم", "التسلم", "التجهيز"],
            "examples": ["تسليم السلعة", "تسليم العقار", "تسليم المستندات"],
            "exercises": ["ما التزام البائع الأساسي؟"]
        },
        {
            "number": "362",
            "text": "يكون التسليم في المكان المتفق عليه أو في محل إقامة البائع.",
            "explanation": "مكان التسليم - حسب الاتفاق أو domicilio البائع",
            "concepts": ["مكان التسليم", "الاتفاق", "محل الإقامة", "البائع"],
            "examples": ["التسليم في المتجر", "التسليم في domicilio البائع"],
            "exercises": ["أين يتم تسليم المبيع؟"]
        },
        {
            "number": "363",
            "text": "يكون التسليم في الوقت المتفق عليه أو فوراً.",
            "explanation": "زمان التسليم - حسب الاتفاق أو فوراً",
            "concepts": ["زمان التسليم", "الاتفاق", "الفورية", "التوقيت"],
            "examples": ["تسليم فوري", "تسليم في تاريخ محدد", "تسليم خلال مدة"],
            "exercises": ["متى يجب تسليم المبيع؟"]
        },
        {
            "number": "364",
            "text": "يلتزم البائع بتسليم المبيع بكامل توابعه.",
            "explanation": "تسليم التوابع - كل ما يلحق بالمبيع من توابع",
            "concepts": ["تسليم التوابع", "اللواحق", "المرفقات", "المستلزمات"],
            "examples": ["تسليم ملحقات السيارة", "تسليم مستندات العقار"],
            "exercises": ["ما الذي يجب تسليمه مع المبيع؟"]
        },
        {
            "number": "365",
            "text": "يلتزم البائع بتسليم المبيع بالصفة المتفق عليها.",
            "explanation": "تسليم بالصفة - حسب المواصفات المتفق عليها",
            "concepts": ["تسليم بالصفة", "المواصفات", "المتفق عليه", "الجودة"],
            "examples": ["تسليم بمواصفات محددة", "تسليم بنوعية معينة"],
            "exercises": ["كيف يجب تسليم المبيع؟"]
        },
        {
            "number": "366",
            "text": "يلتزم المشتري بدفع الثمن.",
            "explanation": "التزام المشتري - بدفع الثمن المتفق عليه",
            "concepts": ["التزام المشتري", "دفع الثمن", "السداد", "المقابل"],
            "examples": ["دفع الثمن نقداً", "السداد في الأجل", "الوفاء بالثمن"],
            "exercises": ["ما التزام المشتري الأساسي؟"]
        },
        {
            "number": "367",
            "text": "يكون دفع الثمن في المكان المتفق عليه أو في محل إقامة البائع.",
            "explanation": "مكان دفع الثمن - حسب الاتفاق أو domicilio البائع",
            "concepts": ["مكان الدفع", "الاتفاق", "محل الإقامة", "البائع"],
            "examples": ["الدفع في المتجر", "الدفع في domicilio البائع"],
            "exercises": ["أين يجب دفع الثمن؟"]
        },
        {
            "number": "368",
            "text": "يكون دفع الثمن في الوقت المتفق عليه أو عند التسليم.",
            "explanation": "زمان دفع الثمن - حسب الاتفاق أو عند التسليم",
            "concepts": ["زمان الدفع", "الاتفاق", "عند التسليم", "التوقيت"],
            "examples": ["الدفع عند الاستلام", "الدفع آجلاً", "الدفع على دفعات"],
            "exercises": ["متى يجب دفع الثمن؟"]
        },
        {
            "number": "369",
            "text": "إذا تأخر المشتري في دفع الثمن جاز للبائع المطالبة به مع الفوائد.",
            "explanation": "جزاء تأخر الدفع - المطالبة بالثمن مع فوائد التأخير",
            "concepts": ["تأخر الدفع", "الفوائد", "المطالبة", "التأخير"],
            "examples": ["مطالبة بالثمن مع فوائد", "تعويض عن التأخير"],
            "exercises": ["ماذا عند تأخر المشتري في الدفع؟"]
        },
        {
            "number": "370",
            "text": "إذا لم يدفع المشتري الثمن جاز للبائع الامتناع عن التسليم.",
            "explanation": "حق الامتناع - للبائع عند عدم دفع الثمن",
            "concepts": ["حق الامتناع", "عدم الدفع", "البائع", "التسليم"],
            "examples": ["امتناع عن تسليم السلعة", "رفض التسليم بدون سداد"],
            "exercises": ["متى يجوز للبائع الامتناع عن التسليم؟"]
        },
        {
            "number": "371",
            "text": "إذا لم يسلم البائع المبيع جاز للمشتري المطالبة بالتسليم أو الفسخ.",
            "explanation": "جزاء عدم التسليم - الخيار بين المطالبة بالتسليم أو الفسخ",
            "concepts": ["عدم التسليم", "المطالبة بالتسليم", "الفسخ", "الخيار"],
            "examples": ["مطالبة بتسليم السلعة", "طلب فسخ العقد"],
            "exercises": ["ماذا عند عدم تسليم البائع؟"]
        },
        {
            "number": "372",
            "text": "إذا كان المبيع معيناً بذاته فالهلاك ينهي العقد.",
            "explanation": "هلاك المبيع المعين - انتهاء العقد بهلاكه",
            "concepts": ["هلاك المبيع", "المعين بذاته", "انتهاء العقد", "الاستحالة"],
            "examples": ["هلاك السلعة المحددة", "تلف العقار المعين"],
            "exercises": ["ما أثر هلاك المبيع المعين بذاته؟"]
        },
        {
            "number": "373",
            "text": "إذا كان المبيع معيناً بنوعه لم ينه الهلاك العقد.",
            "explanation": "هلاك المبيع المعين بنوعه - لا ينهي العقد",
            "concepts": ["المعين بنوعه", "عدم انتهاء العقد", "استمرارية الالتزام"],
            "examples": ["هلاك جزء من البضاعة", "تلف عينات من النوع"],
            "exercises": ["ما أثر هلاك المبيع المعين بنوعه؟"]
        },
        {
            "number": "374",
            "text": "يجوز البيع with retention of ownership حتى سداد الثمن.",
            "explanation": "البيع مع حفظ الملكية - حتى السداد الكامل",
            "concepts": ["حفظ الملكية", "حتى السداد", "الشرط الجزائي", "الضمان"],
            "examples": ["البيع بالتقسيط مع حفظ الملكية", "التسليم مع بقاء الملكية"],
            "exercises": ["ما هو البيع مع حفظ الملكية؟"]
        },
        {
            "number": "375",
            "text": "يجوز البيع with right of redemption.",
            "explanation": "البيع مع حق الرجوع - إمكانية استعادة المبيع",
            "concepts": ["حق الرجوع", "الاسترداد", "الشرط", "الإعادة"],
            "examples": ["بيع مع شرط استرداد", "بيع الخيار"],
            "exercises": ["ما هو البيع مع حق الرجوع؟"]
        },
        {
            "number": "376",
            "text": "يجوز بيع الشيء المستقبل.",
            "explanation": "بيع المستقبل - الشيء الذي سيوجد في المستقبل",
            "concepts": ["بيع المستقبل", "الشيء المستقبلي", "المحصول", "الإنتاج"],
            "examples": ["بيع المحصول المستقبلي", "بيع الإنتاج القادم"],
            "exercises": ["هل يجوز بيع الشيء المستقبلي؟"]
        },
        {
            "number": "377",
            "text": "يجوز بيع الحق.",
            "explanation": "بيع الحقوق - التصرف في الحقوق المعنوية",
            "concepts": ["بيع الحقوق", "الحق المعنوي", "الملكية الفكرية", "الامتياز"],
            "examples": ["بيع براءة اختراع", "بيع علامة تجارية", "بيع حق انتفاع"],
            "exercises": ["هل يجوز بيع الحقوق؟"]
        },
        {
            "number": "378",
            "text": "لا يجوز بيع ما لا يجوز التعامل فيه.",
            "explanation": "منع بيع ما لا يجوز التعامل فيه - المحظورات القانونية",
            "concepts": ["منع البيع", "عدم جواز التعامل", "المحظورات", "المخدرات"],
            "examples": ["بيع المخدرات", "بيع الأسلحة غير المرخصة"],
            "exercises": ["ما الذي لا يجوز بيعه؟"]
        },
        {
            "number": "379",
            "text": "يسري على عقد البيع الأحكام العامة للعقود.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "العقود", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أركان العقد", "تطبيق آثار العقد"],
            "exercises": ["ما القانون الذي يحكم عقد البيع؟"]
        },
        {
            "number": "380",
            "text": "تسري على عقد البيع الأحكام الخاصة ما لم تتعارض مع طبيعته.",
            "explanation": "الأحكام الخاصة - القواعد المخصصة للبيع",
            "concepts": ["الأحكام الخاصة", "الطبيعة", "عدم التعارض", "الخصوصية"],
            "examples": ["أحكام الضمان", "أحكام التسليم", "أحكام الثمن"],
            "exercises": ["ما مكان الأحكام الخاصة في عقد البيع؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
def show_price_delivery_381_to_410():
    """المواد 381-410: الثمن والتسليم في عقد البيع"""
    st.markdown("#### 💰 المواد 381-410: الثمن والتسليم في عقد البيع")
    
    articles = [
        {
            "number": "381",
            "text": "إذا لم يتم تحديد الثمن في العقد اعتبر الثمن هو القيمة السوقية للمبيع وقت البيع.",
            "explanation": "الثمن الافتراضي - القيمة السوقية عند عدم التحديد",
            "concepts": ["الثمن الافتراضي", "القيمة السوقية", "وقت البيع", "التقدير"],
            "examples": ["تحديد سعر السوق", "التقويم العادل", "السعر السائد"],
            "exercises": ["كيف يتم تحديد الثمن عند عدم الاتفاق عليه؟"]
        },
        {
            "number": "382",
            "text": "إذا اتفق على أن يحدد الثمن شخص ثالث فلتحديده يكون ملزماً ما لم يكن فيه غبن فاحش.",
            "explanation": "تحديد الثمن بواسطة شخص ثالث - يكون ملزماً إلا في حالات الغبن الفاحش",
            "concepts": ["الشخص الثالث", "التحديد", "الغبن الفاحش", "الإلزام"],
            "examples": ["خبير تقييم", "محكم متفق عليه", "مثمن معتمد"],
            "exercises": ["ما حكم تحديد الثمن بواسطة شخص ثالث؟"]
        },
        {
            "number": "383",
            "text": "إذا تعذر على الشخص الثالث التحديد اعتبر العقد كأن لم يكن.",
            "explanation": "تعذر التحديد - انعدام العقد عند استحالة تحديد الثمن",
            "concepts": ["تعذر التحديد", "انعدام العقد", "الاستحالة", "البطلان"],
            "examples": ["رفض الخبير التحديد", "استحالة التقويم", "تعذر التقييم"],
            "exercises": ["ماذا عند تعذر تحديد الثمن من الشخص الثالث؟"]
        },
        {
            "number": "384",
            "text": "يجوز أن يكون الثمن محدداً بشرط.",
            "explanation": "الثمن المشروط - إمكانية ربط الثمن بشرط معين",
            "concepts": ["الثمن المشروط", "الربط", "الشرط", "التوقف"],
            "examples": ["ثمن مرتبط بسعر السوق", "سعر حسب الجودة", "قيمة حسب النتائج"],
            "exercises": ["هل يجوز أن يكون الثمن مشروطاً؟"]
        },
        {
            "number": "385",
            "text": "إذا اتفق على ثمن إجمالي لعدة أشياء ولم يذكر ثمن كل واحد منها اعتبر الثمن موزعاً عليها بنسب متساوية.",
            "explanation": "توزيع الثمن الإجمالي - بالتساوي عند عدم التحديد",
            "concepts": ["الثمن الإجمالي", "التوزيع", "النسب المتساوية", "عدة أشياء"],
            "examples": ["بيع مجموعة سلع بسعر إجمالي", "شراء عدة عقارات بسعر واحد"],
            "exercises": ["كيف يوزع الثمن الإجمالي لعدة أشياء؟"]
        },
        {
            "number": "386",
            "text": "يلتزم البائع بتسليم المبيع في الحالة التي كان عليها وقت البيع.",
            "explanation": "حالة المبيع - الحالة التي كان عليها وقت انعقاد العقد",
            "concepts": ["حالة المبيع", "وقت البيع", "الحالة الأصلية", "المحافظة"],
            "examples": ["تسليم بنفس الجودة", "المحافظة على المواصفات", "منع التدهور"],
            "exercises": ["بأي حالة يجب تسليم المبيع؟"]
        },
        {
            "number": "387",
            "text": "يشمل التسليم تسليم جميع ملحقات المبيع وتوابعيه.",
            "explanation": "التسليم الشامل - كل الملحقات والتوابع",
            "concepts": ["التسليم الشامل", "الملحقات", "التوابع", "المرفقات"],
            "examples": ["تسليم مستندات السيارة", "تسليم ملحقات العقار", "تسليم الضمانات"],
            "exercises": ["ما الذي يشمل تسليم المبيع؟"]
        },
        {
            "number": "388",
            "text": "إذا هلك المبيع قبل التسليم بسبب لا دخل للبائع فيه سقط الالتزام بالتسليم.",
            "explanation": "هلاك المبيع - سقوط الالتزام بالتسليم في الهلاك غير المسبب",
            "concepts": ["هلاك المبيع", "سبب أجنبي", "سقوط الالتزام", "القوة القاهرة"],
            "examples": ["هلاك بسبب كارثة طبيعية", "تلف بسبب حادث غير متوقع"],
            "exercises": ["ما أثر هلاك المبيع قبل التسليم بسبب أجنبي؟"]
        },
        {
            "number": "389",
            "text": "إذا هلك المبيع بعد التسليم تحمل المشتري الهلاك.",
            "explanation": "هلاك ما بعد التسليم - يتحمله المشتري",
            "concepts": ["هلاك بعد التسليم", "تحمل المشتري", "انتقال المخاطر", "التسليم"],
            "examples": ["تلف بعد الاستلام", "هلاك بعد نقل الملكية"],
            "exercises": ["من يتحمل هلاك المبيع بعد التسليم؟"]
        },
        {
            "number": "390",
            "text": "يعتبر التسليم قد تم بمجرد وضع المبيع تحت تصرف المشتري.",
            "explanation": "تمام التسليم - بوضع المبيع تحت التصرف",
            "concepts": ["تمام التسليم", "وضع تحت التصرف", "الاستلام", "التسلم"],
            "examples": ["تسليم في domicilio المشتري", "وضع في المستودع", "تسليم للموصل"],
            "exercises": ["متى يعتبر التسليم تاماً؟"]
        },
        {
            "number": "391",
            "text": "إذا كان التسليم في مكان غير محل إقامة البائع تحمل المشتري مصاريف النقل.",
            "explanation": "مصاريف النقل - يتحملها المشتري عند التسليم خارج domicilio البائع",
            "concepts": ["مصاريف النقل", "المشتري", "مكان التسليم", "التكلفة"],
            "examples": ["تكاليف الشحن", "مصاريف النقل", "رسوم التوصيل"],
            "exercises": ["من يتحمل مصاريف نقل المبيع؟"]
        },
        {
            "number": "392",
            "text": "يلتزم البائع بتسليم المبيع مع جميع مستنداته.",
            "explanation": "تسليم المستندات - كل المستندات المتعلقة بالمبيع",
            "concepts": ["تسليم المستندات", "المستندات", "الأوراق", "الوثائق"],
            "examples": ["سند الملكية", "شهادة المنشأ", "كتالوج التشغيل"],
            "exercises": ["ما التزام البائع regarding المستندات؟"]
        },
        {
            "number": "393",
            "text": "إذا تأخر البائع في التسليم جاز للمشتري المطالبة به أو فسخ العقد.",
            "explanation": "جزاء تأخر التسليم - الخيار بين المطالبة أو الفسخ",
            "concepts": ["تأخر التسليم", "المطالبة", "الفسخ", "الخيار"],
            "examples": ["مطالبة بتسليم عاجل", "طلب فسخ للتأخير", "تعويض عن الضرر"],
            "exercises": ["ماذا عند تأخر البائع في التسليم؟"]
        },
        {
            "number": "394",
            "text": "يكون للمشتري أجل معقول للمطالبة بالتسليم قبل اللجوء إلى الفسخ.",
            "explanation": "الأجل المعقول - فترة معقولة قبل التوجه للفسخ",
            "concepts": ["الأجل المعقول", "المهلة", "الإنذار", "المهلة القانونية"],
            "examples": ["إنذار بتسليم خلال أسبوع", "مهلة 15 يوم للمطالبة"],
            "exercises": ["ما الإجراء قبل اللجوء لفسخ العقد؟"]
        },
        {
            "number": "395",
            "text": "إذا كان المبيع عقاراً وجب تسليمه مع تخلي البائع عنه.",
            "explanation": "تسليم العقار - بالتخلي الفعلي عنه",
            "concepts": ["تسليم العقار", "التخلي", "الإخلاء", "التفرغ"],
            "examples": ["تسليم مفاتيح العقار", "إخلاء المبنى", "التفرغ للمشتري"],
            "exercises": ["كيف يتم تسليم العقار؟"]
        },
        {
            "number": "396",
            "text": "يسلم العقار مع ما فيه من منشآت ومرافق.",
            "explanation": "تسليم منشآت العقار - كل المرافق والمنشآت",
            "concepts": ["منشآت العقار", "المرافق", "الملحقات", "التجهيزات"],
            "examples": ["تسليم شبكات المياه", "تسليم التجهيزات الثابتة", "تسليم المرافق"],
            "exercises": ["ما الذي يشمل تسليم العقار؟"]
        },
        {
            "number": "397",
            "text": "إذا كان المبيع منقولاً وجب تسليمه فعلياً.",
            "explanation": "تسليم المنقول - بالتسليم الفعلي والمادي",
            "concepts": ["تسليم المنقول", "التسليم الفعلي", "المادي", "التسلم"],
            "examples": ["تسليم السيارة", "تسليم البضاعة", "تسليم الأثاث"],
            "exercises": ["كيف يتم تسليم المنقول؟"]
        },
        {
            "number": "398",
            "text": "يجوز تسليم المبيع على دفعات إذا اتفق على ذلك.",
            "explanation": "التسليم على دفعات - حسب الاتفاق بين الطرفين",
            "concepts": ["التسليم على دفعات", "الدفعات", "الاتفاق", "التقسيط"],
            "examples": ["تسليم كميات متفرقة", "تسليم حسب الطلبات", "تسليم تدريجي"],
            "exercises": ["هل يجوز التسليم على دفعات؟"]
        },
        {
            "number": "399",
            "text": "إذا تأخر المشتري في استلام المبيع تحمل مصاريف الحفظ.",
            "explanation": "تأخر الاستلام - يتحمل المشتري مصاريف الحفظ",
            "concepts": ["تأخر الاستلام", "مصاريف الحفظ", "المشتري", "التخزين"],
            "examples": ["تكاليف المستودع", "مصاريف الحراسة", "رسوم التخزين"],
            "exercises": ["من يتحمل مصاريف الحفظ عند تأخر الاستلام؟"]
        },
        {
            "number": "400",
            "text": "يعتبر المشتري متأخراً في الاستلام إذا لم يستلم المبيع في الوقت المتفق عليه.",
            "explanation": "التأخر في الاستلام - بعد الميعاد المتفق عليه",
            "concepts": ["التأخر في الاستلام", "الميعاد المتفق", "الموعد", "التأخير"],
            "examples": ["عدم الاستلام في التاريخ المحدد", "تأخر عن موعد التسليم"],
            "exercises": ["متى يعتبر المشتري متأخراً في الاستلام؟"]
        },
        {
            "number": "401",
            "text": "إذا لم يستلم المشتري المبيع جاز للبائع بيعه وأخذ الثمن مع التعويض.",
            "explanation": "بيع المبيع - للبائع حق بيعه وأخذ مستحقاته",
            "concepts": ["بيع المبيع", "أخذ الثمن", "التعويض", "البيع الجبري"],
            "examples": ["بيع في المزاد", "بيع بسعر السوق", "استرداد المستحقات"],
            "exercises": ["ماذا يفعل البائع إذا لم يستلم المشتري المبيع؟"]
        },
        {
            "number": "402",
            "text": "يكون البيع بعد إنذار المشتري بموعد معقول.",
            "explanation": "شرط الإنذار - ضرورة إنذار المشتري قبل البيع",
            "concepts": ["الإنذار", "الموعد المعقول", "المهلة", "الإشعار"],
            "examples": ["إنذار كتابي", "إشعار قبل 15 يوم", "تحذير نهائي"],
            "exercises": ["ما الشرط قبل بيع البائع للمبيع؟"]
        },
        {
            "number": "403",
            "text": "يلتزم البائع بإشعار المشتري بموعد ومكان البيع.",
            "explanation": "إشعار البيع - إعلام المشتري بظروف البيع",
            "concepts": ["إشعار البيع", "الموعد", "المكان", "الإعلام"],
            "examples": ["إشعار بالمزاد", "إعلام بزمن البيع", "تبليغ بمكان البيع"],
            "exercises": ["ما التزام البائع قبل بيع المبيع؟"]
        },
        {
            "number": "404",
            "text": "إذا بيع المبيع بأقل من الثمن تحمل المشتري الفرق.",
            "explanation": "الفرق في الثمن - يتحمله المشتري عند البيع بسعر أقل",
            "concepts": ["الفرق في الثمن", "التحمل", "المشتري", "السعر الأقل"],
            "examples": ["بيع بسعر مخفض", "فارق السعر", "تعويض الفرق"],
            "exercises": ["من يتحمل الفرق إذا بيع المبيع بسعر أقل؟"]
        },
        {
            "number": "405",
            "text": "إذا بيع المبيع بأكثر من الثمن كان الزائد للبائع.",
            "explanation": "الزائد في الثمن - يكون من حق البائع",
            "concepts": ["الزائد في الثمن", "حق البائع", "الربح", "الفائض"],
            "examples": ["بيع بسعر أعلى", "ربح إضافي", "فائض القيمة"],
            "exercises": ["من يحصل على الزائد إذا بيع المبيع بسعر أعلى؟"]
        },
        {
            "number": "406",
            "text": "يجوز للبائع حبس المبيع حتى استلام الثمن.",
            "explanation": "حق الحبس - للبائع حتى سداد الثمن",
            "concepts": ["حق الحبس", "حبس المبيع", "حتى السداد", "الضمان"],
            "examples": ["الامتناع عن التسليم حتى الدفع", "حبس البضاعة", "الاحتفاظ بالسلعة"],
            "exercises": ["هل يجوز للبائع حبس المبيع؟"]
        },
        {
            "number": "407",
            "text": "يسقط حق الحبس إذا أعطي البائع أجلاً للثمن.",
            "explanation": "سقوط حق الحبس - عند منح أجل للثمن",
            "concepts": ["سقوط حق الحبس", "منح الأجل", "التسليف", "الائتمان"],
            "examples": ["بيع بالأجل", "تقسيط الثمن", "تمويل المشتري"],
            "exercises": ["متى يسقط حق البائع في الحبس؟"]
        },
        {
            "number": "408",
            "text": "إذا تعدد المشترون كانوا متضامنين في دفع الثمن.",
            "explanation": "تعدد المشترين - التضامن في دفع الثمن",
            "concepts": ["تعدد المشترين", "التضامن", "دفع الثمن", "المسؤولية المتضامنة"],
            "examples": ["شركاء في الشراء", "عدة مشترين لعقار", "تضامن في السداد"],
            "exercises": ["ما حكم تعدد المشترين؟"]
        },
        {
            "number": "409",
            "text": "يكون الثمن مستحقاً عند التسليم ما لم يتفق على خلاف ذلك.",
            "explanation": "استحقاق الثمن - عند التسليم ما لم يوجد اتفاق مخالف",
            "concepts": ["استحقاق الثمن", "وقت التسليم", "الاتفاق المخالف", "الاستحقاق"],
            "examples": ["الدفع عند الاستلام", "سداد بعد التسليم", "دفع مقدم"],
            "exercises": ["متى يستحق الثمن؟"]
        },
        {
            "number": "410",
            "text": "تسري على الثمن والتسليم أحكام الالتزامات النقدية والعينية.",
            "explanation": "الأحكام العامة - تطبيق قواعد الالتزامات النقدية والعينية",
            "concepts": ["الالتزامات النقدية", "الالتزامات العينية", "التطبيق", "القواعد العامة"],
            "examples": ["تطبيق أحكام وفاء النقود", "تطبيق قواعد التسليم"],
            "exercises": ["ما القانون الذي يحكم الثمن والتسليم؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_sale_guarantee_411_to_430():
    """المواد 411-430: الضمان في عقد البيع"""
    st.markdown("#### 🛡️ المواد 411-430: الضمان في عقد البيع")
    
    articles = [
        {
            "number": "411",
            "text": "يضمن البائع للمشتري الاستحقاق والخلو من العيوب.",
            "explanation": "الضمان المزدوج - ضمان الاستحقاق وخلو المبيع من العيوب",
            "concepts": ["الضمان", "الاستحقاق", "الخلو من العيوب", "الضمان المزدوج"],
            "examples": ["ضمان الملكية", "ضمان الجودة", "ضمان عدم الاستحقاق"],
            "exercises": ["ما أنواع الضمان التي يتحملها البائع؟"]
        },
        {
            "number": "412",
            "text": "يضمن البائع أن المبيع غير مستحق للغير.",
            "explanation": "ضمان الاستحقاق - ضمان أن المبيع لا توجد عليه حقوق للغير",
            "concepts": ["ضمان الاستحقاق", "حقوق الغير", "المنازعة", "المطالبة"],
            "examples": ["ضمان عدم وجود رهن", "ضمان عدم وجود شركاء", "ضمان الملكية الكاملة"],
            "exercises": ["ما معنى ضمان الاستحقاق؟"]
        },
        {
            "number": "413",
            "text": "إذا استحق المبيع كله أو بعضه للغير كان للمشتري الخيار بين فسخ العقد أو استرداد جزء من الثمن.",
            "explanation": "جزاء الاستحقاق - الخيار بين الفسخ أو تخفيض الثمن",
            "concepts": ["استحقاق المبيع", "الفسخ", "تخفيض الثمن", "الخيار"],
            "examples": ["استحقاق كلي", "استحقاق جزئي", "منازعة في الملكية"],
            "exercises": ["ماذا عند استحقاق المبيع للغير؟"]
        },
        {
            "number": "414",
            "text": "يضمن البائع أن المبيع خال من العيوب الخفية.",
            "explanation": "ضمان العيوب الخفية - العيوب التي لا يمكن اكتشافها بالفحص المعتاد",
            "concepts": ["العيوب الخفية", "الفحص المعتاد", "الخفي", "الاستكشاف"],
            "examples": ["عيب في الماكينة", "خلل في الأساسات", "تلف داخلي"],
            "exercises": ["ما هي العيوب التي يضمنها البائع؟"]
        },
        {
            "number": "415",
            "text": "العيب الخفي هو الذي يكون موجوداً وقت البيع ولا يمكن للمشتري اكتشافه بالفحص المعتاد.",
            "explanation": "تعريف العيب الخفي - موجود وقت البيع وغير مكتشف بالفحص العادي",
            "concepts": ["تعريف العيب الخفي", "وقت البيع", "الفحص المعتاد", "عدم الاكتشاف"],
            "examples": ["عيب في التصنيع", "خلل قديم", "تلف سابق"],
            "exercises": ["ما هو العيب الخفي؟"]
        },
        {
            "number": "416",
            "text": "إذا ظهر عيب خفي كان للمشتري الخيار بين فسخ العقد أو تخفيض الثمن.",
            "explanation": "جزاء العيب الخفي - الخيار بين الفسخ أو تخفيض الثمن",
            "concepts": ["ظهور العيب", "الفسخ", "تخفيض الثمن", "الخيار"],
            "examples": ["اكتشاف عيب بعد التسليم", "ظهور خلل أثناء الاستخدام"],
            "exercises": ["ماذا عند ظهور عيب خفي؟"]
        },
        {
            "number": "417",
            "text": "يسقط حق المشتري في الضمان إذا كان عالماً بالعيب وقت البيع.",
            "explanation": "سقوط حق الضمان - عند علم المشتري بالعيب",
            "concepts": ["سقوط الحق", "العلم بالعيب", "وقت البيع", "المعلومية"],
            "examples": ["شراء مع علم بالخلل", "شراء سلعة مستعملة معيبة"],
            "exercises": ["متى يسقط حق المشتري في الضمان؟"]
        },
        {
            "number": "418",
            "text": "يسقط حق المشتري في الضمان إذا امتنع عن الفحص مع إتاحة الفرصة له.",
            "explanation": "سقوط الحق بالامتناع - عند امتناع المشتري عن الفحص المتاح",
            "concepts": ["الامتناع عن الفحص", "إتاحة الفرصة", "السقوط", "الإهمال"],
            "examples": ["رفض فحص السلعة", "عدم الاستفادة من فرصة المعاينة"],
            "exercises": ["هل يسقط حق الضمان بالامتناع عن الفحص؟"]
        },
        {
            "number": "419",
            "text": "يجب على المشتري إشعار البائع بالعيب خلال مدة معقولة من اكتشافه.",
            "explanation": "إشعار البائع - خلال مدة معقولة من اكتشاف العيب",
            "concepts": ["إشعار البائع", "المدة المعقولة", "الاكتشاف", "الإخطار"],
            "examples": ["إشعار خلال أسبوع", "تبليغ فوري", "إنذار بعد الاكتشاف"],
            "exercises": ["ما التزام المشتري عند اكتشاف العيب؟"]
        },
        {
            "number": "420",
            "text": "تسقط دعوى الضمان بمضي سنة من تسليم المبيع.",
            "explanation": "تقادم دعوى الضمان - سنة من تاريخ التسليم",
            "concepts": ["تقادم الدعوى", "سنة واحدة", "تاريخ التسليم", "السقوط"],
            "examples": ["انقضاء سنة من الاستلام", "تقادم بعد 12 شهر"],
            "exercises": ["متى تسقط دعوى الضمان؟"]
        },
        {
            "number": "421",
            "text": "لا يسري التقادم على العيوب التي يتعمد البائع إخفاءها.",
            "explanation": "استثناء التقادم - في حالات الغش والتعمد",
            "concepts": ["استثناء التقادم", "التعمد", "الإخفاء", "الغش"],
            "examples": ["إخفاء متعمد للعيب", "تضليل المشتري", "غش في البيع"],
            "exercises": ["هل تسقط دعوى الضمان في حالات الغش؟"]
        },
        {
            "number": "422",
            "text": "يضمن البائع للمشتري السلامة من العيوب لمدة ستة أشهر في الحيوانات.",
            "explanation": "ضمان الحيوانات - مدة ستة أشهر للسلامة من العيوب",
            "concepts": ["ضمان الحيوانات", "ستة أشهر", "السلامة", "الصحة"],
            "examples": ["ضمان صحة الحيوان", "سلامة من الأمراض", "ضمان الخلو من العيوب"],
            "exercises": ["ما مدة ضمان الحيوانات؟"]
        },
        {
            "number": "423",
            "text": "إذا هلك المبيع due to عيب خفي كان الهلاك على البائع.",
            "explanation": "هلاك due to عيب - يتحمله البائع",
            "concepts": ["هلاك due to عيب", "تحمل البائع", "العيب الخفي", "المسؤولية"],
            "examples": ["تلف due to خلل تصنيع", "هلاك due to عيب قديم"],
            "exercises": ["من يتحمل هلاك المبيع due to عيب خفي؟"]
        },
        {
            "number": "424",
            "text": "يجوز الاتفاق على إسقاط الضمان أو تقييده.",
            "explanation": "الاتفاق على الضمان - إمكانية الإسقاط أو التقييد",
            "concepts": ["الاتفاق على الضمان", "الإسقاط", "التقييد", "الشرط"],
            "examples": ["شرط إسقاط الضمان", "تقييد مدة الضمان", "اتفاق على حدود المسؤولية"],
            "exercises": ["هل يجوز الاتفاق على إسقاط الضمان؟"]
        },
        {
            "number": "425",
            "text": "لا يجوز إسقاط الضمان عن العيوب التي تعمد البائع إخفاءها.",
            "explanation": "منع إسقاط الضمان - في حالات التعمد والإخفاء",
            "concepts": ["منع الإسقاط", "التعمد", "الإخفاء", "الغش"],
            "examples": ["لا سقوط للضمان في الغش", "عدم جواز الإسقاط في التعمد"],
            "exercises": ["متى لا يجوز إسقاط الضمان؟"]
        },
        {
            "number": "426",
            "text": "يضمن البائع للمشتري الصفات المتفق عليها.",
            "explanation": "ضمان الصفات - الالتزام بالصفات المتفق عليها",
            "concepts": ["ضمان الصفات", "الصفات المتفق عليها", "المواصفات", "المتطلبات"],
            "examples": ["ضمان المواصفات الفنية", "التزام بالجودة المتفق عليها"],
            "exercises": ["ما معنى ضمان الصفات؟"]
        },
        {
            "number": "427",
            "text": "إذا تخلفت الصفات المتفق عليها جاز للمشتري المطالبة بالتنفيذ أو التعويض.",
            "explanation": "جزاء تخلف الصفات - الخيار بين التنفيذ أو التعويض",
            "concepts": ["تخلف الصفات", "المطالبة بالتنفيذ", "التعويض", "الخيار"],
            "examples": ["مطالبة بالتوافق مع المواصفات", "طلب تعويض عن عدم المطابقة"],
            "exercises": ["ماذا عند تخلف الصفات المتفق عليها؟"]
        },
        {
            "number": "428",
            "text": "يضمن البائع للمشتري أن المبيع صالح للاستعمال المقصود.",
            "explanation": "ضمان الصلاحية - الصلاحية للاستعمال المعتاد",
            "concepts": ["ضمان الصلاحية", "الاستعمال المقصود", "الغرض", "الاستخدام"],
            "examples": ["صلاحية العقار للسكن", "ملاءمة الآلة للعمل", "مناسبة السلعة للاستخدام"],
            "exercises": ["ما معنى ضمان الصلاحية؟"]
        },
        {
            "number": "429",
            "text": "إذا لم يكن المبيع صالحاً للاستعمال المقصود جاز للمشتري فسخ العقد.",
            "explanation": "جزاء عدم الصلاحية - حق المشتري في الفسخ",
            "concepts": ["عدم الصلاحية", "الفسخ", "حق المشتري", "عدم الملاءمة"],
            "examples": ["عقار غير صالح للسكن", "آلة لا تعمل بشكل صحيح"],
            "exercises": ["ماذا عند عدم صلاحية المبيع للاستعمال المقصود؟"]
        },
        {
            "number": "430",
            "text": "تسري على الضمان أحكام المسؤولية العقدية.",
            "explanation": "الأحكام العامة - تطبيق قواعد المسؤولية العقدية",
            "concepts": ["المسؤولية العقدية", "التطبيق", "القواعد العامة", "الضمان"],
            "examples": ["تطبيق أحكام التعويض", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم الضمان؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_sale_termination_431_to_450():
    """المواد 431-450: انقضاء عقد البيع"""
    st.markdown("#### 📝 المواد 431-450: انقضاء عقد البيع")
    
    articles = [
        {
            "number": "431",
            "text": "ينقضي عقد البيع بالوفاء من الطرفين.",
            "explanation": "انقضاء البيع - بالوفاء الكامل من البائع والمشتري",
            "concepts": ["انقضاء البيع", "الوفاء", "التنفيذ", "الإبراء"],
            "examples": ["تسليم المبيع ودفع الثمن", "إتمام التنفيذ"],
            "exercises": ["كيف ينقضي عقد البيع؟"]
        },
        {
            "number": "432",
            "text": "ينقضي عقد البيع بالفسخ.",
            "explanation": "انقضاء البيع بالفسخ - بالإرادة أو بحكم القضاء",
            "concepts": ["الفسخ", "انقضاء البيع", "الإرادة", "القضاء"],
            "examples": ["فسخ لعدم التسليم", "فسخ لعدم الدفع", "فسخ للعيب"],
            "exercises": ["هل ينقضي البيع بالفسخ؟"]
        },
        {
            "number": "433",
            "text": "ينقضي عقد البيع بهلاك المبيع المعين بذاته.",
            "explanation": "انقضاء البيع بالهلاك - للمبيع المعين بذاته",
            "concepts": ["هلاك المبيع", "المعين بذاته", "انقضاء البيع", "الاستحالة"],
            "examples": ["هلاك السلعة المحددة", "تلف العقار المعين"],
            "exercises": ["متى ينقضي البيع بهلاك المبيع؟"]
        },
        {
            "number": "434",
            "text": "ينقضي عقد البيع بتحقق الشرط الفاسخ.",
            "explanation": "انقضاء البيع بالشرط الفاسخ - عند تحقق الشرط المنهي",
            "concepts": ["الشرط الفاسخ", "تحقق الشرط", "انقضاء البيع", "الشرط المنهي"],
            "examples": ["شرط فاسخ في العقد", "تحقق الشرط الإنهائي"],
            "exercises": ["كيف ينقضي البيع بالشرط الفاسخ؟"]
        },
        {
            "number": "435",
            "text": "ينقضي عقد البيع بالإبراء.",
            "explanation": "انقضاء البيع بالإبراء - تنازل أحد الطرفين عن حقه",
            "concepts": ["الإبراء", "تنازل", "انقضاء البيع", "التخلي"],
            "examples": ["تنازل المشتري عن حقه", "إبراء البائع للدين"],
            "exercises": ["هل ينقضي البيع بالإبراء؟"]
        },
        {
            "number": "436",
            "text": "ينقضي عقد البيع بالمقاصة.",
            "explanation": "انقضاء البيع بالمقاصة - بين دينين متقابلين",
            "concepts": ["المقاصة", "الدينان المتقابلان", "انقضاء البيع", "التلاقي"],
            "examples": ["مقاصة بين ثمن البيع ودين آخر", "تقابل الالتزامات"],
            "exercises": ["كيف ينقضي البيع بالمقاصة؟"]
        },
        {
            "number": "437",
            "text": "ينقضي عقد البيع بالتقادم.",
            "explanation": "انقضاء البيع بالتقادم - سقوط الحقوق بانقضاء المدة",
            "concepts": ["التقادم", "سقوط الحقوق", "انقضاء البيع", "انقضاء المدة"],
            "examples": ["تقادم حق المطالبة", "سقوط الدعوى"],
            "exercises": ["هل ينقضي البيع بالتقادم؟"]
        },
        {
            "number": "438",
            "text": "إذا انقضى عقد البيع وجب على كل طرف رد ما تسلمه.",
            "explanation": "آثار الانقضاء - الرد المتبادل",
            "concepts": ["آثار الانقضاء", "الرد المتبادل", "الإعادة", "الاسترداد"],
            "examples": ["رد المبيع ورد الثمن", "إعادة ما تم تسلمه"],
            "exercises": ["ما آثار انقضاء عقد البيع؟"]
        },
        {
            "number": "439",
            "text": "إذا تعذر رد المبيع بعينه ردت قيمته.",
            "explanation": "الرد بالقيمة - عند تعذر رد العين",
            "concepts": ["الرد بالقيمة", "تعذر الرد", "القيمة", "التعويض"],
            "examples": ["تلف المبيع", "استهلاك السلعة", "عدم إمكانية الإعادة"],
            "exercises": ["ماذا عند تعذر رد المبيع بعينه؟"]
        },
        {
            "number": "440",
            "text": "يجب رد fruits المستحقة من وقت الانقضاء.",
            "explanation": "رد الثمار - المنافع المستحقة بعد الانقضاء",
            "concepts": ["رد الثمار", "المنافع", "المستحقات", "العوائد"],
            "examples": ["إيجار الفترة بعد الانقضاء", "أرباح الأسهم", "إيرادات العقار"],
            "exercises": ["ما حكم الثمار بعد انقضاء البيع؟"]
        },
        {
            "number": "441",
            "text": "ينقضي عقد البيع بفسخه من أحد الطرفين.",
            "explanation": "الفسخ الإرادي - من أحد الطرفين حسب الاتفاق",
            "concepts": ["الفسخ الإرادي", "أحد الطرفين", "الاتفاق", "الإرادة"],
            "examples": ["فسخ حسب الشرط", "إنهاء بالإرادة المنفردة"],
            "exercises": ["كيف ينقضي البيع بالفسخ الإرادي؟"]
        },
        {
            "number": "442",
            "text": "ينقضي عقد البيع بحكم القضاء.",
            "explanation": "الفسخ القضائي - بحكم من المحكمة",
            "concepts": ["الفسخ القضائي", "حكم القضاء", "المحكمة", "القرار"],
            "examples": ["حكم بفسخ العقد", "قرار قضائي بالإنهاء"],
            "exercises": ["كيف ينقضي البيع بالفسخ القضائي؟"]
        },
        {
            "number": "443",
            "text": "إذا انقضى البيع سقطت كل التبعات الملحقة به.",
            "explanation": "سقوط التبعات - بانقضاء العقد الأصلي",
            "concepts": ["سقوط التبعات", "التبعيات", "الانقضاء", "الزوال"],
            "examples": ["سقوط الكفالة", "انتهاء الرهن", "زوال الحقوق التبعية"],
            "exercises": ["ما مصير التبعات بعد انقضاء البيع؟"]
        },
        {
            "number": "444",
            "text": "ينقضي البيع بوفاة أحد المتعاقدين إذا كان مرتبطاً بشخصه.",
            "explanation": "الوفاة - انقضاء البيع في الالتزامات الشخصية",
            "concepts": ["الوفاة", "الالتزامات الشخصية", "انقضاء البيع", "الشخصية"],
            "examples": ["بيع خدمات شخصية", "عقد مرتبط بمهارة فنية"],
            "exercises": ["هل تنقضي عقود البيع بوفاة المتعاقدين؟"]
        },
        {
            "number": "445",
            "text": "ينتقل عقد البيع إلى ورثة المتعاقد ما لم يكن مرتبطاً بشخصه.",
            "explanation": "انتقال البيع - إلى الورثة في غير الالتزامات الشخصية",
            "concepts": ["انتقال البيع", "الورثة", "غير الشخصية", "الاستمرارية"],
            "examples": ["بيع عقار ينتقل للورثة", "بيع بضاعة يستمر"],
            "exercises": ["هل ينتقل عقد البيع إلى الورثة؟"]
        },
        {
            "number": "446",
            "text": "ينقضي البيع بانتهاء الأجل في البيع المؤقت.",
            "explanation": "انتهاء الأجل - في بيوع الأجل",
            "concepts": ["انتهاء الأجل", "البيع المؤقت", "المدة", "التوقيت"],
            "examples": ["انتهاء مدة البيع", "انقضاء الأجل المتفق"],
            "exercises": ["كيف ينقضي البيع المؤقت؟"]
        },
        {
            "number": "447",
            "text": "ينقضي البيع بتحقق الشرط الواقف.",
            "explanation": "الشرط الواقف - عند تحقق الشرط المعلق عليه",
            "concepts": ["الشرط الواقف", "التحقق", "انقضاء البيع", "التعليق"],
            "examples": ["شرط تعليقي", "بيع معلق على شرط"],
            "exercises": ["كيف ينقضي البيع بالشرط الواقف؟"]
        },
        {
            "number": "448",
            "text": "ينقضي البيع بالإدماج.",
            "explanation": "الإدماج - اندماج العقد في عقد آخر",
            "concepts": ["الإدماج", "الاندماج", "انقضاء البيع", "الدمج"],
            "examples": ["دمج البيع في عقد آخر", "استبدال العقد"],
            "exercises": ["ما معنى انقضاء البيع بالإدماج؟"]
        },
        {
            "number": "449",
            "text": "ينقضي البيع بالإنهاء الاتفاقي.",
            "explanation": "الإنهاء الاتفاقي - بتراضي الطرفين",
            "concepts": ["الإنهاء الاتفاقي", "التراضي", "الاتفاق", "الإنهاء"],
            "examples": ["اتفاق على إنهاء البيع", "تراضي على الإنهاء"],
            "exercises": ["كيف ينقضي البيع بالإنهاء الاتفاقي؟"]
        },
        {
            "number": "450",
            "text": "تسري على انقضاء عقد البيع أحكام انقضاء الالتزامات والعقود.",
            "explanation": "الأحكام العامة - تطبيق قواعد انقضاء الالتزامات والعقود",
            "concepts": ["انقضاء الالتزامات", "انقضاء العقود", "التطبيق", "القواعد العامة"],
            "examples": ["تطبيق أحكام الوفاء", "تطبيق قواعد الفسخ"],
            "exercises": ["ما القانون الذي يحكم انقضاء عقد البيع؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
# ==========================
# 🏠 الباب 3: عقد الإيجار (451-550)
# ==========================

def show_lease_contract_451_to_550():
    """عرض المواد 451-550: عقد الإيجار"""
    
    st.markdown("### 🏠 الباب الثالث: عقد الإيجار (المواد 451-550)")
    
    lease_tabs = st.tabs([
        "📝 أحكام الإيجار (451-480)",
        "💰 الأجرة والمدة (481-510)", 
        "🛠️ الصيانة والإصلاح (511-530)",
        "📄 انقضاء الإيجار (531-550)"
    ])
    
    with lease_tabs[0]:
        show_lease_provisions_451_to_480()
    with lease_tabs[1]:
        show_rent_duration_481_to_510()
    with lease_tabs[2]:
        show_maintenance_repairs_511_to_530()
    with lease_tabs[3]:
        show_lease_termination_531_to_550()

def show_lease_provisions_451_to_480():
    """المواد 451-480: أحكام عقد الإيجار"""
    st.markdown("#### 📝 المواد 451-480: أحكام عقد الإيجار")
    
    articles = [
        {
            "number": "451",
            "text": "الإيجار عقد يلتزم به المؤجر أن يمكن المستأجر من الانتفاع بشيء معين مدة معينة في مقابل أجرة.",
            "explanation": "تعريف عقد الإيجار - تمكين المستأجر من الانتفاع بشيء مقابل أجرة",
            "concepts": ["تعريف الإيجار", "المؤجر", "المستأجر", "الانتفاع", "الأجرة"],
            "examples": ["إيجار عقار", "إيجار سيارة", "إيجار معدات"],
            "exercises": ["ما هو تعريف عقد الإيجار؟"]
        },
        {
            "number": "452",
            "text": "يجب أن يكون الشيء المؤجر قابلاً للانتفاع به.",
            "explanation": "شرط القابلية للانتفاع - أن يكون الشيء صالحاً للاستخدام",
            "concepts": ["القابلية للانتفاع", "الصالح للاستخدام", "الملاءمة", "الصلاحية"],
            "examples": ["عقار صالح للسكن", "سيارة قابلة للقيادة", "آلة عاملة"],
            "exercises": ["ما شرط الشيء المؤجر؟"]
        },
        {
            "number": "453",
            "text": "يجب أن يكون الانتفاع مشروعاً.",
            "explanation": "مشروعية الانتفاع - عدم مخالفة الغاية للنظام العام",
            "concepts": ["مشروعية الانتفاع", "الغاية المشروعة", "عدم المخالفة", "القانونية"],
            "examples": ["إيجار للسكن", "إيجار للتجارة المشروعة", "إيجار للصناعة"],
            "exercises": ["ما شرط مشروعية الانتفاع؟"]
        },
        {
            "number": "454",
            "text": "يكون الإيجار لمدة معينة أو لمدة غير معينة.",
            "explanation": "مدة الإيجار - محددة أو غير محددة",
            "concepts": ["مدة الإيجار", "محددة", "غير محددة", "التوقيت"],
            "examples": ["إيجار سنوي", "إيجار شهري", "إيجار مفتوح"],
            "exercises": ["ما أنواع مدة الإيجار؟"]
        },
        {
            "number": "455",
            "text": "إذا لم تحدد مدة الإيجار اعتبر لمدة سنة.",
            "explanation": "المدة الافتراضية - سنة واحدة عند عدم التحديد",
            "concepts": ["المدة الافتراضية", "سنة واحدة", "عدم التحديد", "الافتراضي"],
            "examples": ["إيجار بدون تحديد مدة", "عقد مفتوح"],
            "exercises": ["ما المدة الافتراضية للإيجار؟"]
        },
        {
            "number": "456",
            "text": "يجب أن تكون الأجرة معينة أو قابلة للتعيين.",
            "explanation": "تعيين الأجرة - تحديدها أو إمكانية تحديدها",
            "concepts": ["تعيين الأجرة", "التحديد", "القابلية للتعيين", "السعر"],
            "examples": ["أجرة محددة", "أجرة حسب السوق", "تحديد لاحق"],
            "exercises": ["ما شرط تعيين الأجرة؟"]
        },
        {
            "number": "457",
            "text": "إذا لم تكن الأجرة معينة اعتبرت الأجرة المثل.",
            "explanation": "الأجرة الافتراضية - الأجرة المثل عند عدم التعيين",
            "concepts": ["الأجرة الافتراضية", "الأجرة المثل", "عدم التعيين", "التقدير"],
            "examples": ["تحديد أجرة السوق", "التقويم العادل", "السعر السائد"],
            "exercises": ["كيف يتم تحديد الأجرة عند عدم الاتفاق؟"]
        },
        {
            "number": "458",
            "text": "يجوز أن تكون الأجرة عينية.",
            "explanation": "الأجرة العينية - إمكانية أن تكون عينية لا نقدية",
            "concepts": ["الأجرة العينية", "غير نقدية", "المقابل العيني", "العين"],
            "examples": ["إيجار مقابل خدمات", "إيجار مقابل منتجات", "مقابل عيني"],
            "exercises": ["هل يجوز أن تكون الأجرة عينية؟"]
        },
        {
            "number": "459",
            "text": "يلتزم المؤجر بتسليم الشيء المؤجر للمستأجر.",
            "explanation": "التزام المؤجر - بالتسليم للمستأجر",
            "concepts": ["التزام المؤجر", "التسليم", "التسلم", "التجهيز"],
            "examples": ["تسليم العقار", "تسليم السيارة", "تسليم المعدات"],
            "exercises": ["ما التزام المؤجر الأساسي؟"]
        },
        {
            "number": "460",
            "text": "يسلم الشيء المؤجر في حالة تصلح للانتفاع به.",
            "explanation": "حالة التسليم - الصلاحية للانتفاع",
            "concepts": ["حالة التسليم", "الصلاحية", "الانتفاع", "الجاهزية"],
            "examples": ["تسليم عقار صالح للسكن", "تسليم سيارة عاملة", "تسليم آلة صالحة"],
            "exercises": ["بأي حالة يجب تسليم المؤجر؟"]
        },
        {
            "number": "461",
            "text": "يلتزم المؤجر بصيانة الشيء المؤجر.",
            "explanation": "التزام المؤجر بالصيانة - المحافظة على صلاحية المؤجر",
            "concepts": ["التزام المؤجر", "الصيانة", "المحافظة", "الإصلاح"],
            "examples": ["صيانة العقار", "إصلاح الأعطال", "تجديد المرافق"],
            "exercises": ["ما التزام المؤجر regarding الصيانة؟"]
        },
        {
            "number": "462",
            "text": "يلتزم المستأجر بدفع الأجرة.",
            "explanation": "التزام المستأجر - بدفع الأجرة المتفق عليها",
            "concepts": ["التزام المستأجر", "دفع الأجرة", "السداد", "المقابل"],
            "examples": ["دفع الإيجار", "سداد الأجرة", "الوفاء بالمال"],
            "exercises": ["ما التزام المستأجر الأساسي؟"]
        },
        {
            "number": "463",
            "text": "تستحق الأجرة من وقت التسليم.",
            "explanation": "استحقاق الأجرة - من تاريخ التسليم",
            "concepts": ["استحقاق الأجرة", "وقت التسليم", "الاستحقاق", "البداية"],
            "examples": ["الأجرة من تاريخ الاستلام", "البدء من وقت التسليم"],
            "exercises": ["من أي تاريخ تستحق الأجرة؟"]
        },
        {
            "number": "464",
            "text": "تكون الأجرة مستحقة الدفع في الأوقات المتفق عليها.",
            "explanation": "مواعيد الدفع - حسب الاتفاق بين الطرفين",
            "concepts": ["مواعيد الدفع", "الاتفاق", "التوقيت", "الاستحقاق"],
            "examples": ["دفع شهري", "سداد ربع سنوي", "دفع مقدّم"],
            "exercises": ["متى تكون الأجرة مستحقة الدفع؟"]
        },
        {
            "number": "465",
            "text": "إذا لم يتفق على موعد الدفع اعتبرت الأجرة مستحقة في نهاية كل شهر.",
            "explanation": "الموعد الافتراضي - نهاية كل شهر عند عدم الاتفاق",
            "concepts": ["الموعد الافتراضي", "نهاية الشهر", "عدم الاتفاق", "الافتراضي"],
            "examples": ["دفع آخر الشهر", "استحقاق شهري"],
            "exercises": ["ما الموعد الافتراضي لدفع الأجرة؟"]
        },
        {
            "number": "466",
            "text": "يلتزم المستأجر باستعمال الشيء المؤجر according to ما أعد له.",
            "explanation": "الاستعمال المقصود - حسب الغاية المخصص لها",
            "concepts": ["الاستعمال المقصود", "الغاية", "التخصيص", "الاستخدام"],
            "examples": ["استعمال السكن للسكن", "استعمال المتجر للتجارة", "استعمال المصنع للصناعة"],
            "exercises": ["كيف يجب على المستأجر استعمال المؤجر؟"]
        },
        {
            "number": "467",
            "text": "يلتزم المستأجر بالمحافظة على الشيء المؤجر.",
            "explanation": "المحافظة على المؤجر - العناية به وعدم إتلافه",
            "concepts": ["المحافظة", "العناية", "عدم الإتلاف", "الاهتمام"],
            "examples": ["صيانة العقار", "عناية بالسيارة", "حفظ المعدات"],
            "exercises": ["ما التزام المستأجر regarding المحافظة؟"]
        },
        {
            "number": "468",
            "text": "لا يجوز للمستأجر إجراء تعديلات في الشيء المؤجر without إذن المؤجر.",
            "explanation": "منع التعديلات - بدون إذن المؤجر",
            "concepts": ["منع التعديلات", "الإذن", "التغييرات", "التعديل"],
            "examples": ["تغيير التقسيم", "إضافة مرافق", "تعديل الواجهة"],
            "exercises": ["هل يجوز للمستأجر إجراء تعديلات؟"]
        },
        {
            "number": "469",
            "text": "يجوز للمستأجر إجراء التصليحات العادية.",
            "explanation": "التصليحات العادية - الصيانة اليومية والعادية",
            "concepts": ["التصليحات العادية", "الصيانة اليومية", "الإصلاحات البسيطة"],
            "examples": ["تصليح صنابير", "صيانة كهرباء", "إصلاح أبواب"],
            "exercises": ["ما التصليحات التي يجوز للمستأجر إجراؤها؟"]
        },
        {
            "number": "470",
            "text": "لا يجوز للمستأجر التنازل عن الإيجار أو إعادة إيجار الشيء without إذن المؤجر.",
            "explanation": "منع التنازل والإعادة - بدون إذن المؤجر",
            "concepts": ["منع التنازل", "منع الإعادة", "الإذن", "التحويل"],
            "examples": ["تحويل العقد", "إعادة التأجير", "التنازل للغير"],
            "exercises": ["هل يجوز للمستأجر التنازل عن الإيجار؟"]
        },
        {
            "number": "471",
            "text": "إذا تنازل المستأجر عن الإيجار without إذن المؤجر جاز للمؤجر فسخ العقد.",
            "explanation": "جزاء التنازل غير المأذون - حق المؤجر في الفسخ",
            "concepts": ["التنازل غير المأذون", "الفسخ", "حق المؤجر", "الإذن"],
            "examples": ["تحويل بدون إذن", "إعادة إيجار غير مصرح"],
            "exercises": ["ماذا عند التنازل عن الإيجار بدون إذن؟"]
        },
        {
            "number": "472",
            "text": "يجوز للمستأجر الانتفاع بالشيء المؤجر هو وأسرته وخدمه.",
            "explanation": "الانتفاع الشخصي - المستأجر وأسرته وخدمه",
            "concepts": ["الانتفاع الشخصي", "الأسر ة", "الخدم", "المقربون"],
            "examples": ["سكن العائلة", "إقامة الخدم", "استخدام الأقارب"],
            "exercises": ["من يجوز له الانتفاع بالمؤجر؟"]
        },
        {
            "number": "473",
            "text": "لا يجوز للمستأجر الانتفاع بالشيء المؤجر بطريقة تضر به.",
            "explanation": "منع الإضرار - الاستعمال الذي يسبب ضرراً للمؤجر",
            "concepts": ["منع الإضرار", "الاستعمال الضار", "التلف", "الإتلاف"],
            "examples": ["استعمال يؤدي لتلف", "استخدام مجهد", "استعمال غير ملائم"],
            "exercises": ["هل يجوز الاستعمال الضار بالمؤجر؟"]
        },
        {
            "number": "474",
            "text": "إذا استعمل المستأجر الشيء المؤجر بطريقة ضارة جاز للمؤجر فسخ العقد.",
            "explanation": "جزاء الاستعمال الضار - حق المؤجر في الفسخ",
            "concepts": ["الاستعمال الضار", "الفسخ", "حق المؤجر", "الإتلاف"],
            "examples": ["استعمال يؤدي لتدهور", "استخدام مجهد", "إتلاف الممتلكات"],
            "exercises": ["ماذا عند الاستعمال الضار بالمؤجر؟"]
        },
        {
            "number": "475",
            "text": "يلتزم المؤجر بتمكين المستأجر من الانتفاع بالشيء المؤجر طوال مدة الإيجار.",
            "explanation": "التمكين المستمر - طوال مدة العقد",
            "concepts": ["التمكين المستمر", "طوال المدة", "الاستمرارية", "عدم العرقلة"],
            "examples": ["ضمان الاستمرار في السكن", "تمكين من الاستعمال", "عدم منع الانتفاع"],
            "exercises": ["ما التزام المؤجر regarding التمكين؟"]
        },
        {
            "number": "476",
            "text": "إذا تعذر الانتفاع بالشيء المؤجر due to سبب لا يد للمستأجر فيه سقطت الأجرة.",
            "explanation": "تعذر الانتفاع - سقوط الأجرة عند التعذر غير المسبب",
            "concepts": ["تعذر الانتفاع", "سقوط الأجرة", "سبب أجنبي", "القوة القاهرة"],
            "examples": ["كارثة طبيعية", "قرار إداري", "ظرف طارئ"],
            "exercises": ["ماذا عند تعذر الانتفاع due to سبب أجنبي؟"]
        },
        {
            "number": "477",
            "text": "إذا تعذر الانتفاع due to خطأ المؤجر جاز للمستأجر فسخ العقد والمطالبة بالتعويض.",
            "explanation": "تعذر الانتفاع due to خطأ المؤجر - الفسخ والتعويض",
            "concepts": ["خطأ المؤجر", "الفسخ", "التعويض", "المطالبة"],
            "examples": ["إهمال في الصيانة", "تقصير في التجهيز", "عدم التمكين"],
            "exercises": ["ماذا عند تعذر الانتفاع due to خطأ المؤجر؟"]
        },
        {
            "number": "478",
            "text": "يجوز للمستأجر فسخ العقد إذا أصبح الشيء المؤجر غير صالح للانتفاع.",
            "explanation": "فسخ لعدم الصلاحية - عندما يصبح المؤجر غير صالح",
            "concepts": ["عدم الصلاحية", "الفسخ", "حق المستأجر", "عدم الملاءمة"],
            "examples": ["تدهور العقار", "عطل مستمر", "عدم الصلاحية للاستعمال"],
            "exercises": ["متى يجوز للمستأجر فسخ العقد؟"]
        },
        {
            "number": "479",
            "text": "تسري على عقد الإيجار الأحكام العامة للعقود.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "العقود", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أركان العقد", "تطبيق آثار العقد"],
            "exercises": ["ما القانون الذي يحكم عقد الإيجار؟"]
        },
        {
            "number": "480",
            "text": "تسري على عقد الإيجار الأحكام الخاصة ما لم تتعارض مع طبيعته.",
            "explanation": "الأحكام الخاصة - القواعد المخصصة للإيجار",
            "concepts": ["الأحكام الخاصة", "الطبيعة", "عدم التعارض", "الخصوصية"],
            "examples": ["أحكام المدة", "أحكام الأجرة", "أحكام الصيانة"],
            "exercises": ["ما مكان الأحكام الخاصة في عقد الإيجار؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_rent_duration_481_to_510():
    """المواد 481-510: الأجرة والمدة في عقد الإيجار"""
    st.markdown("#### 💰 المواد 481-510: الأجرة والمدة في عقد الإيجار")
    
    articles = [
        {
            "number": "481",
            "text": "إذا لم يتم تحديد الأجرة في العقد اعتبرت الأجرة هي الأجرة المثل.",
            "explanation": "الأجرة الافتراضية - الأجرة المثل عند عدم التحديد",
            "concepts": ["الأجرة الافتراضية", "الأجرة المثل", "عدم التحديد", "التقدير"],
            "examples": ["تحديد أجرة السوق", "التقويم العادل", "السعر السائد"],
            "exercises": ["كيف يتم تحديد الأجرة عند عدم الاتفاق؟"]
        },
        {
            "number": "482",
            "text": "تحدد الأجرة المثل حسب قيمة الشيء المؤجر وموقعه ووقت الإيجار.",
            "explanation": "معايير الأجرة المثل - القيمة والموقع والزمن",
            "concepts": ["معايير الأجرة المثل", "القيمة", "الموقع", "الزمن"],
            "examples": ["قيمة العقار", "موقع الحي", "وقت التعاقد"],
            "exercises": ["كيف تحدد الأجرة المثل؟"]
        },
        {
            "number": "483",
            "text": "يجوز أن تكون الأجرة نسبة من إيرادات الشيء المؤجر.",
            "explanation": "الأجرة النسبية - نسبة من الإيرادات",
            "concepts": ["الأجرة النسبية", "نسبة الإيرادات", "المشاركة", "النسبة"],
            "examples": ["نسبة من المبيعات", "حصة من الأرباح", "مشاركة في الإيراد"],
            "exercises": ["هل يجوز أن تكون الأجرة نسبة من الإيرادات؟"]
        },
        {
            "number": "484",
            "text": "يجوز تعديل الأجرة باتفاق الطرفين.",
            "explanation": "تعديل الأجرة - بالتراضي بين المؤجر والمستأجر",
            "concepts": ["تعديل الأجرة", "الاتفاق", "التراضي", "التغيير"],
            "examples": ["زيادة بالتراضي", "تخفيض باتفاق", "تعديل مشترك"],
            "exercises": ["كيف يمكن تعديل الأجرة؟"]
        },
        {
            "number": "485",
            "text": "إذا تغيرت ظروف السوق جاز تعديل الأجرة بحكم القضاء.",
            "explanation": "تعديل الأجرة قضائياً - عند تغير ظروف السوق",
            "concepts": ["تعديل قضائي", "تغير ظروف السوق", "القضاء", "التعديل"],
            "examples": ["تغير أسعار السوق", "تقلبات اقتصادية", "تغير ظروف المنطقة"],
            "exercises": ["متى يجوز تعديل الأجرة قضائياً؟"]
        },
        {
            "number": "486",
            "text": "لا يجوز للمؤجر زيادة الأجرة خلال مدة الإيجار المحددة.",
            "explanation": "منع الزيادة - خلال المدة المحددة",
            "concepts": ["منع الزيادة", "المدة المحددة", "الاستقرار", "الالتزام"],
            "examples": ["عدم الزيادة خلال العقد", "ثبات الأجرة للمدة"],
            "exercises": ["هل يجوز زيادة الأجرة خلال المدة المحددة؟"]
        },
        {
            "number": "487",
            "text": "إذا كانت مدة الإيجار غير محددة جاز تعديل الأجرة بإنذار معقول.",
            "explanation": "تعديل الأجرة - في الإيجار غير المحدد المدة",
            "concepts": ["الإيجار غير المحدد", "تعديل الأجرة", "الإنذار المعقول", "المهلة"],
            "examples": ["زيادة بعد إنذار", "تعديل مع إشعار", "تغيير بعد مهلة"],
            "exercises": ["كيف يتم تعديل الأجرة في الإيجار غير المحدد؟"]
        },
        {
            "number": "488",
            "text": "يكون الإنذار المعقول لمدة لا تقل عن شهر.",
            "explanation": "مدة الإنذار - شهر على الأقل",
            "concepts": ["مدة الإنذار", "شهر واحد", "الحد الأدنى", "المهلة"],
            "examples": ["إنذار 30 يوم", "إشعار بشهر", "تحذير مسبق"],
            "exercises": ["ما المدة الدنيا للإنذار؟"]
        },
        {
            "number": "489",
            "text": "تسري الزيادة في الأجرة من تاريخ انتهاء الإنذار.",
            "explanation": "سريان الزيادة - بعد انتهاء مدة الإنذار",
            "concepts": ["سريان الزيادة", "انتهاء الإنذار", "التاريخ", "النفاذ"],
            "examples": ["الزيادة بعد شهر من الإنذار", "السريان من نهاية المهلة"],
            "exercises": ["من أي تاريخ تسري زيادة الأجرة؟"]
        },
        {
            "number": "490",
            "text": "إذا لم يدفع المستأجر الأجرة جاز للمؤجر فسخ العقد.",
            "explanation": "جزاء عدم دفع الأجرة - حق المؤجر في الفسخ",
            "concepts": ["عدم دفع الأجرة", "الفسخ", "حق المؤجر", "التأخير"],
            "examples": ["فسخ لعدم السداد", "إنهاء للتأخير", "فسخ للامتناع"],
            "exercises": ["ماذا عند عدم دفع المستأجر للأجرة؟"]
        },
        {
            "number": "491",
            "text": "يكون الفسخ بعد إنذار المستأجر بدفع الأجرة خلال مدة معقولة.",
            "explanation": "شرط الإنذار - ضرورة إنذار المستأجر قبل الفسخ",
            "concepts": ["الإنذار", "المدة المعقولة", "المهلة", "الإشعار"],
            "examples": ["إنذار بدفع خلال أسبوع", "إشعار بمهلة 15 يوم"],
            "exercises": ["ما الإجراء قبل فسخ العقد لعدم الدفع؟"]
        },
        {
            "number": "492",
            "text": "إذا دفع المستأجر الأجرة بعد الإنذار سقط حق المؤجر في الفسخ.",
            "explanation": "سقوط حق الفسخ - بالوفاء بعد الإنذار",
            "concepts": ["سقوط حق الفسخ", "الوفاء بعد الإنذار", "السداد", "الإبراء"],
            "examples": ["دفع خلال مدة الإنذار", "سداد بعد التحذير"],
            "exercises": ["متى يسقط حق المؤجر في الفسخ؟"]
        },
        {
            "number": "493",
            "text": "يجوز للمؤجر حبس الشيء المؤجر حتى استلام الأجرة.",
            "explanation": "حق الحبس - للمؤجر حتى سداد الأجرة",
            "concepts": ["حق الحبس", "حبس المؤجر", "حتى السداد", "الضمان"],
            "examples": ["منع الانتفاع حتى الدفع", "حبس العقار", "الاحتفاظ بالمفتاح"],
            "exercises": ["هل يجوز للمؤجر حبس المؤجر؟"]
        },
        {
            "number": "494",
            "text": "يسقط حق الحبس إذا أعطي المؤجر أجلاً للأجرة.",
            "explanation": "سقوط حق الحبس - عند منح أجل للأجرة",
            "concepts": ["سقوط حق الحبس", "منح الأجل", "التسليف", "الائتمان"],
            "examples": ["إيجار بالأجل", "تقسيط الأجرة", "تمويل المستأجر"],
            "exercises": ["متى يسقط حق المؤجر في الحبس؟"]
        },
        {
            "number": "495",
            "text": "تستحق الأجرة مقدماً إذا اتفق على ذلك.",
            "explanation": "الأجرة المقدمة - إذا تم الاتفاق على الدفع المقدم",
            "concepts": ["الأجرة المقدمة", "الدفع المقدم", "الاتفاق", "الاستحقاق"],
            "examples": ["دفع إيجار مقدّم", "سداد مسبق", "أجرة مقدمة"],
            "exercises": ["هل تجوز الأجرة المقدمة؟"]
        },
        {
            "number": "496",
            "text": "إذا انتهت مدة الإيجار واستمر المستأجر في الانتفاع مع علم المؤجر اعتبر العقد مجدداً لمدة مماثلة.",
            "explanation": "التجديد الضمني - باستمرار الانتفاع مع العلم",
            "concepts": ["التجديد الضمني", "استمرار الانتفاع", "علم المؤجر", "المدة المماثلة"],
            "examples": ["استمرار في السكن", "متابعة الاستعمال", "استمرارية الانتفاع"],
            "exercises": ["متى يعتبر العقد مجدداً؟"]
        },
        {
            "number": "497",
            "text": "يكون التجديد بشروط العقد الأصلي ما لم يتفق على خلاف ذلك.",
            "explanation": "شروط التجديد - نفس شروط العقد الأصلي",
            "concepts": ["شروط التجديد", "نفس الشروط", "الاتفاق المخالف", "الاستمرارية"],
            "examples": ["نفس الأجرة", "نفس المدة", "نفس الالتزامات"],
            "exercises": ["بأي شروط يتم تجديد العقد؟"]
        },
        {
            "number": "498",
            "text": "يجوز للمؤجر رفض التجديد إذا كان له مبرر مشروع.",
            "explanation": "رفض التجديد - للمؤجر إذا كان له مبرر",
            "concepts": ["رفض التجديد", "المبرر المشروع", "الحق", "الرفض"],
            "examples": ["الحاجة الشخصية", "التغيير في الاستعمال", "أسباب مشروعة"],
            "exercises": ["هل يجوز للمؤجر رفض تجديد العقد؟"]
        },
        {
            "number": "499",
            "text": "إذا رفض المؤجر التجديد without مبرر مشروع جاز للمستأجر المطالبة بالتعويض.",
            "explanation": "جزاء الرفض غير المبرر - حق المستأجر في التعويض",
            "concepts": ["الرفض غير المبرر", "التعويض", "حق المستأجر", "المطالبة"],
            "examples": ["تعويض عن الضرر", "مطالبة بالخسارة", "تعويض عن الانتقال"],
            "exercises": ["ماذا عند رفض التجديد بدون مبرر؟"]
        },
        {
            "number": "500",
            "text": "تسري على الأجرة والمدة أحكام الالتزامات النقدية والزمنية.",
            "explanation": "الأحكام العامة - تطبيق قواعد الالتزامات النقدية والزمنية",
            "concepts": ["الالتزامات النقدية", "الالتزامات الزمنية", "التطبيق", "القواعد العامة"],
            "examples": ["تطبيق أحكام وفاء النقود", "تطبيق قواعد المدة"],
            "exercises": ["ما القانون الذي يحكم الأجرة والمدة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_maintenance_repairs_511_to_530():
    """المواد 511-530: الصيانة والإصلاح في عقد الإيجار"""
    st.markdown("#### 🛠️ المواد 511-530: الصيانة والإصلاح في عقد الإيجار")
    
    articles = [
        {
            "number": "511",
            "text": "يلتزم المؤجر بإجراء التصليحات الكبرى.",
            "explanation": "التصليحات الكبرى - من مسؤولية المؤجر",
            "concepts": ["التصليحات الكبرى", "المؤجر", "الإصلاحات الأساسية", "الهيكلية"],
            "examples": ["إصلاح الأساسات", "ترميم الجدران", "تغيير الشبكات"],
            "exercises": ["ما التصليحات التي يلتزم بها المؤجر؟"]
        },
        {
            "number": "512",
            "text": "التصليحات الكبرى هي التي تمس بناء الشيء المؤجر أو تؤثر في متانته.",
            "explanation": "تعريف التصليحات الكبرى - التي تمس البناء والمتانة",
            "concepts": ["تعريف التصليحات الكبرى", "البناء", "المتانة", "الهيكل"],
            "examples": ["إصلاح هيكلي", "ترميم أساسي", "تجديد شبكات رئيسية"],
            "exercises": ["ما هي التصليحات الكبرى؟"]
        },
        {
            "number": "513",
            "text": "يلتزم المستأجر بإجراء التصليحات الصغرى.",
            "explanation": "التصليحات الصغرى - من مسؤولية المستأجر",
            "concepts": ["التصليحات الصغرى", "المستأجر", "الإصلاحات البسيطة", "اليومية"],
            "examples": ["تصليح صنابير", "إصلاح أقفال", "صيانة كهرباء بسيطة"],
            "exercises": ["ما التصليحات التي يلتزم بها المستأجر؟"]
        },
        {
            "number": "514",
            "text": "التصليحات الصغرى هي التي لا تمس بناء الشيء المؤجر ولا تؤثر في متانته.",
            "explanation": "تعريف التصليحات الصغرى - التي لا تمس البناء والمتانة",
            "concepts": ["تعريف التصليحات الصغرى", "عدم المساس بالبناء", "البساطة", "اليومية"],
            "examples": ["صيانة دورية", "إصلاحات بسيطة", "تصليحات سطحية"],
            "exercises": ["ما هي التصليحات الصغرى؟"]
        },
        {
            "number": "515",
            "text": "إذا امتنع المؤجر عن إجراء التصليحات الكبرى جاز للمستأجر إجراؤها على حسابه.",
            "explanation": "الإصلاح على حساب المؤجر - عند امتناعه عن التصليحات",
            "concepts": ["الإصلاح على الحساب", "امتناع المؤجر", "حق المستأجر", "الاسترداد"],
            "examples": ["إصلاح مع الاسترداد", "تصليح وخصم من الأجرة"],
            "exercises": ["ماذا عند امتناع المؤجر عن التصليحات؟"]
        },
        {
            "number": "516",
            "text": "يسترد المستأجر ما أنفقه في التصليحات الكبرى من المؤجر.",
            "explanation": "استرداد النفقات - للمستأجر من المؤجر",
            "concepts": ["استرداد النفقات", "المستأجر", "المؤجر", "التعويض"],
            "examples": ["استرداد تكاليف الإصلاح", "تعويض المصروفات"],
            "exercises": ["كيف يسترد المستأجر نفقات التصليحات؟"]
        },
        {
            "number": "517",
            "text": "يجوز للمستأجر خصم ما أنفقه في التصليحات الكبرى من الأجرة.",
            "explanation": "الخصم من الأجرة - لنفقات التصليحات الكبرى",
            "concepts": ["الخصم من الأجرة", "نفقات التصليحات", "الاستقطاع", "التعويض"],
            "examples": ["خصم من الإيجار", "استقطاع المصروفات"],
            "exercises": ["هل يجوز للمستأجر خصم نفقات التصليحات؟"]
        },
        {
            "number": "518",
            "text": "يلتزم المؤجر بصيانة الشيء المؤجر للمحافظة على صلاحيته.",
            "explanation": "الصيانة الدورية - للمحافظة على الصلاحية",
            "concepts": ["الصيانة الدورية", "المحافظة على الصلاحية", "الاستمرارية", "العناية"],
            "examples": ["صيانة دورية للعقار", "فحص منتظم", "عناية مستمرة"],
            "exercises": ["ما التزام المؤجر regarding الصيانة؟"]
        },
        {
            "number": "519",
            "text": "إذا أصبح الشيء المؤجر غير صالح للانتفاع due to عدم الصيانة جاز للمستأجر فسخ العقد.",
            "explanation": "فسخ لعدم الصيانة - عندما يؤدي الإهمال لعدم الصلاحية",
            "concepts": ["عدم الصيانة", "عدم الصلاحية", "الفسخ", "حق المستأجر"],
            "examples": ["تدهور due to الإهمال", "عطل مستمر due to عدم الصيانة"],
            "exercises": ["متى يجوز للمستأجر فسخ العقد لعدم الصيانة؟"]
        },
        {
            "number": "520",
            "text": "يلتزم المستأجر بإشعار المؤجر بالحاجة إلى التصليحات.",
            "explanation": "إشعار المؤجر - بالإبلاغ عن الحاجة للتصليحات",
            "concepts": ["إشعار المؤجر", "الإبلاغ", "التصليحات", "الإخطار"],
            "examples": ["إبلاغ عن عطل", "إشعار بالحاجة للإصلاح", "تبليغ عن تلف"],
            "exercises": ["ما التزام المستأجر regarding الإشعار؟"]
        },
        {
            "number": "521",
            "text": "إذا تسبب المستأجر في تلف الشيء المؤجر يلتزم بإصلاحه.",
            "explanation": "التلف due to خطأ المستأجر - يلتزم بالإصلاح",
            "concepts": ["التلف due to خطأ", "إصلاح المستأجر", "المسؤولية", "التعويض"],
            "examples": ["تلف due to إهمال", "عطل due to سوء استعمال", "تلف due to تقصير"],
            "exercises": ["من يتحمل إصلاح التلف الناتج عن خطأ المستأجر؟"]
        },
        {
            "number": "522",
            "text": "إذا امتنع المستأجر عن إجراء التصليحات الصغرى جاز للمؤجر إجراؤها على حسابه.",
            "explanation": "الإصلاح على حساب المستأجر - عند امتناعه عن التصليحات الصغرى",
            "concepts": ["الإصلاح على الحساب", "امتناع المستأجر", "حق المؤجر", "الاسترداد"],
            "examples": ["إصلاح وخصم من الضمان", "تصليح واسترداد التكلفة"],
            "exercises": ["ماذا عند امتناع المستأجر عن التصليحات الصغرى؟"]
        },
        {
            "number": "523",
            "text": "يسترد المؤجر ما أنفقه في التصليحات الصغرى من المستأجر.",
            "explanation": "استرداد النفقات - للمؤجر من المستأجر",
            "concepts": ["استرداد النفقات", "المؤجر", "المستأجر", "التعويض"],
            "examples": ["استرداد تكاليف الإصلاح", "تعويض المصروفات"],
            "exercises": ["كيف يسترد المؤجر نفقات التصليحات الصغرى؟"]
        },
        {
            "number": "524",
            "text": "يجوز للمؤجر خصم ما أنفقه في التصليحات الصغرى من الضمان.",
            "explanation": "الخصم من الضمان - لنفقات التصليحات الصغرى",
            "concepts": ["الخصم من الضمان", "نفقات التصليحات", "الاستقطاع", "التعويض"],
            "examples": ["خصم من deposit", "استقطاع من الضمان"],
            "exercises": ["هل يجوز للمؤجر خصم نفقات التصليحات؟"]
        },
        {
            "number": "525",
            "text": "يلتزم المستأجر بالمحافظة على الشيء المؤجر كالأب الراعي.",
            "explanation": "معيار العناية - كالأب الراعي",
            "concepts": ["معيار العناية", "كالأب الراعي", "العناية المعتادة", "الرعاية"],
            "examples": ["عناية معقولة", "رعاية مناسبة", "اهتمام معتاد"],
            "exercises": ["ما معيار العناية المطلوب من المستأجر؟"]
        },
        {
            "number": "526",
            "text": "إذا هلك الشيء المؤجر due to سبب لا يد للمستأجر فيه سقط الالتزام بدفع الأجرة.",
            "explanation": "هلاك المؤجر - سقوط الأجرة عند الهلاك غير المسبب",
            "concepts": ["هلاك المؤجر", "سقوط الأجرة", "سبب أجنبي", "القوة القاهرة"],
            "examples": ["حريق", "زلزال", "فيضان"],
            "exercises": ["ماذا عند هلاك المؤجر due to سبب أجنبي؟"]
        },
        {
            "number": "527",
            "text": "إذا هلك الشيء المؤجر due to خطأ المستأجر يلتزم بالتعويض.",
            "explanation": "هلاك due to خطأ المستأجر - الالتزام بالتعويض",
            "concepts": ["هلاك due to خطأ", "التعويض", "المسؤولية", "التلف"],
            "examples": ["حريق due to إهمال", "تلف due to سوء استعمال"],
            "exercises": ["من يتحمل هلاك المؤجر due to خطأ المستأجر؟"]
        },
        {
            "number": "528",
            "text": "يلتزم المستأجر برد الشيء المؤجر عند انتهاء الإيجار.",
            "explanation": "رد المؤجر - عند انتهاء مدة العقد",
            "concepts": ["رد المؤجر", "انتهاء الإيجار", "الإعادة", "التسليم"],
            "examples": ["تسليم العقار", "رد السيارة", "إعادة المعدات"],
            "exercises": ["ما التزام المستأجر عند انتهاء الإيجار؟"]
        },
        {
            "number": "529",
            "text": "يرد الشيء المؤجر في الحالة التي تسلم فيها ما عدا التلف due to الاستعمال العادي.",
            "explanation": "حالة الرد - كما تسلم مع استثناء البلى الطبيعي",
            "concepts": ["حالة الرد", "كما تسلم", "البلى الطبيعي", "الاستثناء"],
            "examples": ["تسليم مع البلى المعتاد", "رد مع التلف الطبيعي"],
            "exercises": ["بأي حالة يجب رد المؤجر؟"]
        },
        {
            "number": "530",
            "text": "تسري على الصيانة والإصلاح أحكام المسؤولية العقدية.",
            "explanation": "الأحكام العامة - تطبيق قواعد المسؤولية العقدية",
            "concepts": ["المسؤولية العقدية", "التطبيق", "القواعد العامة", "الصيانة"],
            "examples": ["تطبيق أحكام التعويض", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم الصيانة والإصلاح؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_lease_termination_531_to_550():
    """المواد 531-550: انقضاء عقد الإيجار"""
    st.markdown("#### 📄 المواد 531-550: انقضاء عقد الإيجار")
    
    articles = [
        {
            "number": "531",
            "text": "ينقضي عقد الإيجار بانتهاء مدته.",
            "explanation": "انقضاء الإيجار - بانتهاء المدة المتفق عليها",
            "concepts": ["انقضاء الإيجار", "انتهاء المدة", "الانقضاء", "الإنتهاء"],
            "examples": ["انتهاء عقد السنة", "انقضاء المدة المحددة"],
            "exercises": ["كيف ينقضي عقد الإيجار؟"]
        },
        {
            "number": "532",
            "text": "ينقضي عقد الإيجار بالفسخ.",
            "explanation": "انقضاء الإيجار بالفسخ - بالإرادة أو بحكم القضاء",
            "concepts": ["الفسخ", "انقضاء الإيجار", "الإرادة", "القضاء"],
            "examples": ["فسخ لعدم الدفع", "فسخ لعدم التسليم", "فسخ للعيب"],
            "exercises": ["هل ينقضي الإيجار بالفسخ؟"]
        },
        {
            "number": "533",
            "text": "ينقضي عقد الإيجار بهلاك الشيء المؤجر.",
            "explanation": "انقضاء الإيجار بالهلاك - لهلاك المؤجر",
            "concepts": ["هلاك المؤجر", "انقضاء الإيجار", "الاستحالة", "الفناء"],
            "examples": ["هلاك العقار", "تلف السيارة", "دمار المعدات"],
            "exercises": ["متى ينقضي الإيجار بهلاك المؤجر؟"]
        },
        {
            "number": "534",
            "text": "ينقضي عقد الإيجار بتحقق الشرط الفاسخ.",
            "explanation": "انقضاء الإيجار بالشرط الفاسخ - عند تحقق الشرط المنهي",
            "concepts": ["الشرط الفاسخ", "تحقق الشرط", "انقضاء الإيجار", "الشرط المنهي"],
            "examples": ["شرط فاسخ في العقد", "تحقق الشرط الإنهائي"],
            "exercises": ["كيف ينقضي الإيجار بالشرط الفاسخ؟"]
        },
        {
            "number": "535",
            "text": "ينقضي عقد الإيجار بالإبراء.",
            "explanation": "انقضاء الإيجار بالإبراء - تنازل أحد الطرفين عن حقه",
            "concepts": ["الإبراء", "تنازل", "انقضاء الإيجار", "التخلي"],
            "examples": ["تنازل المستأجر", "إبراء المؤجر", "تخلي عن الحق"],
            "exercises": ["هل ينقضي الإيجار بالإبراء؟"]
        },
        {
            "number": "536",
            "text": "ينقضي عقد الإيجار بالتنازل عنه من المستأجر with إذن المؤجر.",
            "explanation": "التنازل عن الإيجار - مع إذن المؤجر",
            "concepts": ["التنازل عن الإيجار", "الإذن", "التحويل", "النقل"],
            "examples": ["تحويل العقد", "نقل الإيجار", "التنازل للغير"],
            "exercises": ["كيف ينقضي الإيجار بالتنازل؟"]
        },
        {
            "number": "537",
            "text": "ينقضي عقد الإيجار بوفاة المستأجر إذا كان مرتبطاً بشخصه.",
            "explanation": "الوفاة - انقضاء الإيجار في الالتزامات الشخصية",
            "concepts": ["وفاة المستأجر", "الالتزامات الشخصية", "انقضاء الإيجار", "الشخصية"],
            "examples": ["إيجار خدمات شخصية", "عقد مرتبط بمهارة فنية"],
            "exercises": ["هل تنقضي عقود الإيجار بوفاة المستأجر؟"]
        },
        {
            "number": "538",
            "text": "ينتقل عقد الإيجار إلى ورثة المستأجر ما لم يكن مرتبطاً بشخصه.",
            "explanation": "انتقال الإيجار - إلى الورثة في غير الالتزامات الشخصية",
            "concepts": ["انتقال الإيجار", "الورثة", "غير الشخصية", "الاستمرارية"],
            "examples": ["إيجار عقار ينتقل للورثة", "إيجار سيارة يستمر"],
            "exercises": ["هل ينتقل عقد الإيجار إلى الورثة؟"]
        },
        {
            "number": "539",
            "text": "ينقضي عقد الإيجار بالإدماج.",
            "explanation": "الإدماج - اندماج العقد في عقد آخر",
            "concepts": ["الإدماج", "الاندماج", "انقضاء الإيجار", "الدمج"],
            "examples": ["دمج الإيجار في عقد آخر", "استبدال العقد"],
            "exercises": ["ما معنى انقضاء الإيجار بالإدماج؟"]
        },
        {
            "number": "540",
            "text": "ينقضي عقد الإيجار بالإنهاء الاتفاقي.",
            "explanation": "الإنهاء الاتفاقي - بتراضي الطرفين",
            "concepts": ["الإنهاء الاتفاقي", "التراضي", "الاتفاق", "الإنهاء"],
            "examples": ["اتفاق على إنهاء الإيجار", "تراضي على الإنهاء"],
            "exercises": ["كيف ينقضي الإيجار بالإنهاء الاتفاقي؟"]
        },
        {
            "number": "541",
            "text": "إذا انقضى عقد الإيجار وجب على المستأجر رد الشيء المؤجر.",
            "explanation": "آثار الانقضاء - رد المؤجر",
            "concepts": ["آثار الانقضاء", "رد المؤجر", "الإعادة", "التسليم"],
            "examples": ["تسليم العقار", "رد السيارة", "إعادة المعدات"],
            "exercises": ["ما آثار انقضاء عقد الإيجار؟"]
        },
        {
            "number": "542",
            "text": "يرد الشيء المؤجر في الحالة التي تسلم فيها.",
            "explanation": "حالة الرد - كما تم التسليم",
            "concepts": ["حالة الرد", "كما تسلم", "المحافظة", "العودة"],
            "examples": ["رد بنفس الحالة", "تسليم كما كان"],
            "exercises": ["بأي حالة يجب رد المؤجر؟"]
        },
        {
            "number": "543",
            "text": "إذا تعذر رد الشيء المؤجر بعينه ردت قيمته.",
            "explanation": "الرد بالقيمة - عند تعذر رد العين",
            "concepts": ["الرد بالقيمة", "تعذر الرد", "القيمة", "التعويض"],
            "examples": ["تلف المؤجر", "استهلاك الشيء", "عدم إمكانية الإعادة"],
            "exercises": ["ماذا عند تعذر رد المؤجر بعينه؟"]
        },
        {
            "number": "544",
            "text": "يلتزم المستأجر برد الشيء المؤجر مع جميع ملحقاته.",
            "explanation": "الرد الشامل - مع كل الملحقات",
            "concepts": ["الرد الشامل", "الملحقات", "التوابع", "المرفقات"],
            "examples": ["رد المفاتيح", "تسليم المستندات", "إعادة الملحقات"],
            "exercises": ["ما الذي يجب رده مع المؤجر؟"]
        },
        {
            "number": "545",
            "text": "إذا امتنع المستأجر عن رد الشيء المؤجر جاز للمؤجر المطالبة بالإخلاء.",
            "explanation": "المطالبة بالإخلاء - عند امتناع المستأجر عن الرد",
            "concepts": ["المطالبة بالإخلاء", "امتناع الرد", "حق المؤجر", "الإخلاء"],
            "examples": ["دعوى إخلاء", "طلب تسليم العقار", "مطالبة بالإعادة"],
            "exercises": ["ماذا عند امتناع المستأجر عن رد المؤجر؟"]
        },
        {
            "number": "546",
            "text": "يكون الإخلاء بحكم القضاء.",
            "explanation": "الإخلاء القضائي - بحكم من المحكمة",
            "concepts": ["الإخلاء القضائي", "حكم القضاء", "المحكمة", "القرار"],
            "examples": ["حكم بالإخلاء", "قرار قضائي بالتسليم"],
            "exercises": ["كيف يتم الإخلاء؟"]
        },
        {
            "number": "547",
            "text": "يجوز للمؤجر طلب التعويض عن فترة الاحتلال بعد انقضاء العقد.",
            "explanation": "التعويض عن الاحتلال - لفترة ما بعد انقضاء العقد",
            "concepts": ["التعويض عن الاحتلال", "فترة ما بعد الانقضاء", "المطالبة", "التعويض"],
            "examples": ["تعويض عن التأخير", "مطالبة بأجرة المثل"],
            "exercises": ["هل يجوز التعويض عن فترة الاحتلال؟"]
        },
        {
            "number": "548",
            "text": "يسقط حق المؤجر في المطالبة بالإخلاء بمضي سنة من انقضاء العقد.",
            "explanation": "تقادم دعوى الإخلاء - سنة من انقضاء العقد",
            "concepts": ["تقادم دعوى الإخلاء", "سنة واحدة", "انقضاء العقد", "السقوط"],
            "examples": ["انقضاء سنة من الانتهاء", "تقادم بعد 12 شهر"],
            "exercises": ["متى تسقط دعوى الإخلاء؟"]
        },
        {
            "number": "549",
            "text": "ينقضي عقد الإيجار بتحقيق الغاية منه.",
            "explanation": "انقضاء الإيجار بتحقيق الغاية - عند بلوغ الهدف منه",
            "concepts": ["تحقيق الغاية", "انقضاء الإيجار", "الهدف", "الغرض"],
            "examples": ["انتهاء الحاجة", "تحقيق المنفعة", "بلوغ الغاية"],
            "exercises": ["متى ينقضي الإيجار بتحقيق الغاية؟"]
        },
        {
            "number": "550",
            "text": "تسري على انقضاء عقد الإيجار أحكام انقضاء الالتزامات والعقود.",
            "explanation": "الأحكام العامة - تطبيق قواعد انقضاء الالتزامات والعقود",
            "concepts": ["انقضاء الالتزامات", "انقضاء العقود", "التطبيق", "القواعد العامة"],
            "examples": ["تطبيق أحكام الوفاء", "تطبيق قواعد الفسخ"],
            "exercises": ["ما القانون الذي يحكم انقضاء عقد الإيجار؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")
 # ==========================
# 🛠️ الباب 4: عقد المقاولة (551-600)
# ==========================

def show_contracting_contract_551_to_600():
    """عرض المواد 551-600: عقد المقاولة"""
    
    st.markdown("### 🛠️ الباب الرابع: عقد المقاولة (المواد 551-600)")
    
    contracting_tabs = st.tabs([
        "📝 أحكام المقاولة (551-570)",
        "🔄 التزامات الأطراف (571-590)", 
        "📄 انقضاء المقاولة (591-600)"
    ])
    
    with contracting_tabs[0]:
        show_contracting_provisions_551_to_570()
    with contracting_tabs[1]:
        show_parties_obligations_571_to_590()
    with contracting_tabs[2]:
        show_contracting_termination_591_to_600()

def show_contracting_provisions_551_to_570():
    """المواد 551-570: أحكام عقد المقاولة"""
    st.markdown("#### 📝 المواد 551-570: أحكام عقد المقاولة")
    
    articles = [
        {
            "number": "551",
            "text": "عقد المقاولة عقد يتعهد بمقتضاه أحد المتعاقدين أن يصنع شيئاً أو أن يؤدي عملاً لقاء أجر يتعهد به المتعاقد الآخر.",
            "explanation": "تعريف عقد المقاولة - التزام بالصنع أو العمل مقابل أجر",
            "concepts": ["تعريف المقاولة", "المقاول", "صاحب العمل", "الصنع", "العمل", "الأجر"],
            "examples": ["عقد بناء", "عقد تصنيع", "عقد ترميم", "عقد تصميم"],
            "exercises": ["ما هو تعريف عقد المقاولة؟"]
        },
        {
            "number": "552",
            "text": "يجب أن يكون محل عقد المقاولة معيناً أو قابلاً للتعيين.",
            "explanation": "تعيين محل العقد - تحديد العمل أو الشيء المصنوع",
            "concepts": ["تعيين المحل", "القابلية للتعيين", "التحديد", "المواصفات"],
            "examples": ["بناء منزل بمواصفات محددة", "تصنيع آلة حسب تصميم", "عمل محدد المطلوب"],
            "exercises": ["ما شرط محل عقد المقاولة؟"]
        },
        {
            "number": "553",
            "text": "يكون الأجر في عقد المقاولة مبلغاً محدداً أو طريقة لتعيينه.",
            "explanation": "تحديد الأجر - مبلغ محدد أو طريقة للحساب",
            "concepts": ["تحديد الأجر", "المبلغ المحدد", "طريقة التعيين", "التقدير"],
            "examples": ["مبلغ إجمالي", "سعر المتر", "نسبة من التكلفة", "أجرة يومية"],
            "exercises": ["كيف يتم تحديد الأجر في عقد المقاولة؟"]
        },
        {
            "number": "554",
            "text": "إذا لم يتم تحديد الأجر اعتبر الأجر هو الأجر المثل.",
            "explanation": "الأجر الافتراضي - الأجر المثل عند عدم التحديد",
            "concepts": ["الأجر الافتراضي", "الأجر المثل", "عدم التحديد", "التقدير"],
            "examples": ["تحديد أجرة السوق", "التقويم العادل", "السعر السائد"],
            "exercises": ["كيف يتم تحديد الأجر عند عدم الاتفاق؟"]
        },
        {
            "number": "555",
            "text": "يجوز أن يكون عقد المقاولة لعمل معين أو لصنع شيء معين.",
            "explanation": "أنواع المقاولة - للعمل أو للصنع",
            "concepts": ["مقاولة عمل", "مقاولة صنع", "التنفيذ", "الإنتاج"],
            "examples": ["عقد لبناء جدار", "عقد لتصنيع أثاث", "عقد لتصميم موقع"],
            "exercises": ["ما أنواع عقود المقاولة؟"]
        },
        {
            "number": "556",
            "text": "يجب أن يبذل المقاول عناية الرجل المعتاد في تنفيذ العمل.",
            "explanation": "معيار العناية - بذل عناية الشخص المعتاد",
            "concepts": ["بذل العناية", "الرجل المعتاد", "معيار العناية", "الإتقان"],
            "examples": ["عناية في البناء", "إتقان في التصنيع", "اهتمام في التنفيذ"],
            "exercises": ["ما معيار العناية المطلوب من المقاول؟"]
        },
        {
            "number": "557",
            "text": "إذا كان العمل يتطلب مهارة خاصة وجب بذل عناية الشخص الماهر.",
            "explanation": "العناية المهنية - عندما يتطلب العمل مهارة خاصة",
            "concepts": ["العناية المهنية", "الشخص الماهر", "المهارة الخاصة", "التخصص"],
            "examples": ["مهندس بناء", "فني متخصص", "حرفي ماهر"],
            "exercises": ["ما معيار العناية في الأعمال المتخصصة؟"]
        },
        {
            "number": "558",
            "text": "يلتزم المقاول بتنفيذ العمل بنفسه ما لم يتفق على خلاف ذلك.",
            "explanation": "التنفيذ الشخصي - الالتزام بالتنفيذ المباشر",
            "concepts": ["التنفيذ الشخصي", "المباشرة", "الاتفاق المخالف", "التفويض"],
            "examples": ["التنفيذ المباشر", "القيام بالعمل شخصياً", "عدم التفويض"],
            "exercises": ["هل يجب على المقاول تنفيذ العمل بنفسه؟"]
        },
        {
            "number": "559",
            "text": "يجوز للمقاول أن يستعين بغيره في التنفيذ إذا كان العمل لا يتطلب مهارة خاصة.",
            "explanation": "الاستعانة بالغير - في الأعمال غير المتخصصة",
            "concepts": ["الاستعانة بالغير", "الأعمال غير المتخصصة", "المساعدين", "العمال"],
            "examples": ["استعانة بعمال", "تفويض أعمال بسيطة", "استخدام مساعدين"],
            "exercises": ["متى يجوز للمقاول الاستعانة بالغير؟"]
        },
        {
            "number": "560",
            "text": "يسأل المقاول عن عمل من يستعين بهم.",
            "explanation": "مسؤولية المقاول - عن أعمال مساعديه",
            "concepts": ["مسؤولية المقاول", "المساعدين", "العمال", "المتعاونين"],
            "examples": ["مسؤولية عن أخطاء العمال", "تحمل أخطاء المساعدين"],
            "exercises": ["هل يسأل المقاول عن أخطاء من يستعين بهم؟"]
        },
        {
            "number": "561",
            "text": "يلتزم المقاول باستعمال المواد الجيدة في التنفيذ.",
            "explanation": "جودة المواد - استخدام مواد جيدة ومناسبة",
            "concepts": ["جودة المواد", "المواد الجيدة", "الملاءمة", "المطابقة"],
            "examples": ["استخدام مواد بناء جيدة", "مواد متينة", "خامات مناسبة"],
            "exercises": ["ما التزام المقاول regarding المواد؟"]
        },
        {
            "number": "562",
            "text": "إذا تعينت المواد من صاحب العمل يلتزم المقاول باستعمالها.",
            "explanation": "تعيين المواد - من قبل صاحب العمل",
            "concepts": ["تعيين المواد", "صاحب العمل", "الالتزام بالاستعمال", "المحدد"],
            "examples": ["مواد محددة من المالك", "خامات معينة", "مواد مطلوبة"],
            "exercises": ["متى يلتزم المقاول باستعمال مواد محددة؟"]
        },
        {
            "number": "563",
            "text": "يلتزم المقاول بإتمام العمل في الوقت المتفق عليه.",
            "explanation": "الالتزام بالوقت - إنجاز العمل في المدة المتفق عليها",
            "concepts": ["الالتزام بالوقت", "المدة المتفق عليها", "الإنجاز", "الانتهاء"],
            "examples": ["إتمام خلال شهر", "إنهاء في التاريخ المحدد", "التسليم في الأجل"],
            "exercises": ["ما التزام المقاول regarding وقت الإنجاز؟"]
        },
        {
            "number": "564",
            "text": "إذا لم يتفق على وقت الإنجاز اعتبر الوقت المعتاد لنوع العمل.",
            "explanation": "الوقت الافتراضي - الوقت المعتاد لنوع العمل",
            "concepts": ["الوقت الافتراضي", "الوقت المعتاد", "نوع العمل", "المدة العادية"],
            "examples": ["مدة معتادة للبناء", "وقت متعارف للتصنيع", "فترة عادية للعمل"],
            "exercises": ["كيف يتم تحديد وقت الإنجاز عند عدم الاتفاق؟"]
        },
        {
            "number": "565",
            "text": "يلتزم المقاول بتسليم العمل بعد إتمامه.",
            "explanation": "التزام التسليم - تسليم العمل بعد الانتهاء",
            "concepts": ["التزام التسليم", "بعد الإتمام", "التسليم", "التسلم"],
            "examples": ["تسليم المبنى", "تسليم الآلة", "تسليم المشروع"],
            "exercises": ["ما التزام المقاول بعد إتمام العمل؟"]
        },
        {
            "number": "566",
            "text": "يكون التسليم في المكان المتفق عليه أو في محل إقامة المقاول.",
            "explanation": "مكان التسليم - حسب الاتفاق أو domicilio المقاول",
            "concepts": ["مكان التسليم", "الاتفاق", "محل الإقامة", "المقاول"],
            "examples": ["تسليم في موقع العمل", "تسليم في domicilio المقاول"],
            "exercises": ["أين يتم تسليم العمل؟"]
        },
        {
            "number": "567",
            "text": "يلتزم صاحب العمل بدفع الأجر.",
            "explanation": "التزام صاحب العمل - بدفع الأجر المتفق عليه",
            "concepts": ["التزام صاحب العمل", "دفع الأجر", "السداد", "المقابل"],
            "examples": ["دفع مقابل العمل", "سداد الأجرة", "الوفاء بالمال"],
            "exercises": ["ما التزام صاحب العمل الأساسي؟"]
        },
        {
            "number": "568",
            "text": "يستحق الأجر عند تسليم العمل ما لم يتفق على خلاف ذلك.",
            "explanation": "استحقاق الأجر - عند التسليم ما لم يوجد اتفاق مخالف",
            "concepts": ["استحقاق الأجر", "وقت التسليم", "الاتفاق المخالف", "الاستحقاق"],
            "examples": ["الدفع عند التسليم", "سداد بعد التسليم", "دفع مقدم"],
            "exercises": ["متى يستحق الأجر؟"]
        },
        {
            "number": "569",
            "text": "يجوز دفع الأجر على دفعات حسب إنجاز أجزاء العمل.",
            "explanation": "الدفع على دفعات - حسب مراحل الإنجاز",
            "concepts": ["الدفع على دفعات", "مراحل الإنجاز", "الأجزاء", "التقسيط"],
            "examples": ["دفع حسب الإنجاز", "سداد على مراحل", "تقسيط الأجر"],
            "exercises": ["هل يجوز دفع الأجر على دفعات؟"]
        },
        {
            "number": "570",
            "text": "تسري على عقد المقاولة الأحكام العامة للعقود.",
            "explanation": "الأحكام العامة - تطبق ما لم توجد قواعد خاصة",
            "concepts": ["الأحكام العامة", "العقود", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أركان العقد", "تطبيق آثار العقد"],
            "exercises": ["ما القانون الذي يحكم عقد المقاولة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_parties_obligations_571_to_590():
    """المواد 571-590: التزامات الأطراف في عقد المقاولة"""
    st.markdown("#### 🔄 المواد 571-590: التزامات الأطراف في عقد المقاولة")
    
    articles = [
        {
            "number": "571",
            "text": "يلتزم المقاول بتنفيذ العمل حسب المواصفات المتفق عليها.",
            "explanation": "الالتزام بالمواصفات - التنفيذ حسب الشروط المتفق عليها",
            "concepts": ["الالتزام بالمواصفات", "الشروط المتفق عليها", "المطابقة", "التنفيذ"],
            "examples": ["التنفيذ حسب التصميم", "الالتزام بالقياسات", "مراعاة المواصفات"],
            "exercises": ["ما التزام المقاول regarding المواصفات؟"]
        },
        {
            "number": "572",
            "text": "إذا لم تكن هناك مواصفات مفصلة يلتزم المقاول بتنفيذ العمل حسب العرف.",
            "explanation": "التنفيذ حسب العرف - عند عدم وجود مواصفات مفصلة",
            "concepts": ["التنفيذ حسب العرف", "عدم التفصيل", "العرف", "المتعارف"],
            "examples": ["أعراف البناء", "ممارسات التصنيع", "عادات العمل"],
            "exercises": ["كيف ينفذ العمل عند عدم وجود مواصفات مفصلة؟"]
        },
        {
            "number": "573",
            "text": "يلتزم المقاول بإتمام العمل بكامله.",
            "explanation": "إتمام العمل - التنفيذ الكامل للعمل",
            "concepts": ["إتمام العمل", "الكمال", "الانتهاء", "الإنجاز"],
            "examples": ["إكمال المشروع", "إنهاء جميع الأعمال", "تسليم كامل"],
            "exercises": ["ما مدى التزام المقاول بالإنجاز؟"]
        },
        {
            "number": "574",
            "text": "إذا تعذر إتمام العمل due to سبب لا يد للمقاول فيه سقط التزامه.",
            "explanation": "تعذر الإتمام - سقوط الالتزام عند التعذر غير المسبب",
            "concepts": ["تعذر الإتمام", "سقوط الالتزام", "سبب أجنبي", "القوة القاهرة"],
            "examples": ["كارثة طبيعية", "قرار إداري", "ظرف طارئ"],
            "exercises": ["ماذا عند تعذر إتمام العمل due to سبب أجنبي؟"]
        },
        {
            "number": "575",
            "text": "يلتزم المقاول بضمان العمل لمدة سنة من التسليم.",
            "explanation": "ضمان العمل - لمدة سنة من تاريخ التسليم",
            "concepts": ["ضمان العمل", "سنة واحدة", "تاريخ التسليم", "المسؤولية"],
            "examples": ["ضمان البناء", "ضمان التصنيع", "ضمان التصميم"],
            "exercises": ["ما مدة ضمان المقاول للعمل؟"]
        },
        {
            "number": "576",
            "text": "يشمل الضمان العيوب الخفية التي تظهر خلال مدة الضمان.",
            "explanation": "العيوب الخفية - التي تظهر خلال سنة من التسليم",
            "concepts": ["العيوب الخفية", "مدة الضمان", "الظهور", "الاكتشاف"],
            "examples": ["عيب في الأساسات", "خلل في التصنيع", "خطأ في التصميم"],
            "exercises": ["ما الذي يشمل ضمان المقاول؟"]
        },
        {
            "number": "577",
            "text": "إذا ظهر عيب خلال مدة الضمان يلتزم المقاول بإصلاحه.",
            "explanation": "إصلاح العيوب - الالتزام بالإصلاح خلال مدة الضمان",
            "concepts": ["إصلاح العيوب", "مدة الضمان", "الالتزام", "التصليح"],
            "examples": ["إصلاح الشقوق", "معالجة العيوب", "تصحيح الأخطاء"],
            "exercises": ["ما التزام المقاول عند ظهور عيوب؟"]
        },
        {
            "number": "578",
            "text": "إذا امتنع المقاول عن الإصلاح جاز لصاحب العمل إجراؤه على حسابه.",
            "explanation": "الإصلاح على حساب المقاول - عند امتناعه",
            "concepts": ["الإصلاح على الحساب", "امتناع المقاول", "حق صاحب العمل", "الاسترداد"],
            "examples": ["إصلاح مع الاسترداد", "تصليح وخصم من المستحقات"],
            "exercises": ["ماذا عند امتناع المقاول عن الإصلاح؟"]
        },
        {
            "number": "579",
            "text": "يلتزم صاحب العمل بتسليم الموقع للمقاول.",
            "explanation": "تسليم الموقع - لتمكين المقاول من التنفيذ",
            "concepts": ["تسليم الموقع", "التمكين", "التنفيذ", "الإتاحة"],
            "examples": ["تسليم موقع البناء", "تمكين من الدخول", "إتاحة المكان"],
            "exercises": ["ما التزام صاحب العمل regarding الموقع؟"]
        },
        {
            "number": "580",
            "text": "يلتزم صاحب العمل بتوفير المواد إذا اتفق على ذلك.",
            "explanation": "توفير المواد - عندما يتفق على تزويدها من صاحب العمل",
            "concepts": ["توفير المواد", "الاتفاق", "صاحب العمل", "التزويد"],
            "examples": ["توفير مواد البناء", "تزويد بالخامات", "إمداد بالمواد"],
            "exercises": ["متى يلتزم صاحب العمل بتوفير المواد؟"]
        },
        {
            "number": "581",
            "text": "إذا لم يسلم صاحب العمل الموقع في الوقت المتفق عليه جاز للمقاول المطالبة بالتعويض.",
            "explanation": "جزاء عدم تسليم الموقع - حق المقاول في التعويض",
            "concepts": ["عدم تسليم الموقع", "التعويض", "حق المقاول", "المطالبة"],
            "examples": ["تعويض عن التأخير", "مطالبة بالخسارة", "تعويض عن الضرر"],
            "exercises": ["ماذا عند عدم تسليم صاحب العمل للموقع؟"]
        },
        {
            "number": "582",
            "text": "يلتزم صاحب العمل بدفع الأجر حسب الاتفاق.",
            "explanation": "الالتزام بدفع الأجر - حسب الشروط المتفق عليها",
            "concepts": ["الالتزام بدفع الأجر", "حسب الاتفاق", "الشروط", "الوفاء"],
            "examples": ["الدفع في المواعيد", "السداد حسب الإنجاز", "الوفاء بالمبلغ"],
            "exercises": ["ما التزام صاحب العمل regarding دفع الأجر؟"]
        },
        {
            "number": "583",
            "text": "إذا تأخر صاحب العمل في الدفع جاز للمقاول امتناع عن التنفيذ.",
            "explanation": "حق الامتناع - للمقاول عند تأخر الدفع",
            "concepts": ["حق الامتناع", "تأخر الدفع", "المقاول", "التنفيذ"],
            "examples": ["امتناع عن العمل", "وقف التنفيذ", "تعليق الإنجاز"],
            "exercises": ["متى يجوز للمقاول الامتناع عن التنفيذ؟"]
        },
        {
            "number": "584",
            "text": "يلتزم صاحب العمل بقبول العمل إذا نفذ حسب المواصفات.",
            "explanation": "قبول العمل - عند التنفيذ حسب المواصفات",
            "concepts": ["قبول العمل", "حسب المواصفات", "الاستلام", "التسلم"],
            "examples": ["قبول المبنى", "استلام الآلة", "تسلم المشروع"],
            "exercises": ["ما التزام صاحب العمل regarding قبول العمل؟"]
        },
        {
            "number": "585",
            "text": "إذا رفض صاحب العمل القبول without مبرر اعتبر العمل مقبولاً.",
            "explanation": "الرفض غير المبرر - اعتبار العمل مقبولاً",
            "concepts": ["الرفض غير المبرر", "اعتبار القبول", "عدم المبرر", "التسليم"],
            "examples": ["رفض بدون سبب", "عدم قبول غير مبرر"],
            "exercises": ["ماذا عند رفض صاحب العمل القبول بدون مبرر؟"]
        },
        {
            "number": "586",
            "text": "يلتزم الطرفان بالتعاون لتنفيذ العقد.",
            "explanation": "التزام التعاون - بين المقاول وصاحب العمل",
            "concepts": ["التزام التعاون", "الطرفان", "التنفيذ", "المساعدة"],
            "examples": ["توفير المعلومات", "تسهيل الإجراءات", "المساعدة في التنفيذ"],
            "exercises": ["ما التزام الطرفين regarding التعاون؟"]
        },
        {
            "number": "587",
            "text": "إذا نشأ خلاف حول تفسير العقد يفسر لمصلحة المقاول.",
            "explanation": "تفسير العقد - لمصلحة المقاول عند الاختلاف",
            "concepts": ["تفسير العقد", "مصلحة المقاول", "الاختلاف", "التفسير"],
            "examples": ["تفسير البنود", "فهم الشروط", "تفسير المواصفات"],
            "exercises": ["كيف يفسر العقد عند الاختلاف؟"]
        },
        {
            "number": "588",
            "text": "يجوز للمقاول الرجوع على صاحب العمل بالمصاريف الإضافية إذا طلب تعديلاً.",
            "explanation": "المصاريف الإضافية - عند طلب التعديل من صاحب العمل",
            "concepts": ["المصاريف الإضافية", "طلب التعديل", "الرجوع", "التعويض"],
            "examples": ["تكاليف التغييرات", "مصاريف الإضافات", "تكلفة التعديلات"],
            "exercises": ["متى يجوز للمقاول المطالبة بمصاريف إضافية؟"]
        },
        {
            "number": "589",
            "text": "إذا زادت تكلفة المواد beyond ما متوقع جاز للمقاول طلب زيادة الأجر.",
            "explanation": "زيادة تكلفة المواد - حق المقاول في طلب زيادة الأجر",
            "concepts": ["زيادة تكلفة المواد", "طلب زيادة الأجر", "التكلفة غير المتوقعة", "الظروف"],
            "examples": ["ارتفاع أسعار المواد", "زيادة تكاليف الخامات"],
            "exercises": ["متى يجوز للمقاول طلب زيادة الأجر؟"]
        },
        {
            "number": "590",
            "text": "تسري على التزامات الأطراف أحكام الالتزامات العقدية.",
            "explanation": "الأحكام العامة - تطبيق قواعد الالتزامات العقدية",
            "concepts": ["الالتزامات العقدية", "التطبيق", "القواعد العامة", "الأحكام"],
            "examples": ["تطبيق أحكام التنفيذ", "تطبيق قواعد المسؤولية"],
            "exercises": ["ما القانون الذي يحكم التزامات الأطراف؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_contracting_termination_591_to_600():
    """المواد 591-600: انقضاء عقد المقاولة"""
    st.markdown("#### 📄 المواد 591-600: انقضاء عقد المقاولة")
    
    articles = [
        {
            "number": "591",
            "text": "ينقضي عقد المقاولة بإتمام العمل وتسليمه.",
            "explanation": "انقضاء المقاولة - بالإتمام والتسليم",
            "concepts": ["انقضاء المقاولة", "إتمام العمل", "التسليم", "الانتهاء"],
            "examples": ["انتهاء البناء", "تسليم المشروع", "إكمال التصنيع"],
            "exercises": ["كيف ينقضي عقد المقاولة؟"]
        },
        {
            "number": "592",
            "text": "ينقضي عقد المقاولة بالفسخ.",
            "explanation": "انقضاء المقاولة بالفسخ - بالإرادة أو بحكم القضاء",
            "concepts": ["الفسخ", "انقضاء المقاولة", "الإرادة", "القضاء"],
            "examples": ["فسخ لعدم التنفيذ", "فسخ لعدم الدفع", "فسخ للعيب"],
            "exercises": ["هل ينقضي عقد المقاولة بالفسخ؟"]
        },
        {
            "number": "593",
            "text": "ينقضي عقد المقاولة بهلاك العمل قبل التسليم due to سبب لا يد للمقاول فيه.",
            "explanation": "انقضاء المقاولة بالهلاك - للعمل قبل التسليم due to سبب أجنبي",
            "concepts": ["هلاك العمل", "قبل التسليم", "سبب أجنبي", "انقضاء المقاولة"],
            "examples": ["حريق في المبنى", "تلف الآلة", "دمار المشروع"],
            "exercises": ["متى ينقضي عقد المقاولة بهلاك العمل؟"]
        },
        {
            "number": "594",
            "text": "إذا هلك العمل due to خطأ المقاول يلتزم بالتعويض.",
            "explanation": "هلاك due to خطأ المقاول - الالتزام بالتعويض",
            "concepts": ["هلاك due to خطأ", "التعويض", "المسؤولية", "التلف"],
            "examples": ["حريق due to إهمال", "تلف due to سوء تنفيذ"],
            "exercises": ["من يتحمل هلاك العمل due to خطأ المقاول؟"]
        },
        {
            "number": "595",
            "text": "ينقضي عقد المقاولة بتحقق الشرط الفاسخ.",
            "explanation": "انقضاء المقاولة بالشرط الفاسخ - عند تحقق الشرط المنهي",
            "concepts": ["الشرط الفاسخ", "تحقق الشرط", "انقضاء المقاولة", "الشرط المنهي"],
            "examples": ["شرط فاسخ في العقد", "تحقق الشرط الإنهائي"],
            "exercises": ["كيف ينقضي عقد المقاولة بالشرط الفاسخ؟"]
        },
        {
            "number": "596",
            "text": "ينقضي عقد المقاولة بالإبراء.",
            "explanation": "انقضاء المقاولة بالإبراء - تنازل أحد الطرفين عن حقه",
            "concepts": ["الإبراء", "تنازل", "انقضاء المقاولة", "التخلي"],
            "examples": ["تنازل المقاول", "إبراء صاحب العمل", "تخلي عن الحق"],
            "exercises": ["هل ينقضي عقد المقاولة بالإبراء؟"]
        },
        {
            "number": "597",
            "text": "ينقضي عقد المقاولة بوفاة المقاول إذا كان العمل مرتبطاً بشخصه.",
            "explanation": "الوفاة - انقضاء المقاولة في الأعمال الشخصية",
            "concepts": ["وفاة المقاول", "الأعمال الشخصية", "انقضاء المقاولة", "الشخصية"],
            "examples": ["عمل فني شخصي", "تصميم مرتبط بمهارة", "عمل إبداعي"],
            "exercises": ["هل تنقضي عقود المقاولة بوفاة المقاول؟"]
        },
        {
            "number": "598",
            "text": "ينتقل عقد المقاولة إلى ورثة المقاول ما لم يكن مرتبطاً بشخصه.",
            "explanation": "انتقال المقاولة - إلى الورثة في غير الأعمال الشخصية",
            "concepts": ["انتقال المقاولة", "الورثة", "غير الشخصية", "الاستمرارية"],
            "examples": ["مقاولة بناء تنتقل", "عقد تصنيع يستمر"],
            "exercises": ["هل ينتقل عقد المقاولة إلى الورثة؟"]
        },
        {
            "number": "599",
            "text": "إذا انقضى عقد المقاولة وجب على المقاول رد ما تسلمه من مواد وأدوات.",
            "explanation": "آثار الانقضاء - رد المواد والأدوات",
            "concepts": ["آثار الانقضاء", "رد المواد", "رد الأدوات", "الإعادة"],
            "examples": ["رد المواد المتبقية", "إعادة الأدوات", "تسليم الموجودات"],
            "exercises": ["ما آثار انقضاء عقد المقاولة؟"]
        },
        {
            "number": "600",
            "text": "تسري على انقضاء عقد المقاولة أحكام انقضاء الالتزامات والعقود.",
            "explanation": "الأحكام العامة - تطبيق قواعد انقضاء الالتزامات والعقود",
            "concepts": ["انقضاء الالتزامات", "انقضاء العقود", "التطبيق", "القواعد العامة"],
            "examples": ["تطبيق أحكام الوفاء", "تطبيق قواعد الفسخ"],
            "exercises": ["ما القانون الذي يحكم انقضاء عقد المقاولة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")                                   
# ==========================
# 🏠 الكتاب الرابع: الحقوق العينية (601-800)
# ==========================

def show_book_4_real_rights():
    """الكتاب الرابع: الحقوق العينية - جميع المواد من 601 إلى 800"""
    
    st.markdown("""
    <div class="section-header">
        <h2>🏠 الكتاب الرابع: الحقوق العينية</h2>
        <p>المواد 601-800 - الأحكام الخاصة بالملكية والحقوق العينية الأخرى</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات الأبواب الرئيسية للكتاب الرابع
    real_rights_books = st.tabs([
        "👑 الباب 1: أحكام عامة (601-620)",
        "🏠 الباب 2: الملكية (621-700)", 
        "🛣️ الباب 3: الارتفاق (701-750)",
        "👤 الباب 4: الانتفاع (751-780)",
        "📋 الباب 5: الحقوق العينية الأخرى (781-800)"
    ])

    with real_rights_books[0]:
        show_general_real_rights_601_to_620()
    with real_rights_books[1]:
        show_ownership_621_to_700()
    with real_rights_books[2]:
        show_servitude_701_to_750()
    with real_rights_books[3]:
        show_usufruct_751_to_780()
    with real_rights_books[4]:
        show_other_real_rights_781_to_800()

# ==========================
# 👑 الباب 1: أحكام عامة (601-620)
# ==========================

def show_general_real_rights_601_to_620():
    """المواد 601-620: الأحكام العامة للحقوق العينية"""
    st.markdown("#### 👑 الباب الأول: الأحكام العامة (المواد 601-620)")
    
    articles = [
        {
            "number": "601",
            "text": "الحق العيني هو سلطة مباشرة لشخص على شيء معين تمكنه من اقتضاء منفعة معينة منه، ويكون له بمقتضاها أن يتبعه أينما ذهب ويقدمه على الغير.",
            "explanation": "تعريف الحق العيني - السلطة المباشرة على الشيء التي تتبع الشيء وتقدم على حقوق الغير",
            "concepts": ["الحق العيني", "السلطة المباشرة", "تبعية الحق", "الأولوية على الغير"],
            "examples": ["حق الملكية يتبع العقار إذا بيع", "حق الرهن يتبع المرهون"],
            "exercises": ["ما هو التعريف القانوني للحق العيني؟"]
        },
        {
            "number": "602",
            "text": "تنقسم الحقوق العينية إلى حقوق عينية أصلية وحقوق عينية تبعية.",
            "explanation": "تصنيف الحقوق العينية - تقسيمها إلى أصلية وتبعية حسب طبيعتها",
            "concepts": ["الحقوق العينية الأصلية", "الحقوق العينية التبعية", "التصنيف القانوني"],
            "examples": ["الملكية حق أصلي", "الرهن حق تبعي"],
            "exercises": ["ما هي أنواع الحقوق العينية؟"]
        },
        {
            "number": "603",
            "text": "الحقوق العينية الأصلية هي: الملكية، وحق الارتفاق، وحق الانتفاع، وحق الاستعمال، وحق السكنى.",
            "explanation": "أنواع الحقوق العينية الأصلية - enumeration للحقوق الرئيسية",
            "concepts": ["الملكية", "الارتفاق", "الانتفاع", "الاستعمال", "السكنى"],
            "examples": ["تملك الأرض", "حق المرور", "الانتفاع بالعقار", "استعمال الطريق", "السكن في المنزل"],
            "exercises": ["ما هي الحقوق العينية الأصلية؟"]
        },
        {
            "number": "604",
            "text": "الحقوق العينية التبعية هي التي تتبع حقاً شخصياً لضمان الوفاء به.",
            "explanation": "تعريف الحقوق العينية التبعية - حقوق تضمن الوفاء بالالتزامات",
            "concepts": ["الحقوق التبعية", "الضمان", "الوفاء بالالتزام", "التبعية"],
            "examples": ["الرهن الرسمي", "الرهن الحيازي", "حق الامتياز"],
            "exercises": ["ما هي الحقوق العينية التبعية؟"]
        },
        {
            "number": "605",
            "text": "تكتسب الحقوق العينية على العقار بالتقادم، أو بالحيازة، أو بالعقد، أو بالميراث.",
            "explanation": "طرق كسب الحقوق العينية العقارية - الطرق القانونية لاكتساب الملكية والحقوق",
            "concepts": ["اكتساب الحقوق", "التقادم", "الحيازة", "العقد", "الميراث"],
            "examples": ["كسب الملكية بالتقادم", "التملك بالشراء", "الوراثة"],
            "exercises": ["كيف تكتسب الحقوق العينية على العقار؟"]
        },
        {
            "number": "606",
            "text": "لا يجوز إنشاء حقوق عينية على عقار إلا في الأحوال وبالطرق التي يعينها القانون.",
            "explanation": "مبدأ numerus clausus - حصرية إنشاء الحقوق العينية حسب ما ينص عليه القانون فقط",
            "concepts": ["مبدأ numerus clausus", "حصـر الحقوق", "الطرق القانونية", "الاستثناء"],
            "examples": ["لا يجوز إنشاء حق عيني جديد باتفاق الأطراف", "الحقوق محددة بنص القانون"],
            "exercises": ["هل يمكن إنشاء حقوق عينية جديدة باتفاق الأطراف؟"]
        },
        {
            "number": "607",
            "text": "تسري على الحقوق العينية مبدأ العلنية فيما يتعلق بالعقارات.",
            "explanation": "مبدأ العلنية - ضرورة شهر الحقوق العينية العقارية لحماية الغير",
            "concepts": ["مبدأ العلنية", "الشهر", "حماية الغير", "السجل العقاري"],
            "examples": ["تسجيل عقد البيع في السجل العقاري", "شهر الرهن الرسمي"],
            "exercises": ["ما معنى مبدأ العلنية في الحقوق العينية؟"]
        },
        {
            "number": "608",
            "text": "يكون للعقار وضع قانوني واحد فقط في السجل العقاري.",
            "explanation": "وحدة الوضع القانوني - لكل عقار وضع واحد في السجل العقاري",
            "concepts": ["وحدة الوضع القانوني", "السجل العقاري", "الوحدة", "التسجيل"],
            "examples": ["لا يمكن تسجيل عقار في سجلين", "كل عقار له رقم مسجل واحد"],
            "exercises": ["ما معنى وحدة الوضع القانوني للعقار؟"]
        },
        {
            "number": "609",
            "text": "تسجيل الحق العيني في السجل العقاري يكون دليلاً كافياً على ثبوته في مواجهة الكافة.",
            "explanation": "قوة التسجيل - الدليل الكافي على ثبوت الحقوق العينية المسجلة",
            "concepts": ["قوة التسجيل", "الدليل الكافي", "مواجهة الكافة", "الحجية"],
            "examples": ["التسجيل يكفي لإثبات الملكية", "لا يحتاج إلى إثبات آخر"],
            "exercises": ["ما قوة التسجيل في السجل العقاري؟"]
        },
        {
            "number": "610",
            "text": "لا يجوز التنازل عن الحق العيني أو الرجوع فيه إلا بالشكل الذي يعينه القانون.",
            "explanation": "شكلية التنازل - ضرورة اتباع الأشكال القانونية في التصرف بالحقوق العينية",
            "concepts": ["شكلية التنازل", "الأشكال القانونية", "التصرف", "الرجوع"],
            "examples": ["التنازل عن الملكية بعقد رسمي", "الإبراء من الرهن بالشكل القانوني"],
            "exercises": ["كيف يتم التنازل عن الحق العيني؟"]
        },
        {
            "number": "611",
            "text": "ينقضي الحق العيني بزوال سببه أو بهلاك المحل أو بالتنازل أو بالتقادم.",
            "explanation": "أسباب انقضاء الحقوق العينية - الطرق التي تنتهي بها الحقوق",
            "concepts": ["انقضاء الحقوق", "زوال السبب", "هلاك المحل", "التنازل", "التقادم"],
            "examples": ["انقضاء الارتفاق بهلاك العقار", "سقوط الحق بالتقادم"],
            "exercises": ["كيف تنقضي الحقوق العينية؟"]
        },
        {
            "number": "612",
            "text": "تسري على الحقوق العينية أحكام الشيوع إذا تعدد أصحاب الحق.",
            "explanation": "تطبيق أحكام الشيوع - عند تعدد ملاك الحق العيني",
            "concepts": ["الشيوع", "تعدد الملاك", "الحصص", "الإدارة المشتركة"],
            "examples": ["ملكية شائعة لعقار", "تعدد أصحاب حق الارتفاق"],
            "exercises": ["ما حكم تعدد أصحاب الحق العيني؟"]
        },
        {
            "number": "613",
            "text": "يكون لكل شريك في ملكية شائعة أن يطلب قسمتها، ما لم يكن هناك اتفاق على عدم القسمة.",
            "explanation": "حق طلب القسمة - لكل شريك في الملكية الشائعة",
            "concepts": ["حق القسمة", "الملكية الشائعة", "الاتفاق على عدم القسمة", "الاستثناء"],
            "examples": ["طلب قسمة عقار مشترك", "اتفاق على استمرار الشيوع"],
            "exercises": ["هل يمكن منع قسمة الملكية الشائعة؟"]
        },
        {
            "number": "614",
            "text": "تسري على الحقوق العينية أحكام التقادم المكسب والمسقط.",
            "explanation": "تطبيق أحكام التقادم - التقادم المكسب للملكية والمسقط للحقوق",
            "concepts": ["التقادم المكسب", "التقادم المسقط", "المدد", "الأحكام"],
            "examples": ["كسب الملكية بالتقادم", "سقوط حق الارتفاق بالتقادم"],
            "exercises": ["ما علاقة التقادم بالحقوق العينية؟"]
        },
        {
            "number": "615",
            "text": "مدة التقادم المكسب للملكية العقارية خمس عشرة سنة.",
            "explanation": "مدة التقادم العقاري - 15 سنة لكسب ملكية العقار",
            "concepts": ["التقادم المكسب", "15 سنة", "العقارات", "المدة"],
            "examples": ["كسب ملكية الأرض بعد 15 سنة", "التقادم الطويل"],
            "exercises": ["ما مدة التقادم المكسب للملكية العقارية؟"]
        },
        {
            "number": "616",
            "text": "مدة التقادم المكسب للملكية المنقولة خمس سنوات.",
            "explanation": "مدة التقادم المنقول - 5 سنوات لكسب ملكية المنقول",
            "concepts": ["التقادم المكسب", "5 سنوات", "المنقولات", "المدة القصيرة"],
            "examples": ["كسب ملكية السيارة بعد 5 سنوات", "التقادم القصير"],
            "exercises": ["ما مدة التقادم المكسب للملكية المنقولة؟"]
        },
        {
            "number": "617",
            "text": "لا يسري التقادم على الحقوق العينية المتعلقة بالنظام العام.",
            "explanation": "استثناء التقادم - عدم سريانه على حقوق النظام العام",
            "concepts": ["استثناء التقادم", "النظام العام", "الحقوق الآمرة", "الاستثناءات"],
            "examples": ["حقوق الارتفاق القانونية", "حقوق الطرق العامة"],
            "exercises": ["هل تسري أحكام التقادم على جميع الحقوق العينية؟"]
        },
        {
            "number": "618",
            "text": "تسري على الحقوق العينية أحكام الحيازة وما يترتب عليها من آثار.",
            "explanation": "تطبيق أحكام الحيازة - الآثار المترتبة على الحيازة في الحقوق العينية",
            "concepts": ["الحيازة", "آثار الحيازة", "الحماية", "الاستمرارية"],
            "examples": ["حماية الحيازة", "قرينة الملكية", "استرداد الحيازة"],
            "exercises": ["ما علاقة الحيازة بالحقوق العينية؟"]
        },
        {
            "number": "619",
            "text": "يكون تنفيذ الحقوق العينية في حدود ما يقضي به القانون والعرف.",
            "explanation": "حدود تنفيذ الحقوق - القيود القانونية والعرفية",
            "concepts": ["حدود التنفيذ", "القانون", "العرف", "القيود"],
            "examples": ["تنفيذ حق المرور حسب العرف", "القيود الصحية والبيئية"],
            "exercises": ["ما حدود تنفيذ الحقوق العينية؟"]
        },
        {
            "number": "620",
            "text": "تسري على الحقوق العينية الأحكام العامة للقانون المدني ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق القواعد العامة في حالة عدم وجود نصوص خاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أحكام الالتزامات", "تطبيق قواعد الإثبات"],
            "exercises": ["ما القانون الذي يحكم الحقوق العينية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

# ==========================
# 🏠 الباب 2: الملكية (621-700) - مكتمل الآن
# ==========================

def show_ownership_621_to_700():
    """المواد 621-700: أحكام الملكية - مكتملة الآن"""
    st.markdown("#### 🏠 الباب الثاني: الملكية (المواد 621-700)")
    
    ownership_tabs = st.tabs([
        "📋 أحكام عامة (621-640)",
        "🔄 التصرف في الملكية (641-660)",
        "⚖️ حدود الملكية (661-680)",
        "🏘️ الملكية الشائعة (681-700)"
    ])
    
    with ownership_tabs[0]:
        show_general_ownership_621_to_640()
    with ownership_tabs[1]:
        show_disposal_ownership_641_to_660()
    with ownership_tabs[2]:
        show_limits_ownership_661_to_680()
    with ownership_tabs[3]:
        show_common_ownership_681_to_700()

def show_general_ownership_621_to_640():
    """المواد 621-640: الأحكام العامة للملكية - مكتملة"""
    st.markdown("##### 📋 الأحكام العامة للملكية (621-640)")
    
    articles = [
        {
            "number": "621",
            "text": "الملكية هي حق التصرف في الشيء تصرفاً مطلقاً في حدود القانون.",
            "explanation": "تعريف حق الملكية - السلطة المطلقة في التصرف ضمن الحدود القانونية",
            "concepts": ["تعريف الملكية", "التصرف المطلق", "الحدود القانونية", "السلطة"],
            "examples": ["تملك الأرض والتصرف بها", "بيع الممتلكات", "هبة العقار"],
            "exercises": ["ما هو تعريف حق الملكية؟"]
        },
        {
            "number": "622",
            "text": "للمالك وحده الحق في استعمال الشيء واستغلاله والتصرف فيه.",
            "explanation": "مضمون حق الملكية - الاختصاصات الثلاثة: الاستعمال، الاستغلال، التصرف",
            "concepts": ["الاستعمال", "الاستغلال", "التصرف", "الاختصاصات"],
            "examples": ["السكن في المنزل", "تأجير العقار", "بيع السلعة"],
            "exercises": ["ما هي الاختصاصات التي يتمتع بها المالك؟"]
        },
        {
            "number": "623",
            "text": "يكون للمالك الحق في كل ثمرات الشيء ومنافعه.",
            "explanation": "حق المالك في الثمار والمنافع - الاستفادة من كل ما ينتج عن المملوك",
            "concepts": ["الثمار", "المنافع", "العوائد", "الإيرادات"],
            "examples": ["حصاد المحصول", "إيجار العقار", "أرباح الأسهم"],
            "exercises": ["ما المقصود بثمرات الشيء ومنافعه؟"]
        },
        {
            "number": "624",
            "text": "تمتد ملكية الأرض إلى ما فوقها وإلى ما تحتها من ارتفاق وانخفاض، ما لم يوجد نص قانوني يحد من هذا الامتداد.",
            "explanation": "امتداد الملكية - الشاقولية في الفضاء وتحت الأرض مع القيود القانونية",
            "concepts": ["امتداد الملكية", "الشاقولية", "الفضاء", "باطن الأرض", "القيود"],
            "examples": ["امتداد ملكية الأرض إلى السماء", "القيود على الارتفاق الجوي"],
            "exercises": ["ما مدى امتداد ملكية الأرض؟"]
        },
        {
            "number": "625",
            "text": "تكون الملكية فردية أو مشتركة.",
            "explanation": "أنواع الملكية - فردية أو مشتركة (شائعة)",
            "concepts": ["الملكية الفردية", "الملكية المشتركة", "الشيوع", "التعدد"],
            "examples": ["تملك شخص واحد", "تملك عدة أشخاص لعقار"],
            "exercises": ["ما أنواع الملكية من حيث عدد الملاك؟"]
        },
        {
            "number": "626",
            "text": "تثبت الملكية بسند التمليك أو بالتقادم أو بالميراث.",
            "explanation": "طرق إثبات الملكية - الوثائق الرسمية أو التقادم أو الوراثة",
            "concepts": ["إثبات الملكية", "سند التمليك", "التقادم", "الميراث"],
            "examples": ["عقد بيع رسمي", "كسب بالتقادم", "شهادة وراثة"],
            "exercises": ["كيف تثبت الملكية؟"]
        },
        {
            "number": "627",
            "text": "يعتبر حائز العقار مالكاً له ما لم يثبت العكس.",
            "explanation": "قرينة الملكية - افتراض أن الحائز هو المالك حتى يثبت العكس",
            "concepts": ["قرينة الملكية", "الحائز", "الافتراض", "إثبات العكس"],
            "examples": ["حيازة العقار تقر بملكيته", "إثبات العكس بسند ملكية"],
            "exercises": ["ما معنى قرينة الملكية للحائز؟"]
        },
        {
            "number": "628",
            "text": "تسري على الملكية أحكام الحيازة والحماية التي يقررها القانون.",
            "explanation": "حماية الملكية - بالحيازة والطرق القانونية الأخرى",
            "concepts": ["حماية الملكية", "الحيازة", "الحماية القانونية", "الدفاع"],
            "examples": ["استرداد الملكية", "منع التعرض", "دعوى الملكية"],
            "exercises": ["كيف تحمي الملكية؟"]
        },
        {
            "number": "629",
            "text": "يكون للمالك الحق في طرد كل من يتعدى على ملكيته دون وجه حق.",
            "explanation": "حق الطرد - إزالة التعدي على الملكية",
            "concepts": ["حق الطرد", "التعدي", "دون وجه حق", "الإزالة"],
            "examples": ["طرد معتدي على الأرض", "إزالة تعدي على العقار"],
            "exercises": ["ما حق المالك تجاه المعتدي على ملكيته؟"]
        },
        {
            "number": "630",
            "text": "يجوز للمالك أن يدفع عن ملكيته بطريق القوة المعقولة إذا كان ذلك ضرورياً لدفع تعدٍ حاضر.",
            "explanation": "الدفاع الشرعي عن الملكية - باستخدام القوة المعقولة لدفع التعدي",
            "concepts": ["الدفاع الشرعي", "القوة المعقولة", "التعدي الحاضر", "الضرورة"],
            "examples": ["منع دخول بالقوة", "إزالة اعتداء فوري"],
            "exercises": ["متى يجوز استخدام القوة للدفاع عن الملكية؟"]
        },
        {
            "number": "631",
            "text": "تسري على الملكية أحكام التقادم المكسب والمسقط.",
            "explanation": "تطبيق أحكام التقادم - على حق الملكية",
            "concepts": ["التقادم المكسب", "التقادم المسقط", "الملكية", "التطبيق"],
            "examples": ["كسب الملكية بالتقادم", "سقوط حق المطالبة"],
            "exercises": ["ما علاقة التقادم بالملكية؟"]
        },
        {
            "number": "632",
            "text": "مدة التقادم المكسب للملكية العقارية خمس عشرة سنة.",
            "explanation": "المدة القانونية - 15 سنة لكسب ملكية العقار",
            "concepts": ["15 سنة", "العقارات", "التقادم الطويل", "المدة"],
            "examples": ["كسب ملكية الأرض بعد 15 سنة"],
            "exercises": ["ما مدة التقادم المكسب للعقارات؟"]
        },
        {
            "number": "633",
            "text": "مدة التقادم المكسب للملكية المنقولة خمس سنوات.",
            "explanation": "المدة القصيرة - 5 سنوات لكسب ملكية المنقول",
            "concepts": ["5 سنوات", "المنقولات", "التقادم القصير", "المدة"],
            "examples": ["كسب ملكية السيارة بعد 5 سنوات"],
            "exercises": ["ما مدة التقادم المكسب للمنقولات؟"]
        },
        {
            "number": "634",
            "text": "يشترط في التقادم أن تكون الحيازة هادئة ومستمرة وغير متقطعة.",
            "explanation": "شروط التقادم - الهدوء والاستمرار وعدم الانقطاع",
            "concepts": ["شروط التقادم", "الحيازة الهادئة", "الاستمرارية", "عدم الانقطاع"],
            "examples": ["حيازة مستمرة لسنوات", "عدم وجود منازعات"],
            "exercises": ["ما شروط صحة التقادم؟"]
        },
        {
            "number": "635",
            "text": "لا يسري التقادم على أملاك الدولة العامة.",
            "explanation": "استثناء أملاك الدولة - عدم سريان التقادم عليها",
            "concepts": ["استثناء التقادم", "أملاك الدولة", "المال العام", "الحماية"],
            "examples": ["الطرق العامة", "المباني الحكومية", "الحدائق العامة"],
            "exercises": ["هل يسري التقادم على أملاك الدولة؟"]
        },
        {
            "number": "636",
            "text": "يكون للمالك الحق في التعويض عن الضرر الناتج عن تعدي الغير.",
            "explanation": "حق التعويض - عن الأضرار الناتجة عن التعدي",
            "concepts": ["حق التعويض", "الضرر", "التعدي", "المسؤولية"],
            "examples": ["تعويض عن تلف الممتلكات", "تعويض عن منفعة فائتة"],
            "exercises": ["ما حق المالك عند التعدي على ملكيته؟"]
        },
        {
            "number": "637",
            "text": "يجوز للمالك أن يطلب منع الأعمال التي تسبب ضرراً غير معتاد.",
            "explanation": "المنع الوقائي - منع الأعمال الضارة قبل وقوعها",
            "concepts": ["المنع الوقائي", "الضرر غير المعتاد", "الأعمال الضارة", "الوقاية"],
            "examples": ["منع إنشاء مصنع ملوث", "منع أعمال هدم خطيرة"],
            "exercises": ["متى يجوز للمالك طلب منع الأعمال الضارة؟"]
        },
        {
            "number": "638",
            "text": "تسري على الملكية أحكام القيود الإدارية والصحية.",
            "explanation": "القيود الإدارية - القيود المفروضة للمصلحة العامة",
            "concepts": ["القيود الإدارية", "القيود الصحية", "المصلحة العامة", "التنظيم"],
            "examples": ["قيود البناء", "القيود البيئية", "الشروط الصحية"],
            "exercises": ["ما أنواع القيود التي ترد على الملكية؟"]
        },
        {
            "number": "639",
            "text": "يكون للمالك الحق في استغلال ثروات باطن الأرض في حدود القانون.",
            "explanation": "استغلال باطن الأرض - الحق في المعادن والثروات الطبيعية",
            "concepts": ["باطن الأرض", "الثروات الطبيعية", "المعادن", "الاستغلال"],
            "examples": ["استخراج المعادن", "استغلال المحاجر", "البترول"],
            "exercises": ["ما حق المالك في ثروات باطن الأرض؟"]
        },
        {
            "number": "640",
            "text": "تسري على الملكية الأحكام الخاصة المنظمة لها في القوانين الخاصة.",
            "explanation": "التشريعات الخاصة - القوانين المكملة لأحكام الملكية",
            "concepts": ["القوانين الخاصة", "التنظيم", "التكامل", "التشريعات"],
            "examples": ["قانون الأراضي", "قانون المناجم", "قانون المياه"],
            "exercises": ["ما مكان القوانين الخاصة في تنظيم الملكية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_disposal_ownership_641_to_660():
    """المواد 641-660: التصرف في الملكية - مكتملة الآن"""
    st.markdown("##### 🔄 التصرف في الملكية (641-660)")
    
    articles = [
        {
            "number": "641",
            "text": "يجوز للمالك أن يتصرف في ملكيته بجميع التصرفات القانونية.",
            "explanation": "حرية التصرف - للمالك الحق في جميع التصرفات المشروعة",
            "concepts": ["حرية التصرف", "التصرفات القانونية", "المشروعية", "البيع", "الهبة"],
            "examples": ["بيع العقار", "هبة المنقول", "الرهن"],
            "exercises": ["ما مدى حرية المالك في التصرف بملكيته؟"]
        },
        {
            "number": "642",
            "text": "يكون التصرف في العقار بعقد رسمي مسجل في السجل العقاري.",
            "explanation": "شكلية التصرف في العقار - ضرورة التوثيق الرسمي والتسجيل",
            "concepts": ["العقد الرسمي", "السجل العقاري", "الشكلية", "التسجيل"],
            "examples": ["عقد بيع رسمي", "تسجيل الهبة", "توثيق الرهن"],
            "exercises": ["ما الشكل المطلوب للتصرف في العقار؟"]
        },
        {
            "number": "643",
            "text": "ينقل عقد البيع ملكية المبيع من وقت انعقاده.",
            "explanation": "نقل الملكية في البيع - من وقت إبرام العقد لا التسليم",
            "concepts": ["نقل الملكية", "وقت الانعقاد", "عقد البيع", "التسليم"],
            "examples": ["تملك المشتري من تاريخ العقد", "نقل الملكية قبل التسليم الفعلي"],
            "exercises": ["متى تنتقل الملكية في عقد البيع؟"]
        },
        {
            "number": "644",
            "text": "يجوز للمالك أن يرتهن ملكيته ضماناً للوفاء بدين.",
            "explanation": "الرهن - التصرف التبعي لضمان الوفاء بالدين",
            "concepts": ["الرهن", "الضمان", "الوفاء بالدين", "التصرف التبعي"],
            "examples": ["رهن عقاري", "رهن منقول", "ضمان القرض"],
            "exercises": ["هل يجوز للمالك رهن ملكيته؟"]
        },
        {
            "number": "645",
            "text": "لا يجوز للمالك أن يتصرف في ملكيته تصرفاً مجانياً بإضرار بدائنيه.",
            "explanation": "منع الإضرار بالدائنين - حظر التصرفات المجانية التي تضر بالدائنين",
            "concepts": ["منع الإضرار", "الدائنون", "التصرف المجاني", "الحماية"],
            "examples": ["الهبة بإضرار بالدائنين", "الوصية المجحفة"],
            "exercises": ["ما قيود التصرف المجاني على المالك؟"]
        },
        {
            "number": "646",
            "text": "يجوز للمالك أن يهب ملكيته للغير بعقد رسمي.",
            "explanation": "الهبة - التصرف المجاني بالملكية",
            "concepts": ["الهبة", "التصرف المجاني", "العقد الرسمي", "المنفعة"],
            "examples": ["هبة عقار", "هبة منقول", "هبة رسمية"],
            "exercises": ["كيف تتم الهبة؟"]
        },
        {
            "number": "647",
            "text": "يكون للواهب الرجوع في هبته قبل القبض.",
            "explanation": "حق الرجوع في الهبة - قبل التسليم الفعلي",
            "concepts": ["الرجوع في الهبة", "قبل القبض", "حق الواهب", "الإلغاء"],
            "examples": ["إلغاء الهبة قبل التسليم", "التراجع عن الهبة"],
            "exercises": ["متى يجوز الرجوع في الهبة؟"]
        },
        {
            "number": "648",
            "text": "يجوز للمالك أن يوصي بجزء من ملكيته في حدود الثلث.",
            "explanation": "الوصية - التصرف بعد الموت في حدود الثلث",
            "concepts": ["الوصية", "حدود الثلث", "التصرف بعد الموت", "القيود"],
            "examples": ["الوصية بثلث التركة", "الوصية بعقار"],
            "exercises": ["ما حدود الوصية؟"]
        },
        {
            "number": "649",
            "text": "لا وصية لوارث إلا برضا الورثة.",
            "explanation": "منع الوصية للوارث - إلا بموافقة الورثة الآخرين",
            "concepts": ["منع الوصية", "الوارث", "رضا الورثة", "الاستثناء"],
            "examples": ["الوصية للابن برضا الإخوة", "عدم جواز الوصية للزوجة"],
            "exercises": ["هل تجوز الوصية للوارث؟"]
        },
        {
            "number": "650",
            "text": "يجوز للمالك أن يوقف ملكيته على جهة برية.",
            "explanation": "الوقف - تحبيس الأصل وتسبيل المنفعة",
            "concepts": ["الوقف", "التحبيس", "التسبيل", "الجهة البرية"],
            "examples": ["وقف عقار على مسجد", "وقف منقول على مدرسة"],
            "exercises": ["ما هو الوقف؟"]
        },
        {
            "number": "651",
            "text": "يكون الوقف بعقد أو بوصية.",
            "explanation": "طرق إنشاء الوقف - بالعقد أو الوصية",
            "concepts": ["إنشاء الوقف", "العقد", "الوصية", "الطرق"],
            "examples": ["عقد وقف", "وصية بالوقف"],
            "exercises": ["كيف ينشأ الوقف؟"]
        },
        {
            "number": "652",
            "text": "لا يجوز الرجوع في الوقف بعد تمامه.",
            "explanation": "لزوم الوقف - عدم جواز الرجوع بعد الإتمام",
            "concepts": ["لزوم الوقف", "عدم الرجوع", "الإتمام", "الثبوت"],
            "examples": ["ثبوت الوقف بعد التنفيذ", "عدم إلغاء الوقف"],
            "exercises": ["هل يجوز الرجوع في الوقف؟"]
        },
        {
            "number": "653",
            "text": "يجوز للمالك أن يؤجر ملكيته للغير.",
            "explanation": "الإيجار - تمليك المنفعة مقابل الأجر",
            "concepts": ["الإيجار", "تمليك المنفعة", "الأجر", "المقابل"],
            "examples": ["إيجار عقار", "إيجار منقول", "عقد إيجار"],
            "exercises": ["ما هو عقد الإيجار؟"]
        },
        {
            "number": "654",
            "text": "يكون عقد الإيجار لمدة معينة أو غير معينة.",
            "explanation": "مدة الإيجار - محددة أو غير محددة",
            "concepts": ["مدة الإيجار", "محددة", "غير محددة", "التوقيت"],
            "examples": ["إيجار سنوي", "إيجار شهري", "إيجار بدون مدة"],
            "exercises": ["ما أنواع مدة الإيجار؟"]
        },
        {
            "number": "655",
            "text": "ينتهي الإيجار بانتهاء المدة أو بفسخ العقد.",
            "explanation": "انتهاء الإيجار - بالمدة أو الفسخ",
            "concepts": ["انتهاء الإيجار", "انتهاء المدة", "الفسخ", "الإنهاء"],
            "examples": ["انتهاء مدة العقد", "فسخ للإخلال بالشروط"],
            "exercises": ["كيف ينتهي عقد الإيجار؟"]
        },
        {
            "number": "656",
            "text": "يجوز للمالك أن يرهن ملكيته رهناً رسمياً أو حيازياً.",
            "explanation": "أنواع الرهن - الرسمي للعقار والحيازي للمنقول",
            "concepts": ["الرهن الرسمي", "الرهن الحيازي", "العقار", "المنقول"],
            "examples": ["رهن عقاري رسمي", "رهن منقول حيازي"],
            "exercises": ["ما أنواع الرهن؟"]
        },
        {
            "number": "657",
            "text": "يكون للدائن المرتهن حق الأولوية في استيفاء دينه من ثمن الشيء المرهون.",
            "explanation": "حق الأولوية - للأدنى المرتهن في الاستيفاء",
            "concepts": ["حق الأولوية", "الدائن المرتهن", "الاستيفاء", "الثمن"],
            "examples": ["الأولوية في بيع العقار المرهون"],
            "exercises": ["ما هو حق الأولوية للدائن المرتهن؟"]
        },
        {
            "number": "658",
            "text": "ينقضي الرهن بالوفاء بالدين أو بالإبراء.",
            "explanation": "انقضاء الرهن - بسداد الدين أو التنازل",
            "concepts": ["انقضاء الرهن", "الوفاء", "الإبراء", "السداد"],
            "exercises": ["كيف ينقضي الرهن؟"]
        },
        {
            "number": "659",
            "text": "يجوز للمالك أن ينقل ملكيته بعوض أو بغير عوض.",
            "explanation": "أنواع التصرف - بعوض (مع مقابل) أو بغير عوض (بدون مقابل)",
            "concepts": ["التصرف بعوض", "التصرف بغير عوض", "المقابل", "المنفعة"],
            "examples": ["البيع (بعوض)", "الهبة (بغير عوض)"],
            "exercises": ["ما أنواع التصرف في الملكية من حيث العوض؟"]
        },
        {
            "number": "660",
            "text": "تسري على التصرف في الملكية أحكام العقود العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - تطبيق قواعد العقود مع الاستثناءات",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الاستثناء"],
            "examples": ["تطبيق أركان العقد", "تطبيق شروط الصحة"],
            "exercises": ["ما القانون الذي يحكم التصرف في الملكية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_limits_ownership_661_to_680():
    """المواد 661-680: حدود الملكية - مكتملة الآن"""
    st.markdown("##### ⚖️ حدود الملكية (661-680)")
    
    articles = [
        {
            "number": "661",
            "text": "يكون استعمال حق الملكية في حدود القانون والعرف دون إضرار بالغير.",
            "explanation": "حدود الاستعمال - وفق القانون والعرف وبدون ضرر",
            "concepts": ["حدود الاستعمال", "القانون", "العرف", "عدم الإضرار"],
            "examples": ["الاستعمال المعتاد", "مراعاة الجيران", "الالتزام بالعرف"],
            "exercises": ["ما حدود استعمال حق الملكية؟"]
        },
        {
            "number": "662",
            "text": "لا تجوز التعسف في استعمال الحق.",
            "explanation": "منع التعسف - عدم جواز الاستعمال غير المشروع للحق",
            "concepts": ["منع التعسف", "استعمال الحق", "الإساءة", "المنع"],
            "examples": ["إزعاج الجيران", "تلويث البيئة", "إعاقة الطرق"],
            "exercises": ["ما معنى التعسف في استعمال الحق؟"]
        },
        {
            "number": "663",
            "text": "يلتزم المالك بعدم إلحاق الضرر بالجيران.",
            "explanation": "الالتزام بعدم الإضرار - بالجوار والمجاورين",
            "concepts": ["عدم الإضرار", "الجيران", "الالتزام", "الحماية"],
            "examples": ["منع الدخان المؤذي", "منع الضوضاء", "منع التلوث"],
            "exercises": ["ما التزام المالك تجاه جيرانه؟"]
        },
        {
            "number": "664",
            "text": "يكون للجيران حق الشكوى من الأعمال المضرة بالصحة أو الراحة.",
            "explanation": "حق الشكوى - للجيران من الأعمال الضارة",
            "concepts": ["حق الشكوى", "الأعمال المضرة", "الصحة", "الراحة"],
            "examples": ["شكوى من المصانع الملوثة", "شكوى من الضوضاء"],
            "exercises": ["ما حق الجيران عند الإضرار بهم؟"]
        },
        {
            "number": "665",
            "text": "يلتزم المالك بعدم إجراء تعديات على أملاك الجيران.",
            "explanation": "منع التعدي - على ملكية الجيران",
            "concepts": ["منع التعدي", "أملاك الجيران", "الحدود", "الحرمة"],
            "examples": ["عدم التعدي على الأرض", "احترام الحدود", "عدم الهدم المشترك"],
            "exercises": ["ما التزام المالك تجاه أملاك الجيران؟"]
        },
        {
            "number": "666",
            "text": "يكون للمالك الحق في منع الجيران من إجراء تعديات على ملكيته.",
            "explanation": "حق المنع - من تعديات الجيران",
            "concepts": ["حق المنع", "تعديات الجيران", "الحماية", "الدفاع"],
            "examples": ["منع البناء المتعدي", "منع التسور المشترك"],
            "exercises": ["ما حق المالك عند تعدي الجيران؟"]
        },
        {
            "number": "667",
            "text": "تسري على العقارات المجاورة أحكام الجوار المنظمة في القانون.",
            "explanation": "أحكام الجوار - القواعد المنظمة للعلاقات بين المتجاورين",
            "concepts": ["أحكام الجوار", "العقارات المجاورة", "العلاقات", "التنظيم"],
            "examples": ["مسافات البناء", "حقوق المرور", "المجاري والمياه"],
            "exercises": ["ما هي أحكام الجوار؟"]
        },
        {
            "number": "668",
            "text": "يكون للمالك الحق في استعمال الطرق العامة والمرافق العمومية.",
            "explanation": "حق الاستعمال - للطرق والمرافق العامة",
            "concepts": ["حق الاستعمال", "الطرق العامة", "المرافق العمومية", "المنفعة"],
            "examples": ["استعمال الطرق", "استخدام المياه", "الصرف الصحي"],
            "exercises": ["ما حق المالك في الطرق والمرافق؟"]
        },
        {
            "number": "669",
            "text": "يلتزم المالك بدفع الرسوم والضرائب المفروضة على ملكيته.",
            "explanation": "الالتزامات المالية - الرسوم والضرائب المستحقة",
            "concepts": ["الرسوم", "الضرائب", "الالتزامات المالية", "الدفع"],
            "examples": ["ضريبة العقار", "رسول الخدمات", "الرسوم البلدية"],
            "exercises": ["ما الالتزامات المالية على المالك؟"]
        },
        {
            "number": "670",
            "text": "يجوز نزع ملكية العقار للمنفعة العامة مقابل تعويض عادل.",
            "explanation": "نزع الملكية - للمنفعة العامة مع التعويض",
            "concepts": ["نزع الملكية", "المنفعة العامة", "التعويض العادل", "الإجبار"],
            "examples": ["نزع ملكية لشق طرق", "نزع ملكية لمشاريع تنموية"],
            "exercises": ["متى يجوز نزع الملكية؟"]
        },
        {
            "number": "671",
            "text": "يكون التعويض في نزع الملكية بقيمة العقار وقت النزع.",
            "explanation": "تقدير التعويض - بقيمة السوق وقت النزع",
            "concepts": ["تقدير التعويض", "قيمة السوق", "وقت النزع", "التقويم"],
            "examples": ["تعويض بقيمة السوق", "تقويم من الخبراء"],
            "exercises": ["كيف يقدر التعويض في نزع الملكية؟"]
        },
        {
            "number": "672",
            "text": "تسري على الملكية القيود المفروضة للمصلحة العامة.",
            "explanation": "قيود المصلحة العامة - القيود الإدارية والتنظيمية",
            "concepts": ["قيود المصلحة العامة", "الإدارة", "التنظيم", "القيود"],
            "examples": ["قيود البناء", "القيود البيئية", "شروط السلامة"],
            "exercises": ["ما أنواع القيود المفروضة للمصلحة العامة؟"]
        },
        {
            "number": "673",
            "text": "يكون للمالك الحق في طلب إزالة القيود غير المشروعة.",
            "explanation": "حق إزالة القيود - عندما تكون غير قانونية",
            "concepts": ["إزالة القيود", "غير المشروعة", "الحق في الطلب", "الإلغاء"],
            "examples": ["طلب إلغاء قرار إداري", "إزالة قيود غير قانونية"],
            "exercises": ["ما حق المالك تجاه القيود غير المشروعة؟"]
        },
        {
            "number": "674",
            "text": "يلتزم المالك بمراعاة القيود الصحية والبيئية.",
            "explanation": "الالتزامات الصحية - المراعاة للشروط الصحية والبيئية",
            "concepts": ["القيود الصحية", "القيود البيئية", "المراعاة", "الالتزام"],
            "examples": ["مراعاة شروط الصحة", "الالتزام بالمعايير البيئية"],
            "exercises": ["ما الالتزامات الصحية على المالك؟"]
        },
        {
            "number": "675",
            "text": "تسري على الملكية أحكام التخطيط العمراني والبناء.",
            "explanation": "التخطيط العمراني - القواعد المنظمة للبناء والتطوير",
            "concepts": ["التخطيط العمراني", "قواعد البناء", "التنظيم", "المخططات"],
            "examples": ["التزام بمخطط المدينة", "شروط البناء", "الارتفاقات"],
            "exercises": ["ما علاقة التخطيط العمراني بالملكية؟"]
        },
        {
            "number": "676",
            "text": "يكون للمالك الحق في الاستفادة من التطوير العمراني.",
            "explanation": "حق الاستفادة - من مشاريع التطوير والتحسين",
            "concepts": ["حق الاستفادة", "التطوير العمراني", "التحسين", "المنفعة"],
            "examples": ["الاستفادة من شق الطرق", "زيادة قيمة العقار"],
            "exercises": ["ما حق المالك في التطوير العمراني؟"]
        },
        {
            "number": "677",
            "text": "يلتزم المالك بعدم إعاقة مشاريع التطوير العمراني.",
            "explanation": "عدم الإعاقة - لمشاريع التطوير والتحسين",
            "concepts": ["عدم الإعاقة", "مشاريع التطوير", "التحسين", "التعاون"],
            "examples": ["عدم معارضة شق الطرق", "التعاون مع مشاريع البلدية"],
            "exercises": ["ما التزام المالك تجاه مشاريع التطوير؟"]
        },
        {
            "number": "678",
            "text": "تسري على الملكية أحكام الحفاظ على التراث والآثار.",
            "explanation": "حماية التراث - القيود المفروضة لحماية الآثار والتراث",
            "concepts": ["حماية التراث", "الآثار", "القيود", "الحفاظ"],
            "examples": ["حماية المباني الأثرية", "منع الهدم في المناطق التراثية"],
            "exercises": ["ما قيود حماية التراث على الملكية؟"]
        },
        {
            "number": "679",
            "text": "يكون للمالك الحق في التعويض عن القيود الاستثنائية.",
            "explanation": "حق التعويض - عن القيود غير العادية",
            "concepts": ["حق التعويض", "القيود الاستثنائية", "الضرر", "المسؤولية"],
            "examples": ["تعويض عن قيود الحفاظ على الآثار", "تعويض عن قيود بيئية"],
            "exercises": ["متى يستحق المالك التعويض عن القيود؟"]
        },
        {
            "number": "680",
            "text": "تسري على حدود الملكية الأحكام العامة ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - مع الأولوية للنصوص الخاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق", "الأولوية"],
            "examples": ["تطبيق مبدأ عدم التعسف", "تطبيق أحكام الجوار"],
            "exercises": ["ما القانون الذي يحكم حدود الملكية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_common_ownership_681_to_700():
    """المواد 681-700: الملكية الشائعة - مكتملة الآن"""
    st.markdown("##### 🏘️ الملكية الشائعة (681-700)")
    
    articles = [
        {
            "number": "681",
            "text": "الملكية الشائعة هي ملكية شيء واحد لعدة أشخاص.",
            "explanation": "تعريف الملكية الشائعة - تعدد الملاك لشيء واحد",
            "concepts": ["تعريف الشيوع", "تعدد الملاك", "الشيء الواحد", "المشاركة"],
            "examples": ["تملك عدة أشخاص لعقار", "شركاء في ملكية أرض"],
            "exercises": ["ما هو تعريف الملكية الشائعة؟"]
        },
        {
            "number": "682",
            "text": "يكون لكل شريك في الملكية الشائعة حصة شائعة في الملك.",
            "explanation": "الحصة الشائعة - نصيب كل شريك في الملكية المشتركة",
            "concepts": ["الحصة الشائعة", "النصيب", "الحقوق", "الالتزامات"],
            "examples": ["حصة 50% في العقار", "نصيب متساو بين الشركاء"],
            "exercises": ["ما معنى الحصة الشائعة؟"]
        },
        {
            "number": "683",
            "text": "تكون الحصص متساوية ما لم يقض الاتفاق بغير ذلك.",
            "explanation": "افتراض التساوي - في الحصص ما لم يوجد اتفاق مخالف",
            "concepts": ["افتراض التساوي", "الاتفاق المخالف", "التساوي", "الاستثناء"],
            "examples": ["تساوي الحصص بين الورثة", "تفاوت الحصص بالاتفاق"],
            "exercises": ["كيف توزع الحصص في الملكية الشائعة؟"]
        },
        {
            "number": "684",
            "text": "يكون لكل شريك الحق في استعمال الملك المشترك حسب حصته.",
            "explanation": "حق الاستعمال - حسب الحصة في الملك المشترك",
            "concepts": ["حق الاستعمال", "حسب الحصة", "الملك المشترك", "المنفعة"],
            "examples": ["الاستعمال بنسبة الحصة", "مراعاة حقوق الشركاء"],
            "exercises": ["كيف يمارس الشريك حقه في الاستعمال؟"]
        },
        {
            "number": "685",
            "text": "لا يجوز للشريك أن يغير حالة الملك المشترك دون موافقة الشركاء.",
            "explanation": "منع التغيير الأحادي - دون موافقة باقي الشركاء",
            "concepts": ["منع التغيير", "الموافقة", "الشركاء", "التشاور"],
            "examples": ["منع الهدم دون موافقة", "منع التعديل منفرداً"],
            "exercises": ["هل يجوز للشريك تغيير الملك المشترك منفرداً؟"]
        },
        {
            "number": "686",
            "text": "يكون إدارة الملك المشترك باتفاق الشركاء.",
            "explanation": "طريقة الإدارة - بالاتفاق بين جميع الشركاء",
            "concepts": ["إدارة الملك", "الاتفاق", "الشركاء", "التصويت"],
            "examples": ["اتفاق على الإدارة", "تحديد مدير من الشركاء"],
            "exercises": ["كيف تتم إدارة الملك المشترك؟"]
        },
        {
            "number": "687",
            "text": "إذا تعذر الاتفاق عينت المحكمة مديراً للملك المشترك.",
            "explanation": "التعيين القضائي - عند تعذر الاتفاق بين الشركاء",
            "concepts": ["التعيين القضائي", "المحكمة", "المدير", "الخلاف"],
            "examples": ["تعيين مدير من المحكمة", "حل النزاع بين الشركاء"],
            "exercises": ["متى تتدخل المحكمة في إدارة الملك المشترك؟"]
        },
        {
            "number": "688",
            "text": "يكون لكل شريك الحق في طلب قسمة الملك المشترك.",
            "explanation": "حق طلب القسمة - لكل شريك في أي وقت",
            "concepts": ["حق القسمة", "الطلب", "أي وقت", "المطلق"],
            "examples": ["طلب قسمة العقار", "طلب تقسيم الأرض"],
            "exercises": ["هل يحق لأي شريك طلب القسمة؟"]
        },
        {
            "number": "689",
            "text": "لا يجوز الاتفاق على عدم القسمة لمدة تزيد على خمس سنوات.",
            "explanation": "تحديد مدة عدم القسمة - بحد أقصى 5 سنوات",
            "concepts": ["عدم القسمة", "5 سنوات", "الحد الأقصى", "الاتفاق"],
            "examples": ["اتفاق على عدم القسمة لـ3 سنوات", "عدم جواز الاتفاق الدائم"],
            "exercises": ["ما المدة القصوى لاتفاق عدم القسمة؟"]
        },
        {
            "number": "690",
            "text": "تتم القسمة باتفاق الشركاء أو بحكم القضاء.",
            "explanation": "طرق القسمة - بالتراضي أو بالقضاء",
            "concepts": ["طرق القسمة", "الاتفاق", "القضاء", "التراضي"],
            "examples": ["قسمة ودية", "قسمة قضائية"],
            "exercises": ["كيف تتم قسمة الملك المشترك؟"]
        },
        {
            "number": "691",
            "text": "إذا تعذرت القسمة العينية بيع الملك وقسم ثمنه.",
            "explanation": "القسمة بالبيع - عندما تكون القسمة العينية مستحيلة",
            "concepts": ["القسمة بالبيع", "تعذر القسمة", "الثمن", "التوزيع"],
            "examples": ["بيع العقار وتوزيع الثمن", "القسمة النقدية"],
            "exercises": ["ماذا عند تعذر القسمة العينية؟"]
        },
        {
            "number": "692",
            "text": "يكون لكل شinker الحق في البيع أو الرهن لحصته.",
            "explanation": "التصرف في الحصة - البيع أو الرهن للحصة الشائعة",
            "concepts": ["التصرف في الحصة", "البيع", "الرهن", "الحصة الشائعة"],
            "examples": ["بيع الحصة الشائعة", "رهن النصيب"],
            "exercises": ["هل يجوز للشinker التصرف في حصته؟"]
        },
        {
            "number": "693",
            "text": "يكون للشركاء حق الشفعة في الحصة المبيعة.",
            "explanation": "حق الشفعة - أولوية الشركاء في شراء الحصة",
            "concepts": ["حق الشفعة", "الأولوية", "الشركاء", "الشراء"],
            "examples": ["شفعة الشريك", "الأولوية في الشراء"],
            "exercises": ["ما هو حق الشفعة؟"]
        },
        {
            "number": "694",
            "text": "يمارس حق الشفعة خلال مدة معينة من الإعلان عن البيع.",
            "explanation": "ممارسة الشفعة - خلال مدة محددة من العلم بالبيع",
            "concepts": ["ممارسة الشفعة", "المدة", "الإعلان", "المهلة"],
            "examples": ["الشفعة خلال 30 يوماً", "المهلة القانونية"],
            "exercises": ["ما المدة لممارسة حق الشفعة؟"]
        },
        {
            "number": "695",
            "text": "تسري على المصاريف والمنافع أحكام الحصص.",
            "explanation": "توزيع المصاريف والمنافع - حسب أنصبة الشركاء",
            "concepts": ["المصاريف", "المنافع", "الحصص", "التوزيع"],
            "examples": ["توزيع مصاريف الصيانة", "تقسيم الإيرادات"],
            "exercises": ["كيف توزع المصاريف والمنافع؟"]
        },
        {
            "number": "696",
            "text": "يكون الشركاء متضامنين في الالتزامات المتعلقة بالملك المشترك.",
            "explanation": "التضامن في الالتزامات - مسؤولية جماعية عن الالتزامات",
            "concepts": ["التضامن", "الالتزامات", "المسؤولية الجماعية", "الشركاء"],
            "examples": ["تضامن في دفع الضرائب", "مسؤولية عن ديون الملك"],
            "exercises": ["ما طبيعة مسؤولية الشركاء عن الالتزامات؟"]
        },
        {
            "number": "697",
            "text": "ينقضي الشيوع بالقسمة أو باتحاد الذمة.",
            "explanation": "انقضاء الشيوع - بالقسمة أو اتحاد الملاك",
            "concepts": ["انقضاء الشيوع", "القسمة", "اتحاد الذمة", "الزوال"],
            "examples": ["انتهاء الشيوع بالقسمة", "اتحاد ملكية الشركاء"],
            "exercises": ["كيف ينقضي الشيوع؟"]
        },
        {
            "number": "698",
            "text": "تسري على الملكية الشائعة أحكام الوكالة بالضرورة.",
            "explanation": "الوكالة بالضرورة - في التصرفات الضرورية",
            "concepts": ["الوكالة بالضرورة", "الضرورة", "التصرفات", "الاستثناء"],
            "examples": ["تصرف ضروري لحماية الملك", "إنفاق ضروري للصيانة"],
            "exercises": ["ما معنى الوكالة بالضرورة؟"]
        },
        {
            "number": "699",
            "text": "يكون لكل شinker الحق في المعلومات عن إدارة الملك المشترك.",
            "explanation": "حق المعلومة - للشinker عن الإدارة والتصرفات",
            "concepts": ["حق المعلومة", "الإدارة", "الشفافية", "المعلومات"],
            "examples": ["طلب كشف بالمصاريف", "معرفة القرارات الإدارية"],
            "exercises": ["ما حق الشinker في المعلومات؟"]
        },
        {
            "number": "700",
            "text": "تسري على الملكية الشائعة الأحكام العامة للملكية ما لم يوجد نص مخالف.",
            "explanation": "الأحكام العامة - مع مراعاة خصوصية الشيوع",
            "concepts": ["الأحكام العامة", "النصوص المخالفة", "الخصوصية", "التطبيق"],
            "examples": ["تطبيق أحكام الملكية", "استثناءات الشيوع"],
            "exercises": ["ما القانون الذي يحكم الملكية الشائعة؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
# ==========================
# 🛣️ الباب 3: الارتفاق (701-750)
# ==========================

def show_servitude_701_to_750():
    """المواد 701-750: أحكام الارتفاق"""
    st.markdown("#### 🛣️ الباب الثالث: الارتفاق (المواد 701-750)")
    
    articles = [
        {
            "number": "701",
            "text": "الارتفاق حق عيني على عقار لصالح عقار آخر مملوك لشخص آخر.",
            "explanation": "تعريف حق الارتفاق - حق على عقار لصالح عقار مجاور",
            "concepts": ["تعريف الارتفاق", "العقار المرتفق", "العقار المرتفق به", "المنفعة"],
            "examples": ["حق المرور", "حق المجرى", "حق المسيل"],
            "exercises": ["ما هو تعريف حق الارتفاق؟"]
        },
        {
            "number": "702",
            "text": "ينشأ الارتفاق إما بال قانون أو بالاتفاق أو بالتقادم.",
            "explanation": "مصادر حق الارتفاق - الطرق القانونية لاكتساب الحق",
            "concepts": ["مصادر الارتفاق", "القانون", "الاتفاق", "التقادم"],
            "examples": ["ارتفاق قانوني للمرور", "ارتفاق اتفاقي", "ارتفاق مكتسب بالتقادم"],
            "exercises": ["كيف ينشأ حق الارتفاق؟"]
        },
        {
            "number": "703",
            "text": "يكون الارتفاق إيجابياً أو سلبياً.",
            "explanation": "أنواع الارتفاق - إيجابي (أداء عمل) أو سلبي (امتناع عن عمل)",
            "concepts": ["الارتفاق الإيجابي", "الارتفاق السلبي", "الأداء", "الامتناع"],
            "examples": ["حق المرور (إيجابي)", "حق عدم البناء (سلبي)"],
            "exercises": ["ما أنواع الارتفاق من حيث الطبيعة؟"]
        },
        {
            "number": "704",
            "text": "يلتزم مالك العقار المرتفق به بتقدير أداء الارتفاق.",
            "explanation": "التزام مالك العقار المرتفق به - تحمل أداء الارتفاق",
            "concepts": ["الالتزام بالأداء", "العقار المرتفق به", "التقدير", "التحمل"],
            "examples": ["تحمل مرور الجيران", "تحمل مجرى المياه"],
            "exercises": ["ما التزام مالك العقار المرتفق به؟"]
        },
        {
            "number": "705",
            "text": "ينقضي الارتفاق بهلاك أحد العقارين أو باتحاد ملكيتهما.",
            "explanation": "انقضاء الارتفاق - بهلاك العقارين أو اتحاد ملكيتهما",
            "concepts": ["انقضاء الارتفاق", "هلاك العقار", "اتحاد الملكية", "الزوال"],
            "examples": ["هلاك العقار المرتفق", "تملك العقارين بنفس الشخص"],
            "exercises": ["كيف ينقضي حق الارتفاق؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

# ==========================
# 🛣️ الباب 3: الارتفاق (701-750)
# ==========================

def show_servitude_701_to_750():
    """المواد 701-750: أحكام الارتفاق"""
    st.markdown("#### 🛣️ الباب الثالث: الارتفاق (المواد 701-750)")
    
    articles = [
        {
            "number": "701",
            "text": "الارتفاق حق عيني على عقار لصالح عقار آخر مملوك لشخص آخر.",
            "explanation": "تعريف حق الارتفاق - حق على عقار لصالح عقار مجاور",
            "concepts": ["تعريف الارتفاق", "العقار المرتفق", "العقار المرتفق به", "المنفعة"],
            "examples": ["حق المرور", "حق المجرى", "حق المسيل"],
            "exercises": ["ما هو تعريف حق الارتفاق؟"]
        },
        {
            "number": "702", 
            "text": "ينشأ الارتفاق إما بال قانون أو بالاتفاق أو بالتقادم.",
            "explanation": "مصادر حق الارتفاق - الطرق القانونية لاكتساب الحق",
            "concepts": ["مصادر الارتفاق", "القانون", "الاتفاق", "التقادم"],
            "examples": ["ارتفاق قانوني للمرور", "ارتفاق اتفاقي", "ارتفاق مكتسب بالتقادم"],
            "exercises": ["كيف ينشأ حق الارتفاق؟"]
        },
        {
            "number": "703",
            "text": "يكون الارتفاق إيجابياً أو سلبياً.",
            "explanation": "أنواع الارتفاق - إيجابي (أداء عمل) أو سلبي (امتناع عن عمل)",
            "concepts": ["الارتفاق الإيجابي", "الارتفاق السلبي", "الأداء", "الامتناع"],
            "examples": ["حق المرور (إيجابي)", "حق عدم البناء (سلبي)"],
            "exercises": ["ما أنواع الارتفاق من حيث الطبيعة؟"]
        },
        {
            "number": "704",
            "text": "يلتزم مالك العقار المرتفق به بتقدير أداء الارتفاق.",
            "explanation": "التزام مالك العقار المرتفق به - تحمل أداء الارتفاق", 
            "concepts": ["الالتزام بالأداء", "العقار المرتفق به", "التقدير", "التحمل"],
            "examples": ["تحمل مرور الجيران", "تحمل مجرى المياه"],
            "exercises": ["ما التزام مالك العقار المرتفق به؟"]
        },
        {
            "number": "705",
            "text": "ينقضي الارتفاق بهلاك أحد العقارين أو باتحاد ملكيتهما.",
            "explanation": "انقضاء الارتفاق - بهلاك العقارين أو اتحاد ملكيتهما",
            "concepts": ["انقضاء الارتفاق", "هلاك العقار", "اتحاد الملكية", "الزوال"],
            "examples": ["هلاك العقار المرتفق", "تملك العقارين بنفس الشخص"],
            "exercises": ["كيف ينقضي حق الارتفاق؟"]
        },
        {
            "number": "706",
            "text": "لا يجوز أن يكون الارتفاق لمدة معينة أو تحت شرط فاسخ.",
            "explanation": "طبيعة حق الارتفاق - دائم وغير مرتبط بشرط",
            "concepts": ["الديمومة", "الشرط الفاسخ", "المدة المحددة", "الطبيعة الدائمة"],
            "examples": ["لا يجوز الارتفاق لمدة 5 سنوات", "لا يجوز الارتفاق بشرط"],
            "exercises": ["هل يجوز أن يكون الارتفاق مؤقتاً؟"]
        },
        {
            "number": "707",
            "text": "يترتب على الارتفاق التزامات متقابلة بين المالكين.",
            "explanation": "العلاقة بين المالكين - حقوق والتزامات متبادلة",
            "concepts": ["الالتزامات المتقابلة", "العلاقة العقدية", "الحقوق والواجبات"],
            "examples": ["حق المرور يقابله واجب التحمل"],
            "exercises": ["ما طبيعة العلاقة بين مالكي العقارين؟"]
        },
        {
            "number": "708", 
            "text": "يسري الارتفاق على العقار ويلازمه whoever ينتقل إلى أي يد.",
            "explanation": "ملازمة الارتفاق للعقار - يتبع العقار في جميع حالاته",
            "concepts": ["ملازمة العقار", "انتقال الملكية", "التصرف", "التبعية"],
            "examples": ["يبقى حق المرور بعد بيع العقار"],
            "exercises": ["ما مصير الارتفاق عند بيع العقار؟"]
        },
        {
            "number": "709",
            "text": "لا يجوز التصرف في الارتفاق مستقلاً عن العقار.",
            "explanation": "عدم استقلالية الارتفاق - تابع للعقار ولا يتصرف فيه منفرداً",
            "concepts": ["التبعية للعقار", "عدم الاستقلال", "التصرف المنفرد"],
            "examples": ["لا يمكن بيع حق المرور alone"],
            "exercises": ["هل يمكن بيع الارتفاق بمفرده؟"]
        },
        {
            "number": "710",
            "text": "إذا انقسم العقار المرتفق، بقي الارتفاق قائماً لصالح كل جزء.",
            "explanation": "انقسام العقار المرتفق - استمرار الارتفاق للأجزاء",
            "concepts": ["انقسام العقار", "استمرار الارتفاق", "الأجزاء المنقسمة"],
            "examples": ["تقسيم الأرض مع بقاء حق المرور للجميع"],
            "exercises": ["ما تأثير انقسام العقار المرتفق على الارتفاق؟"]
        },
        {
            "number": "711",
            "text": "إذا انقسم العقار المرتفق به، التزم كل جزء بالارتفاق حسب طبيعته.",
            "explanation": "انقسام العقار المرتفق به - توزع الالتزامات على الأجزاء",
            "concepts": ["انقسام العقار المرتفق به", "توزيع الالتزامات", "الطبيعة الأصلية"],
            "examples": ["تقسيم الأرض مع توزيع عبء المرور"],
            "exercises": ["ما تأثير انقسام العقار المرتفق به؟"]
        },
        {
            "number": "712",
            "text": "لا يجوز توسيع نطاق الارتفاق أو تغيير طريقة استعماله.",
            "explanation": "ثبات نطاق الارتفاق - لا يتعدى حدود ما تم إنشاؤه لأجله",
            "concepts": ["توسيع النطاق", "تغيير الاستعمال", "الحدود الأصلية"],
            "examples": ["لا يجوز تحويل حق المرور إلى حق وقوف"],
            "exercises": ["هل يمكن تعديل نطاق الارتفاق؟"]
        },
        {
            "number": "713",
            "text": "يجوز لمالك العقار المرتفق القيام بالأعمال اللازمة للاستفادة من الارتفاق.",
            "explanation": "حق القيام بالأعمال - لإنجاز الاستفادة من الارتفاق",
            "concepts": ["الأعمال اللازمة", "الاستفادة", "التنفيذ العملي"],
            "examples": ["إصلاح طريق المرور", "تنظيف المجرى"],
            "exercises": ["ما حقوق مالك العقار المرتفق؟"]
        },
        {
            "number": "714",
            "text": "على مالك العقار المرتفق به الامتناع عن كل ما من شأنه الإضرار بالارتفاق أو تعطيل منفعته.",
            "explanation": "التزام بعدم الإضرار - الحفاظ على منفعة الارتفاق",
            "concepts": ["الامتناع عن الإضرار", "الحفاظ على المنفعة", "عدم التعطيل"],
            "examples": ["عدم إغلاق طريق المرور", "عدم تلويث المجرى"],
            "exercises": ["ما التزامات مالك العقار المرتفق به؟"]
        },
        {
            "number": "715",
            "text": "يجب على مالك العقار المرتفق استخدام الارتفاق باستعمال معتاد لا يضر بالعقار المرتفق به.",
            "explanation": "الاستعمال المعتاد - دون إحداث ضرر أو تجاوز",
            "concepts": ["الاستعمال المعتاد", "عدم الإضرار", "التوازن في الاستخدام"],
            "examples": ["المرور في الأوقات المناسبة", "استعمال المجرى باعتدال"],
            "exercises": ["كيف يجب استخدام الارتفاق؟"]
        },
        {
            "number": "716",
            "text": "إذا لم يحدد موقع الارتفاق بالاتفاق، فيكون في المكان الأقل ضرراً بالعقار المرتفق به.",
            "explanation": "تحديد موقع الارتفاق - مبدأ تقليل الضرر",
            "concepts": ["تحديد الموقع", "تقليل الضرر", "الموضع المناسب"],
            "examples": ["اختيار أقصر طريق للمرور", "أقل الأماكن ضرراً للعقار"],
            "exercises": ["كيف يتم تحديد موقع الارتفاق؟"]
        },
        {
            "number": "717",
            "text": "إذا تعذر استعمال الارتفاق في موضعه، جاز نقله إلى موضع آخر مناسب.",
            "explanation": "نقل موقع الارتفاق - عند التعذر مع مراعاة المصلحة",
            "concepts": ["نقل الموقع", "التعذر", "الموضع البديل"],
            "examples": ["نقل طريق المرور لتعذر السير فيه"],
            "exercises": ["متى يجوز نقل موقع الارتفاق؟"]
        },
        {
            "number": "718",
            "text": "تكاليف إنشاء الارتفاق وترميمه على مالك العقار المرتفق، ما لم يوجد اتفاق بخلاف ذلك.",
            "explanation": "توزيع التكاليف - الأصل أن تكون على المرتفق ما لم يتفق otherwise",
            "concepts": ["التكاليف", "الإنشاء", "الترميم", "الاتفاق"],
            "examples": ["تكاليف بناء جسر للمرور", "إصلاح طريق الارتفاق"],
            "exercises": ["من يتحمل تكاليف إنشاء الارتفاق؟"]
        },
        {
            "number": "719",
            "text": "تكاليف صيانة الارتفاق على مالك العقار المرتفق به، ما لم يوجد اتفاق بخلاف ذلك.",
            "explanation": "تكاليف الصيانة - الأصل على المرتفق به ما لم يتفق otherwise", 
            "concepts": ["صيانة الارتفاق", "التكاليف", "الاتفاق المخالف"],
            "examples": ["صيانة طريق المرور", "تنظيف المجرى المائي"],
            "exercises": ["من يتحمل تكاليف صيانة الارتفاق؟"]
        },
        {
            "number": "720",
            "text": "إذا أصبح الارتفاق مرهقاً للعقار المرتفق به بسبب تغير الظروف، جاز للقاضي تخفيفه.",
            "explanation": "تخفيف الارتفاق - عند زيادة الإرهاق مع تغير الظروف",
            "concepts": ["تخفيف الارتفاق", "تغير الظروف", "الإرهاق", "تدخل القاضي"],
            "examples": ["تخفيف عدد مرات المرور", "تقييد أوقات الاستخدام"],
            "exercises": ["متى يجوز تخفيف الارتفاق؟"]
        },
        {
            "number": "721",
            "text": "ينقضي الارتفاق بعدم الاستعمال مدة خمس عشرة سنة.",
            "explanation": "انقضاء الارتفاق بعدم الاستعمال - بسقوط الحق بعد مدة",
            "concepts": ["انقضاء الارتفاق", "عدم الاستعمال", "المدة القانونية"],
            "examples": ["عدم استخدام طريق المرور 15 سنة"],
            "exercises": ["ما مدة انقضاء الارتفاق بعدم الاستعمال؟"]
        },
        {
            "number": "722", 
            "text": "لا ينقضي الارتفاق بعدم الاستعمال إذا كان هناك مانع قانوني يمنع الاستعمال.",
            "explanation": "استثناء من انقضاء الارتفاق - وجود مانع يمنع الاستعمال",
            "concepts": ["المانع القانوني", "استثناء الانقضاء", "عدم التمكن من الاستعمال"],
            "examples": ["منع قانوني للمرور", "ظرف قاهر يمنع الاستخدام"],
            "exercises": ["متى لا ينقضي الارتفاق بعدم الاستعمال؟"]
        },
        {
            "number": "723",
            "text": "إذا هلك العقار المرتفق ثم أعيد بناؤه، عاد الارتفاق خلال مدة خمس سنوات من إعادة البناء.",
            "explanation": "عود ة الارتفاق - بعد إعادة بناء العقار المرتفق",
            "concepts": ["هلاك العقار", "إعادة البناء", "عود ة الارتفاق"],
            "examples": ["إعادة بناء مندثر واستعادة حق المرور"],
            "exercises": ["متى يعود الارتفاق بعد هلاك العقار؟"]
        },
        {
            "number": "724",
            "text": "ينقضي الارتفاق بزوال منفعته.",
            "explanation": "انقضاء الارتفاق - عند زوال الغرض منه",
            "concepts": ["زوال المنفعة", "انقضاء الارتفاق", "انعدام الغرض"],
            "examples": ["زوال حاجة المرور بفتح طريق آخر"],
            "exercises": ["كيف ينقضي الارتفاق بزوال منفعته؟"]
        },
        {
            "number": "725",
            "text": "ينقضي الارتفاق بالتنازل عنه من قبل مالك العقار المرتفق.",
            "explanation": "انقضاء الارتفاق - بالتنازل الطوعي",
            "concepts": ["التنازل", "الإرادة المنفردة", "انقضاء الحق"],
            "examples": ["تنازل مالك العقار عن حق المرور"],
            "exercises": ["هل يمكن التنازل عن الارتفاق؟"]
        },
        {
            "number": "726",
            "text": "لا يجوز إلغاء الارتفاق باتفاق المالكين إذا كان حقاً للغير.",
            "explanation": "حماية حقوق الغير - عدم جواز الإلغاء بالإتفاق مع تضرر الغير",
            "concepts": ["حقوق الغير", "الإلغاء بالاتفاق", "الحماية القانونية"],
            "examples": ["اتفاق يلغي حق مرور مستحق للجيران"],
            "exercises": ["متى لا يجوز إلغاء الارتفاق؟"]
        },
        {
            "number": "727",
            "text": "يجوز إنشاء ارتفاق للمنفعة العامة.",
            "explanation": "الارتفاق للمنفعة العامة - لخدمة المجتمع",
            "concepts": ["المنفعة العامة", "الارتفاق العام", "المصلحة المجتمعية"],
            "examples": ["ارتفاق للمرور العام", "ارتفاق للصرف الصحي"],
            "exercises": ["ما هو الارتفاق للمنفعة العامة؟"]
        },
        {
            "number": "728",
            "text": "تسري على الارتفاق للمنفعة العامة أحكام الارتفاق العادي ما لم يوجد نص خاص.",
            "explanation": "تطبيق الأحكام العامة - مع إمكانية الاستثناء بالنص الخاص",
            "concepts": ["التشريع الخاص", "الأحكام العامة", "الاستثناءات"],
            "examples": ["تطبيق أحكام الارتفاق على الطرق العامة"],
            "exercises": ["ما النظام القانوني للارتفاق العام؟"]
        },
        {
            "number": "729",
            "text": "لا يسقط الارتفاق للمنفعة العامة بعدم الاستعمال.",
            "explanation": "استثناء من السقوط - حماية للمصلحة العامة",
            "concepts": ["عدم السقوط", "حماية المصلحة العامة", "الاستثناء"],
            "examples": ["بقاء حق المرور العام ولو لم يستعمل"],
            "exercises": ["هل يسقط الارتفاق العام بعدم الاستعمال؟"]
        },
        {
            "number": "730",
            "text": "يجوز نزع ملكية العقار للمنفعة العامة مع التعويض.",
            "explanation": "نزع الملكية - للمنفعة العامة مع دفع تعويض عادل",
            "concepts": ["نزع الملكية", "التعويض", "المنفعة العامة"],
            "examples": ["نزع ملكية أرض لشق طريق عام"],
            "exercises": ["ما حكم نزع الملكية للمنفعة العامة؟"]
        },
        {
            "number": "731",
            "text": "تحدد الجهة الإدارية قيمة التعويض عن نزع الملكية.",
            "explanation": "تحديد التعويض - بواسطة الجهة المختصة",
            "concepts": ["تحديد التعويض", "الجهة الإدارية", "التقدير"],
            "examples": ["لجنة تحديد التعويضات"],
            "exercises": ["من يحدد قيمة التعويض؟"]
        },
        {
            "number": "732",
            "text": "إذا لم يرضَ المالك بالتعويض، جاز له اللجوء إلى القضاء.",
            "explanation": "اللجوء للقضاء - في حال عدم الرضا عن التعويض",
            "concepts": ["اللجوء القضائي", "عدم الرضا", "الطعن في التعويض"],
            "examples": ["رفع دعوى قضائية لزيادة التعويض"],
            "exercises": ["ماذا يفعل المالك إذا لم يرض بالتعويض؟"]
        },
        {
            "number": "733",
            "text": "يجب دفع التعويض قبل الاستيلاء على العقار.",
            "explanation": "شرطية دفع التعويض - قبل حيازة العقار",
            "concepts": ["الدفع المسبق", "الاستيلاء", "الشرطية"],
            "examples": ["تحويل المبلغ قبل بدء العمل بالمشروع"],
            "exercises": ["متى يجب دفع التعويض؟"]
        },
        {
            "number": "734",
            "text": "إذا تعطلت منفعة الارتفاق، جاز للمرتفق المطالبة بإزالَة التعطيل.",
            "explanation": "حق إزالة التعطيل - للحفاظ على منفعة الارتفاق",
            "concepts": ["إزالة التعطيل", "المطالبة", "استمرار المنفعة"],
            "examples": ["المطالبة بإزالة عائق عن طريق المرور"],
            "exercises": ["ما حق المرتفق عند تعطيل الارتفاق؟"]
        },
        {
            "number": "735",
            "text": "إذا نشأ عن الارتفاق ضرر، جاز للمتضرر المطالبة بالتعويض.",
            "explanation": "حق التعويض - عن الأضرار الناتجة عن الارتفاق",
            "concepts": ["الضرر", "التعويض", "المسؤولية"],
            "examples": ["تعويض عن أضرار المجرى المائي"],
            "exercises": ["ما حق المتضرر من الارتفاق؟"]
        },
        {
            "number": "736",
            "text": "يجوز إنشاء ارتفاق لصالح شخص معين.",
            "explanation": "الارتفاق الشخصي - لصالح شخص وليس عقار",
            "concepts": ["الارتفاق الشخصي", "الصفة الشخصية", "المنفعة الفردية"],
            "examples": ["حق المرور لصالح جار معين"],
            "exercises": ["هل يجوز إنشاء ارتفاق لشخص؟"]
        },
        {
            "number": "737",
            "text": "يسقط الارتفاق الشخصي بوفاة المنتفع ما لم ينص على غير ذلك.",
            "explanation": "انقضاء الارتفاق الشخصي - بالوفاة كأصل عام",
            "concepts": ["الوفاة", "السقوط", "الاتفاق المخالف"],
            "examples": ["انقضاء حق المرور بوفاة صاحبه"],
            "exercises": ["متى يسقط الارتفاق الشخصي؟"]
        },
        {
            "number": "738",
            "text": "يجوز إنشاء ارتفاق على ملكية شائعة.",
            "explanation": "الارتفاق في الملكية الشائعة - على العقار المشترك",
            "concepts": ["الملكية الشائعة", "العقار المشترك", "إنشاء الارتفاق"],
            "examples": ["حق مرور على أرض مشتركة"],
            "exercises": ["هل يجوز إنشاء ارتفاق على عقار شائع؟"]
        },
        {
            "number": "739",
            "text": "لا ينقضي الارتفاق بتجزئة العقار المرتفق.",
            "explanation": "استمرار الارتفاق - بعد تجزئة العقار المرتفق",
            "concepts": ["التجزئة", "الاستمرارية", "عدم الانقضاء"],
            "examples": ["بقاء حق المرور بعد تقسيم الأرض"],
            "exercises": ["ما تأثير تجزئة العقار المرتفق؟"]
        },
        {
            "number": "740",
            "text": "ينقضي الارتفاق بانقضاء الأجل المتفق عليه.",
            "explanation": "انقضاء الارتفاق - بانتهاء المدة المحددة",
            "concepts": ["انتهاء الأجل", "المدة المتفق عليها", "الانقضاء"],
            "examples": ["انقضاء حق الارتفاق بعد 10 سنوات"],
            "exercises": ["كيف ينقضي الارتفاق المؤقت؟"]
        },
        {
            "number": "741",
            "text": "إذا تحقق الشرط الفاسخ، انقضى الارتفاق.",
            "explanation": "انقضاء الارتفاق - بتحقق الشرط الفاسخ",
            "concepts": ["الشرط الفاسخ", "التحقق", "انقضاء الارتفاق"],
            "examples": ["انقضاء الارتفاق ببناء طريق بديل"],
            "exercises": ["متى ينقضي الارتفاق بالشرط الفاسخ؟"]
        },
        {
            "number": "742",
            "text": "يجوز إنشاء ارتفاق على ارتفاق قائم.",
            "explanation": "الارتفاق المركب - إنشاء ارتفاق على ارتفاق موجود",
            "concepts": ["الارتفاق المركب", "التداخل", "التراكم"],
            "examples": ["إنشاء حق صرف على حق مرور قائم"],
            "exercises": ["هل يجوز إنشاء ارتفاق على ارتفاق؟"]
        },
        {
            "number": "743",
            "text": "إذا تعارض ارتفاقان، يقدم الأسبق منهما في الزمان.",
            "explanation": "تزاحم الارتفاقات - الأولوية للاقدم زماناً",
            "concepts": ["التعارض", "الأسبقية الزمنية", "التقديم"],
            "examples": ["تقديم حق المرور الأقدم على حق الصرف الأحدث"],
            "exercises": ["كيف يحل تعارض الارتفاقات؟"]
        },
        {
            "number": "744",
            "text": "يجوز للقاضي تعديل الارتفاق إذا أصبح مرهقاً بسبب تغير الظروف.",
            "explanation": "تعديل الارتفاق - بتدخل القاضي عند الإرهاق",
            "concepts": ["التعديل القضائي", "تغير الظروف", "الإرهاق"],
            "examples": ["تعديل مسار طريق المرور"],
            "exercises": ["متى يجوز للقاضي تعديل الارتفاق؟"]
        },
        {
            "number": "745",
            "text": "لا يجوز إرهاق العقار المرتفق به beyond المعتاد.",
            "explanation": "حدود الاستعمال - منع الإرهاق الزائد عن المعتاد",
            "concepts": ["منع الإرهاق", "الحدود المعتادة", "التوازن"],
            "examples": ["منع استخدام طريق المرور بشكل مكثف"],
            "exercises": ["ما حدود استعمال الارتفاق؟"]
        },
        {
            "number": "746",
            "text": "يجوز لمالك العقار المرتفق به إنشاء ما يحول دون استعمال الارتفاق إذا لم يضر بحق المرتفق.",
            "explanation": "حق الإنشاء - مع عدم الإضارة بحقوق المرتفق",
            "concepts": ["حق الإنشاء", "عدم الإضرار", "التقييد"],
            "examples": ["بناء جدار مع ترك فتحة للمرور"],
            "exercises": ["هل يجوز للارتفق به إنشاء ما يمنع الاستعمال؟"]
        },
        {
            "number": "747",
            "text": "إذا هلكت الأشياء التي أنشئت للارتفاق، فلا يلزم إعادة بنائها ما لم يوجد اتفاق.",
            "explanation": "عدم وجوب إعادة البناء - بعد الهلاك دون اتفاق",
            "concepts": ["الهلاك", "إعادة البناء", "الاتفاق"],
            "examples": ["عدم إلزام إعادة بناء جسر مندثر"],
            "exercises": ["هل يجب إعادة بناء منشآت الارتفاق؟"]
        },
        {
            "number": "748",
            "text": "تسري على الارتفاق أحكام التقادم المسقط.",
            "explanation": "التقادم المسقط - تطبيق أحكام التقادم على الارتفاق",
            "concepts": ["التقادم المسقط", "الأحكام العامة", "التطبيق"],
            "examples": ["سقوط حق الارتفاق بعد مدة التقادم"],
            "exercises": ["ما حكم التقادم في الارتفاق؟"]
        },
        {
            "number": "749",
            "text": "لا يجوز التنازل عن الارتفاق المستقبلي.",
            "explanation": "حظر التنازل - عن الارتفاق الذي لم ينشأ بعد",
            "concepts": ["الارتفاق المستقبلي", "حظر التنازل", "عدم الجواز"],
            "examples": ["عدم جواز التنازل عن حق مرور مستقبلي"],
            "exercises": ["هل يجوز التنازل عن الارتفاق المستقبلي؟"]
        },
        {
            "number": "750",
            "text": "تسري على الارتفاق أحكام القانون المدني ما لم يوجد نص خاص.",
            "explanation": "الأحكام العامة - مع إعمال النصوص الخاصة",
            "concepts": ["الأحكام العامة", "النصوص الخاصة", "التطبيق"],
            "examples": ["تطبيق أحكام القانون المدني على الارتفاق"],
            "exercises": ["ما النظام القانوني للارتفاق؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

# دالة مساعدة لعرض تفاصيل المادة (يجب تعريفها في مكان آخر)
def show_article_detail(article):
    """عرض تفاصيل المادة"""
    st.write(f"**نص المادة:** {article['text']}")
    
    st.write("**المفاهيم الأساسية:**")
    for concept in article['concepts']:
        st.write(f"- {concept}")
    
    st.write("**أمثلة تطبيقية:**")
    for example in article['examples']:
        st.write(f"- {example}")
    
    st.write("**تمارين تقييمية:**")
    for exercise in article['exercises']:
        st.write(f"- {exercise}")

# ==========================
# 📋 الباب 5: الحقوق العينية الأخرى (781-800)
# ==========================

def show_other_real_rights_781_to_800():
    """المواد 781-800: الحقوق العينية الأخرى"""
    st.markdown("#### 📋 الباب الخامس: الحقوق العينية الأخرى (المواد 781-800)")
    
    articles = [
        {
            "number": "781",
            "text": "حق الاستعمال هو حق عيني يخول صاحبه استعمال شيء مملوك للغير دون أن يكون له حق الانتفاع به.",
            "explanation": "تعريف حق الاستعمال - الاستعمال فقط دون الانتفاع",
            "concepts": ["تعريف الاستعمال", "الاستعمال فقط", "دون الانتفاع", "التقييد"],
            "examples": ["استعمال الطريق", "استعمال المرافق", "استعمال الأدوات"],
            "exercises": ["ما الفرق بين حق الاستعمال وحق الانتفاع؟"]
        },
        {
            "number": "782",
            "text": "حق السكنى هو نوع من حق الاستعمال يخول صاحبه السكنى في عقار مملوك للغير.",
            "explanation": "تعريف حق السكنى - نوع خاص من الاستعمال للسكن في عقار الغير",
            "concepts": ["تعريف السكنى", "نوع الاستعمال", "السكن في العقار", "التخصيص"],
            "examples": ["حق السكن في منزل", "السكنى مدى الحياة", "سكنى الأرملة"],
            "exercises": ["ما هو تعريف حق السكنى؟"]
        },
        {
            "number": "783",
            "text": "ينشأ حقا الاستعمال والسكنى بالعقد أو بالوصية.",
            "explanation": "مصادر الحقوق - بالاتفاق أو بالوصية",
            "concepts": ["مصادر الحقوق", "العقد", "الوصية", "الإنشاء"],
            "examples": ["عقد استعمال", "وصية بالسكنى", "اتفاق على الاستعمال"],
            "exercises": ["كيف ينشأ حقا الاستعمال والسكنى؟"]
        },
        {
            "number": "784",
            "text": "تسري على الحقوق العينية الأخرى الأحكام المناسبة لها من القانون.",
            "explanation": "التطبيق by analogy - تطبيق الأحكام المناسبة من القانون",
            "concepts": ["التطبيق by analogy", "الأحكام المناسبة", "الملاءمة", "التشابه"],
            "examples": ["تطبيق أحكام الانتفاع على الاستعمال", "تطبيق قواعد الارتفاق"],
            "exercises": ["ما القانون الذي يحكم الحقوق العينية الأخرى؟"]
        },
        {
            "number": "785",
            "text": "ينقضي الحق العيني بزوال سببه أو بهلاك المحل أو بالتنازل.",
            "explanation": "أسباب الانقضاء العامة - للجميع الحقوق العينية",
            "concepts": ["انقضاء الحقوق", "زوال السبب", "هلاك المحل", "التنازل"],
            "examples": ["انقضاء بالتنازل", "هلاك محل الحق", "زوال سبب الإنشاء"],
            "exercises": ["كيف تنقضي الحقوق العينية الأخرى؟"]
        },
        {
            "number": "786",
            "text": "يكون حق الاستعمال محدداً باحتياجات صاحبه وحده.",
            "explanation": "تحديد نطاق الاستعمال - بالاحتياجات الشخصية فقط",
            "concepts": ["التحديد الشخصي", "الاحتياجات الفردية", "عدم التوسع", "النطاق الضيق"],
            "examples": ["استعمال السيارة للتنقل الشخصي", "استعمال المنزل للسكن فقط"],
            "exercises": ["ما نطاق حق الاستعمال؟"]
        },
        {
            "number": "787",
            "text": "لا يجوز لصاحب حق الاستعمال أن ينقل حقَه إلى غيره.",
            "explanation": "عدم قابلية الانتقال - حق شخصي غير قابل للتداول",
            "concepts": ["عدم القابلية للانتقال", "الصفة الشخصية", "حظر النقل", "التداول"],
            "examples": ["عدم جواز تأجير حق السكنى", "منع نقل حق الاستعمال للغير"],
            "exercises": ["هل يمكن نقل حق الاستعمال للغير؟"]
        },
        {
            "number": "788",
            "text": "ينقضي حق الاستعمال بوفاة صاحبه ما لم ينص على غير ذلك.",
            "explanation": "انقضاء الحق بالوفاة - كأصل عام ما لم يتفق على خلافه",
            "concepts": ["الانقضاء بالوفاة", "الأصل العام", "الاتفاق المخالف", "الديمومة"],
            "examples": ["انقضاء حق السكنى بوفاة المستفيد", "استثناء بالسكنى مدى الحياة"],
            "exercises": ["متى ينقضي حق الاستعمال؟"]
        },
        {
            "number": "789",
            "text": "يلتزم صاحب الحق العيني بالحفاظ على محل الحق واستعماله استعمالاً معتاداً.",
            "explanation": "التزامات صاحب الحق - الحفاظ والاستعمال المعتاد",
            "concepts": ["الحفاظ على المحل", "الاستعمال المعتاد", "الالتزامات", "العناية"],
            "examples": ["صيانة المسكن", "استعمال المركبة بشكل معتاد"],
            "exercises": ["ما التزامات صاحب الحق العيني؟"]
        },
        {
            "number": "790",
            "text": "يجوز إنشاء حق ارتفاق لصاحب حق الاستعمال إذا كان ذلك ضرورياً لممارسة حقه.",
            "explanation": "الارتفاق الملحق - للضرورة لممارسة الحق الأصلي",
            "concepts": ["الارتفاق الملحق", "الضرورة", "ممارسة الحق", "التبعية"],
            "examples": ["حق مرور للوصول للمسكن", "حق استخدام المرافق"],
            "exercises": ["متى يجوز إنشاء ارتفاق لصاحب حق الاستعمال؟"]
        },
        {
            "number": "791",
            "text": "تسري على حق السكنى أحكام حق الاستعمال ما لم يوجد نص خاص.",
            "explanation": "التطبيق by analogy - مع إعمال النصوص الخاصة بالسكنى",
            "concepts": ["التطبيق by analogy", "النصوص الخاصة", "الأحكام العامة", "الاستثناءات"],
            "examples": ["تطبيق قواعد الاستعمال على السكنى", "استثناءات خاصة بالسكنى"],
            "exercises": ["ما النظام القانوني لحق السكنى؟"]
        },
        {
            "number": "792",
            "text": "يشمل حق السكنى استخدام المرافق اللازمة للسكن.",
            "explanation": "نطاق حق السكنى - يشمل المرافق الأساسية للسكن",
            "concepts": ["المرافق اللازمة", "السكن المريح", "الاستخدام الشامل", "الضروريات"],
            "examples": ["استخدام المطبخ", "استخدام الحمام", "استخدام المرافق العامة"],
            "exercises": ["ما الذي يشملعه حق السكنى؟"]
        },
        {
            "number": "793",
            "text": "لا يجوز لصاحب حق السكنى تأجير المسكن أو جزء منه.",
            "explanation": "حظر التأجير - منع الاستغلال التجاري لحق السكنى",
            "concepts": ["حظر التأجير", "الاستغلال التجاري", "المنع المطلق", "التصرفات المحظورة"],
            "examples": ["عدم جواز تأجير غرف في المسكن", "منع إيجار المسكن كاملاً"],
            "exercises": ["هل يجوز تأجير المسكن لصاحب حق السكنى؟"]
        },
        {
            "number": "794",
            "text": "ينقضي حق السكنى بهلاك العقار.",
            "explanation": "انقضاء الحق بهلاك المحل - زوال محل الحق",
            "concepts": ["هلاك العقار", "زوال المحل", "الانقضاء التلقائي", "القوة القاهرة"],
            "examples": ["هلاك المنزل بحريق", "تدمير العقار بكارثة طبيعية"],
            "exercises": ["كيف ينقضي حق السكنى بهلاك العقار؟"]
        },
        {
            "number": "795",
            "text": "يجوز إنشاء حق استعمال أو سكنى على ملكية شائعة.",
            "explanation": "التطبيق على الملكية الشائعة - إنشاء الحقوق على العقار المشترك",
            "concepts": ["الملكية الشائعة", "العقار المشترك", "إنشاء الحقوق", "التطبيق"],
            "examples": ["حق سكنى في شقة مشتركة", "استعمال مرافق في عقار مشترك"],
            "exercises": ["هل يجوز إنشاء حق استعمال على ملكية شائعة؟"]
        },
        {
            "number": "796",
            "text": "تسري على الحقوق العينية التبعية أحكام الرهن.",
            "explanation": "الحقوق العينية التبعية - تخضع لأحكام الرهن بشكل عام",
            "concepts": ["الحقوق التبعية", "الرهن", "التطبيق", "الأحكام المشتركة"],
            "examples": ["حق الاختصاص", "حق الامتياز", "الرهن الحيازي"],
            "exercises": ["ما النظام القانوني للحقوق العينية التبعية؟"]
        },
        {
            "number": "797",
            "text": "ينشأ حق الاختصاص بعقد رسمي.",
            "explanation": "إنشاء حق الاختصاص - يتطلب عقداً رسمياً",
            "concepts": ["حق الاختصاص", "العقد الرسمي", "الشكلية", "التوثيق"],
            "examples": ["عقد اختصاص مصدق من كاتب عدل", "عقد رسمي في السجل العقاري"],
            "exercises": ["كيف ينشأ حق الاختصاص؟"]
        },
        {
            "number": "798",
            "text": "يكون حق الاختصاص مقيداً في السجل العقاري.",
            "explanation": "القيد في السجل العقاري - لإضفاء الحماية والعلنية",
            "concepts": ["القيد العقاري", "السجل العقاري", "الحماية", "العلنية"],
            "examples": ["قيد حق الاختصاص في الدوائر العقارية", "التسجيل في سجل الملكية"],
            "exercises": ["أين يقيد حق الاختصاص؟"]
        },
        {
            "number": "799",
            "text": "ينقضي حق الاختصاص بالأسباب نفسها التي ينقضي بها الرهن.",
            "explanation": "انقضاء حق الاختصاص - بنفس أسباب انقضاء الرهن",
            "concepts": ["انقضاء الحق", "أسباب الانقضاء", "التشابه مع الرهن", "التطابق"],
            "examples": ["انقضاء بسداد الدين", "انقضاء بالتنازل", "انقضاء بالتقادم"],
            "exercises": ["كيف ينقضي حق الاختصاص؟"]
        },
        {
            "number": "800",
            "text": "تسري على جميع الحقوق العينية الأخرى مبادئ العدالة والإنصاف.",
            "explanation": "تطبيق مبادئ العدالة - كضمانة عامة لحماية الحقوق",
            "concepts": ["مبادئ العدالة", "الإنصاف", "الضمانات العامة", "الحماية القضائية"],
            "examples": ["تطبيق مبدأ التوازن العقدي", "مراعاة الظروف الطارئة"],
            "exercises": ["ما دور مبادئ العدالة في الحقوق العينية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)

def show_article_detail(article):
    """عرض تفاصيل المادة بشكل منظم"""
    st.markdown(f"**النص القانوني:** {article['text']}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 💡 الشرح والتفسير")
        st.info(article['explanation'])
        
        st.markdown("##### 🔑 المفاهيم الأساسية")
        for concept in article['concepts']:
            st.write(f"• {concept}")
    
    with col2:
        st.markdown("##### 🎯 الأمثلة التطبيقية")
        for example in article['examples']:
            st.write(f"• {example}")
            
        st.markdown("##### 🧠 تمارين التفكير")
        for exercise in article['exercises']:
            st.write(f"• {exercise}")
# ==========================
# 👥 الكتاب الخامس: الأحوال الشخصية (801-950)
# ==========================

def show_book_5_personal_status():
    """الكتاب الخامس: الأحوال الشخصية - جميع المواد من 801 إلى 950"""
    
    st.markdown("""
    <div class="section-header">
        <h2>👥 الكتاب الخامس: الأحوال الشخصية</h2>
        <p>المواد 801-950 - الأحكام المتعلقة بالزواج والطلاق والنفقة والحضانة والميراث</p>
    </div>
    """, unsafe_allow_html=True)

    # تبويبات الأبواب الرئيسية للكتاب الخامس
    personal_status_tabs = st.tabs([
        "💍 الباب 1: الزواج (801-830)",
        "💔 الباب 2: الطلاق (831-860)", 
        "💰 الباب 3: النفقة (861-890)",
        "👶 الباب 4: الحضانة (891-920)",
        "📜 الباب 5: الميراث (921-950)"
    ])

    with personal_status_tabs[0]:
        show_marriage_provisions_801_to_830()
    with personal_status_tabs[1]:
        show_divorce_provisions_831_to_860()
    with personal_status_tabs[2]:
        show_alimony_provisions_861_to_890()
    with personal_status_tabs[3]:
        show_custody_provisions_891_to_920()
    with personal_status_tabs[4]:
        show_inheritance_provisions_921_to_950()
def show_marriage_provisions_801_to_830():
    """المواد 801-830: أحكام الزواج - كاملة"""
    st.markdown("#### 💍 الباب الأول: الزواج (المواد 801-830)")
    
    articles = [
        {
            "number": "801",
            "text": "الزواج عقد بين رجل وامرأة يحل لكل منهما استمتاع بالآخر على الوجه المشروع، وينشئ به حقوقاً وواجبات متبادلة.",
            "explanation": "تعريف عقد الزواج - العقد الشرعي الذي ينظم العلاقة بين الرجل والمرأة ويحدد حقوق وواجبات كل منهما",
            "concepts": ["تعريف الزواج", "العقد الشرعي", "الاستمتاع المشروع", "الحقوق المتبادلة", "الواجبات الزوجية"],
            "examples": ["عقد زواج مسجل في المحكمة", "زواج بالتراضي بين الطرفين", "عقد زواج بشروط محددة"],
            "exercises": ["ما هو التعريف القانوني للزواج؟", "ما الفرق بين الزواج والعقد المدني العادي؟"]
        },
        {
            "number": "802",
            "text": "يشترط في عقد الزواج: التراضي، والإشهاد، والمهر، وخلو الطرفين من الموانع الشرعية.",
            "explanation": "أركان عقد الزواج الأساسية - العناصر التي يجب توفرها لصحة العقد",
            "concepts": ["أركان الزواج", "التراضي", "الإشهاد", "المهر", "الموانع الشرعية"],
            "examples": ["قبول الزوجين بدون إكراه", "شاهدان عدلان", "مهر معجل أو مؤجل", "عدم وجود محرمية"],
            "exercises": ["ما هي أركان عقد الزواج؟", "ماذا يحدث إذا تخلف أحد هذه الأركان؟"]
        },
        {
            "number": "803",
            "text": "يجب أن يكون كل من الزوجين خاليين من الموانع الشرعية الدائمة والمؤقتة.",
            "explanation": "شروط صحة الزواج - انتفاء الموانع التي تمنع صحة العقد",
            "concepts": ["الموانع الشرعية", "الموانع الدائمة", "الموانع المؤقتة", "المحرمية", "الرضاع"],
            "examples": ["عدم الزواج من المحارم", "عدم الزواج أثناء العدة", "عدم الزواج بغير المسلمة لغير المسلم"],
            "exercises": ["ما هي الموانع الشرعية للزواج؟", "هل تختلف الموانع الدائمة عن المؤقتة؟"]
        },
        {
            "number": "804",
            "text": "يكون الزوجان متكافئين في النسب والحسب والديانة والمستوى الاجتماعي، وتعتبر الكفاءة حقاً للزوجة يمكنها التنازل عنه.",
            "explanation": "شرط الكفاءة - التكافؤ بين الزوجين في الجوانب المختلفة لحماية حقوق الزوجة",
            "concepts": ["الكفاءة", "النسب", "الحسب", "الديانة", "المستوى الاجتماعي", "حق التنازل"],
            "examples": ["تكافؤ في المستوى التعليمي", "تكافؤ في المستوى المالي", "تكافؤ في الخلفية العائلية"],
            "exercises": ["ما معنى الكفاءة في الزواج؟", "هل يمكن للزوجة التنازل عن شرط الكفاءة؟"]
        },
        {
            "number": "805",
            "text": "للزوجة الحق في مهر المثل إذا لم يذكر مهر في العقد، ويقدر المهر حسب عرف البلدة وحال الزوجين.",
            "explanation": "مهر المثل - الضمان المالي للزوجة عند عدم تحديد المهر في العقد",
            "concepts": ["مهر المثل", "التقدير", "عرف البلدة", "حال الزوجين", "العدالة"],
            "examples": ["تحديد المهر حسب العرف السائد", "مراعاة وضع الزوج المالي", "التقدير العادل للمهر"],
            "exercises": ["كيف يتم تحديد مهر المثل؟", "من يقوم بتقدير مهر المثل؟"]
        },
        {
            "number": "806",
            "text": "يجب على الزوجة طاعة الزوج في المعروف في السكنى والخروج والخدمة الزوجية، ما لم يكن في ذلك ضرر عليها.",
            "explanation": "طاعة الزوجة - الالتزام بالطاعة في الحدود الشرعية والعرفية مع مراعاة عدم الضرر",
            "concepts": ["طاعة الزوج", "المعروف", "الخدمة الزوجية", "الحدود الشرعية", "منع الضرر"],
            "examples": ["طاعة في مكان السكن", "طاعة في الخروج للعمل", "طاعة في تنظيم الحياة الأسرية"],
            "exercises": ["ما حدود طاعة الزوجة للزوج؟", "متى يجوز للزوجة عدم الطاعة؟"]
        },
        {
            "number": "807",
            "text": "يجب على الزوج النفقة على زوجته بما يشمل الطعام والكسوة والسكنى والعلاج وما في حكمها من ضروريات الحياة.",
            "explanation": "النفقة الزوجية - الالتزام الكامل للزوج بتوفير متطلبات الحياة للزوجة",
            "concepts": ["النفقة", "الطعام", "الكسوة", "السكنى", "العلاج", "الضروريات"],
            "examples": ["توفير سكن لائق", "تأمين الرعاية الصحية", "توفير الملابس المناسبة", "تأمين الغذاء الكافي"],
            "exercises": ["ما هي مكونات النفقة الزوجية؟", "هل يمكن تقدير النفقة مقدماً؟"]
        },
        {
            "number": "808",
            "text": "للزوجة الحق في فسخ العقد إذا كان الزوج مصاباً بعيب يمنع المقاصد الزوجية، وكانت تجهله وقت العقد.",
            "explanation": "فسخ الزواج للعيب - حق الزوجة في إنهاء الزواج لوجود عيب يمنع تحقيق الغرض من الزواج",
            "concepts": ["فسخ الزواج", "العيوب", "المقاصد الزوجية", "الجهل بالعيب", "الاستحالة"],
            "examples": ["عجز جنسي دائم", "مرض عقلي خطير", "مرض معدٍ يمنع المعاشرة", "عيب خلقي يمنع الإنجاب"],
            "exercises": ["ما هي العيوب التي ت justify فسخ الزواج؟", "كيف تثبت الزوجة العيب؟"]
        },
        {
            "number": "809",
            "text": "يجب إشهار الزواج وتسجيله في السجلات الرسمية المختصة، ويثبت الزواج بكافة طرق الإثبات.",
            "explanation": "إشهار الزواج - التوثيق الرسمي للعقد في الدوائر المختصة لحماية حقوق الطرفين",
            "concepts": ["إشهار الزواج", "التسجيل", "السجلات الرسمية", "طرق الإثبات", "الحماية القانونية"],
            "examples": ["التسجيل في محكمة الشرعية", "التوثيق في دائرة قاضي القضاة", "الإثبات بالشهود والمستندات"],
            "exercises": ["ما أهمية إشهار الزواج؟", "ماذا يترتب على عدم تسجيل الزواج؟"]
        },
        {
            "number": "810",
            "text": "للزوجين الحق في اشتراط شروط في عقد الزواج ما لم تكن مخالفة للشرع أو النظام العام.",
            "explanation": "الشروط في عقد الزواج - حرية الطرفين في وضع شروط تكميلية تخدم مصلحة الأسرة",
            "concepts": ["الشروط", "الاتفاق", "عدم المخالفة", "الشرع", "النظام العام"],
            "examples": ["شرط استكمال التعليم", "شرط العمل في مكان محدد", "شرط السكن في منطقة معينة"],
            "exercises": ["ما أنواع الشروط التي يمكن الاتفاق عليها؟", "متى يكون الشرط باطلاً؟"]
        },
        {
            "number": "811",
            "text": "إذا اشترطت الزوجة ألا يتزوج عليها فطلقها لتزوج أخرى، بطل الطلاق وكان العقد قائماً مع حقه في طلب التطليق.",
            "explanation": "شرط عدم التعدد - الحماية القانونية للزوجة عند الاتفاق على منع التعدد",
            "concepts": ["شرط عدم التعدد", "بطلان الطلاق", "التحايل", "الحماية", "التطليق"],
            "examples": ["طلاق صوري للتحايل على الشرط", "الحفاظ على حق الزوجة في الشرط", "اللجوء للتطليق بدلاً من الطلاق"],
            "exercises": ["ما أثر مخالفة شرط عدم التعدد؟", "كيف تحمي الزوجة حقها في هذا الشرط؟"]
        },
        {
            "number": "812",
            "text": "للزوجة الحق في فسخ العقد إذا هجرها الزوج هجراً ضاراً أكثر من سنة بدون عذر مشروع.",
            "explanation": "الهجر الضار - الانقطاع عن المعاشرة الزوجية مدة طويلة يسبب ضرراً معنوياً ومادياً",
            "concepts": ["الهجر الضار", "الفسخ", "المدة", "الضرر", "العذر المشروع"],
            "examples": ["هجر أكثر من سنة بدون سبب", "هجر مع الامتناع عن النفقة", "هجر مع عدم التواصل"],
            "exercises": ["ما هي شروط الهجر الضار؟", "كيف تثبت الزوجة الهجر الضار؟"]
        },
        {
            "number": "813",
            "text": "يجب على الزوجة القيام بشؤون البيت وإدارته بالمعروف، وفقاً للعرف والعادة وما يتناسب مع حال الأسرة.",
            "explanation": "شؤون البيت - المسؤوليات المنزلية التي تتناسب مع طبيعة الأسرة والإمكانيات المتاحة",
            "concepts": ["شؤون البيت", "الإدارة", "المعروف", "العرف", "التناسب"],
            "examples": ["الطهي والتنظيف", "رعاية الأطفال", "تنظيم المصروف المنزلي", "استقبال الضيوف"],
            "exercises": ["ما هي واجبات الزوجة تجاه البيت؟", "هل تختلف الواجبات حسب ظروف كل أسرة؟"]
        },
        {
            "number": "814",
            "text": "للزوج حق القوامة على الزوجة، وهي ولاية الرعاية والرئاسة والتوجيه بما يحقق مصلحة الأسرة.",
            "explanation": "القوامة - مسؤولية الرجل في توجيه الأسرة ورعايتها بما يحقق المصلحة المشتركة",
            "concepts": ["القوامة", "الرعاية", "الرئاسة", "التوجيه", "مصلحة الأسرة"],
            "examples": ["اتخاذ القرارات المهمة", "توجيه الأسرة دينياً وأخلاقياً", "حماية مصالح الأسرة"],
            "exercises": ["ما معنى قوامة الرجل؟", "ما حدود هذه القوامة؟"]
        },
        {
            "number": "815",
            "text": "يجب على الزوج معاشرة زوجته بالمعروف، وعدم الإضرار بها، والعدل بينها وبين ضرتها إن وجدت.",
            "explanation": "المعاشرة بالمعروف - المعاملة الحسنة والعدالة في العلاقة الزوجية",
            "concepts": ["المعاشرة بالمعروف", "عدم الإضرار", "العدل", "الضرائر", "المساواة"],
            "examples": ["المعاملة الطيبة", "العدل في النفقة", "العدل في السكن", "العدل في المعاشرة"],
            "exercises": ["كيف تكون المعاشرة بالمعروف؟", "ما واجب الزوج في حالة التعدد؟"]
        },
        {
            "number": "816",
            "text": "للزوجة الحق في النفقة والسكنى durante العدة إذا طلقت طلاقاً رجعياً.",
            "explanation": "النفقة في العدة - الاستحقاق الكامل للنفقة خلال فترة العدة في الطلاق الرجعي",
            "concepts": ["النفقة في العدة", "الطلاق الرجعي", "السكنى", "الاستحقاق", "فترة الانتظار"],
            "examples": ["نفقة كاملة durante العدة", "سكن مستقل durante العدة", "مصاريف علاج durante العدة"],
            "exercises": ["ما حقوق الزوجة في العدة؟", "هل تختلف النفقة في الطلاق البائن؟"]
        },
        {
            "number": "817",
            "text": "إذا امتنع الزوج عن النفقة جاز للزوجة رفع الأمر للقضاء، وللقاضي إجباره على النفقة بالطرق القانونية.",
            "explanation": "الإجبار على النفقة - الوسائل القانونية لإلزام الزبد بأداء النفقة",
            "concepts": ["الامتناع عن النفقة", "رفع الأمر للقضاء", "الإجبار", "الطرق القانونية", "الحجز"],
            "examples": ["دعوى نفقة", "حجز على الراتب", "حجز على الممتلكات", "الحبس الاحتياطي"],
            "exercises": ["كيف تلزم الزوجة الزوج بالنفقة؟", "ما الإجراءات القانونية المتبعة؟"]
        },
        {
            "number": "818",
            "text": "للزوجة الحق في فسخ العقد إذا حكم على الزوج بعقوبة سالبة للحرية مدة تزيد على ثلاث سنوات.",
            "explanation": "فسخ الزواج للسجن - حق الزوجة في التحرر من قيود الزواج عند حرمانها من حقوقها لفترة طويلة",
            "concepts": ["السجن", "الفسخ", "المدة الطويلة", "الحرمان", "الحقوق الزوجية"],
            "examples": ["حكم بالسجن المؤبد", "حكم بسجن أكثر من ثلاث سنوات", "سجن يمنع المعاشرة الزوجية"],
            "exercises": ["ما المدة التي ت justify الفسخ للسجن؟", "هل يشترط أن يكون السجن جنائياً؟"]
        },
        {
            "number": "819",
            "text": "يجب على الزوجة الانتقال إلى مسكن الزوج المعد لها بالمعروف، ما لم يكن فيه ضرر عليها.",
            "explanation": "مسكن الزوجية - الانتقال لمسكن الزوج كأحد مستلزمات الحياة الزوجية",
            "concepts": ["مسكن الزوجية", "الانتقال", "المعروف", "الضرر", "الاستقرار"],
            "examples": ["الانتقال لبيت الزوج", "التخلي عن السكن الأصلي", "التكيف مع البيئة الجديدة"],
            "exercises": ["ما حكم انتقال الزوجة لمسكن الزوج؟", "متى يجوز لها رفض الانتقال؟"]
        },
        {
            "number": "820",
            "text": "إذا تعذر السكن في مسكن الزوج لعدم أمانه أو عدم ملاءمته أو لوجود ضرر فيه، جاز للزوجة رفض الانتقال.",
            "explanation": "تعذر السكن - الأسباب المقبولة لرفض الانتقال لمسكن الزوج",
            "concepts": ["تعذر السكن", "عدم الأمان", "عدم الملاءمة", "الضرر", "الرفض المشروع"],
            "examples": ["سكن في منطقة خطرة", "سكن غير صحي", "سكن مع الأهل بشكل يسبب مشاكل", "سكن لا يوفر الخصوصية"],
            "exercises": ["ما الأعذار المقبولة لرفض الانتقال؟", "كيف تثبت الزوجة تعذر السكن؟"]
        },
        {
            "number": "821",
            "text": "للزوجة الحق في زيارة أهلها ورؤيتهم بالمعروف، وليس للزوج منعها من ذلك بدون مبرر مشروع.",
            "explanation": "حق الزيارة - الحق الطبيعي للزوجة في التواصل مع أهلها وأقاربها",
            "concepts": ["حق الزيارة", "الأهل", "الأقارب", "المعروف", "المبرر المشروع"],
            "examples": ["زيارة الوالدين", "رؤية الإخوة", "مشاركة الأهل المناسبات", "الاتصال الهاتفي المنتظم"],
            "exercises": ["ما حدود حق الزوجة في زيارة أهلها؟", "متى يجوز للزوج المنع؟"]
        },
        {
            "number": "822",
            "text": "يجب على الزوجة حفظ مال الزوج وعدم التصرف فيه بدون إذنه، وتعتبر أمانة في ذمتها.",
            "explanation": "حفظ مال الزوج - المسؤولية الأخلاقية والقانونية في الحفاظ على أموال الزوج",
            "concepts": ["حفظ المال", "عدم التصرف", "الإذن", "الأمانة", "المسؤولية"],
            "examples": ["الحفاظ على المصوغات", "عدم إنفاق المال بدون إذن", "المحافظة على الممتلكات"],
            "exercises": ["ما واجب الزوجة تجاه مال الزوج؟", "ما المسؤولية المترتبة على الإهمال؟"]
        },
        {
            "number": "823",
            "text": "للزوجة الحق في العمل إذا لم يمنعها الزوج بشرط ألا يتعارض مع واجباتها الزوجية وشرف الأسرة.",
            "explanation": "حق العمل - حرية الزوجة في العمل مع مراعاة واجباتها الأسرية",
            "concepts": ["حق العمل", "الموافقة", "عدم التعارض", "الواجبات الزوجية", "شرف الأسرة"],
            "examples": ["عمل مناسب لطبيعتها", "عمل لا يتعارض مع تربية الأطفال", "عمل يحترم تقاليد الأسرة"],
            "exercises": ["هل للزوجة الحق في العمل؟", "ما شروط عمل الزوجة؟"]
        },
        {
            "number": "824",
            "text": "إذا منع الزوج زوجته من العمل بدون مبرر مشروع جاز لها رفع الأمر للقضاء لتمكينها من حقها في العمل.",
            "explanation": "المنع غير المبرر - التدخل القضائي لحماية حق الزوجة في العمل",
            "concepts": ["المنع غير المبرر", "رفع الأمر", "التدخل القضائي", "الحق في العمل", "التمكين"],
            "examples": ["منع بدون سبب مقبول", "منع يتسبب في ضرر مادي", "منع يعيق تطورها الشخصي"],
            "exercises": ["ماذا تفعل الزوجة إذا منعها الزوج من العمل بدون مبرر؟", "ما دور القضاء في هذه الحالة؟"]
        },
        {
            "number": "825",
            "text": "يجب على الزوجين المعاشرة بالمعروف والتعاون على إقامة أسرة سعيدة قائمة على المودة والرحمة.",
            "explanation": "التعاون الزوجي - الشراكة الحقيقية في بناء أسرة مستقرة وسعيدة",
            "concepts": ["التعاون", "المعاشرة", "الأسرة السعيدة", "المودة", "الرحمة"],
            "examples": ["التشاور في القرارات", "التعاون في تربية الأبناء", "المساندة في الأزمات", "التفاهم في الخلافات"],
            "exercises": ["ما واجب الزوجين تجاه الأسرة؟", "كيف تتحقق المودة والرحمة؟"]
        },
        {
            "number": "826",
            "text": "للزوجة الحق في فسخ العقد إذا كان الزوج عاجزاً عن الإنفاق وكانت هذه العجز مستمراً ومؤثراً.",
            "explanation": "فسخ الزواج للعجز عن النفقة - الحماية القانونية للزوجة عند عدم توفير المتطلبات الأساسية",
            "concepts": ["العجز عن النفقة", "الفسخ", "الإعسار", "الاستمرارية", "التأثير"],
            "examples": ["إعسار مالي دائم", "عجز عن توفير السكن", "عجز عن توفير العلاج", "عجز عن توفير الطعام"],
            "exercises": ["ما شروط الفسخ للعجز عن النفقة؟", "كيف تثبت الزوجة العجز المالي؟"]
        },
        {
            "number": "827",
            "text": "إذا تعددت الزوجات وجب على الزوج العدل بينهن في النفقة والسكنى والمعاشرة والقسمة.",
            "explanation": "العدل بين الزوجات - الالتزام الكامل بالمساواة في حالة التعدد",
            "concepts": ["التعدد", "العدل", "المساواة", "النفقة", "السكنى", "المعاشرة", "القسمة"],
            "examples": ["تساوي في المبالغ المالية", "تساوي في مواصفات السكن", "تساوي في أيام القسمة", "تساوي في المعاملة"],
            "exercises": ["ما واجب الزوج في حالة تعدد الزوجات؟", "ماذا يترتب على عدم العدل؟"]
        },
        {
            "number": "828",
            "text": "للزوجة الحق في فسخ العقد إذا ظلمها الزوج أو أضر بها ضرراً معنوياً أو مادياً يجعله من غير المعتاد احتماله.",
            "explanation": "الفسخ للضرر - حق الزوجة في التحرر من العلاقة الزوجية عند حصول ضرر غير محتمل",
            "concepts": ["الظلم", "الضرر", "الفسخ", "غير المعتاد", "الاحتمال"],
            "examples": ["الإيذاء النفسي المستمر", "الإهانة والتقريع", "الإيذاء الجسدي", "الإهمال المتعمد"],
            "exercises": ["ما أنواع الضرر التي ت justify الفسخ؟", "كيف تقدر المحكمة الضرر؟"]
        },
        {
            "number": "829",
            "text": "يجب على الزوجين حفظ أسرار الحياة الزوجية وعدم إفشائها للغير إلا للضرورة القصوى.",
            "explanation": "حفظ الأسرار - الالتزام بسرية التفاصيل الخاصة بالحياة الزوجية",
            "concepts": ["حفظ الأسرار", "الخصوصية", "الأسرار الزوجية", "الضرورة القصوى", "الثقة"],
            "examples": ["عدم إفشاء الخلافات", "حماية الأسرار العائلية", "الحفاظ على الكرامة الشخصية", "احترام الحياة الخاصة"],
            "exercises": ["ما واجب الزوجين تجاه أسرار الحياة الزوجية؟", "متى يجوز إفشاء الأسرار؟"]
        },
        {
            "number": "830",
            "text": "تسري على عقد الزواج الأحكام العامة للعقود ما لم تتعارض مع طبيعته الخاصة وأحكام الشريعة الإسلامية.",
            "explanation": "الأحكام العامة - تطبيق القواعد العقدية مع مراعاة الطبيعة الخاصة لعقد الزواج",
            "concepts": ["الأحكام العامة", "العقود", "الطبيعة الخاصة", "الشريعة الإسلامية", "عدم التعارض"],
            "examples": ["تطبيق أركان العقد", "تطبيق شروط الصحة", "تطبيق أحكام الفسخ", "مراعاة الأحوال الشخصية"],
            "exercises": ["ما القانون الذي يحكم عقد الزواج؟", "هل يخضع الزواج لنفس قواعد العقود المدنية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)      
def show_divorce_provisions_831_to_860():
    """المواد 831-860: أحكام الطلاق - كاملة"""
    st.markdown("#### 💔 الباب الثاني: الطلاق (المواد 831-860)")
    
    articles = [
        {
            "number": "831",
            "text": "الطلاق هو حل عقد الزواج بإرادة الزوج أو بتراضيهما أو بحكم القضاء، ويترتب عليه انقضاء العلاقة الزوجية وآثارها.",
            "explanation": "تعريف الطلاق - الإنهاء القانوني للزواج بطرقه المختلفة وآثاره المترتبة",
            "concepts": ["تعريف الطلاق", "حل العقد", "إرادة الزوج", "التراضي", "حكم القضاء", "انقضاء العلاقة"],
            "examples": ["طلاق بإرادة الزوج المنفردة", "خلع بالتراضي", "تطليق قضائي للضرر"],
            "exercises": ["ما هو التعريف الشامل للطلاق؟", "ما الفرق بين الطلاق والفسخ؟"]
        },
        {
            "number": "832",
            "text": "يكون الطلاق بائناً أو رجعياً، والبائن ما لا حق فيه للرجعة، والرجعي ما يمكن الرجوع فيه durante العدة.",
            "explanation": "أنواع الطلاق - التقسيم الأساسي حسب إمكانية الرجعة خلال العدة",
            "concepts": ["الطلاق البائن", "الطلاق الرجعي", "الرجعة", "العدة", "الانفصال النهائي"],
            "examples": ["الطلاق البائن بينونة صغرى", "الطلاق الرجعي", "الطلاق البائن بينونة كبرى"],
            "exercises": ["ما الفرق بين الطلاق البائن والرجعي؟", "ما هي أنواع الطلاق البائن؟"]
        },
        {
            "number": "833",
            "text": "الطلاق الرجعي لا يفسخ العقد في العدة، وتبقى الزوجية قائمة، وله أن يراجعها بدون عقد جديد.",
            "explanation": "الطلاق الرجعي - استمرار علاقة الزوجية خلال العدة مع إمكانية المراجعة",
            "concepts": ["الطلاق الرجعي", "عدم فسخ العقد", "استمرار الزوجية", "المراجعة", "عدم الحاجة لعقد جديد"],
            "examples": ["طلاق رجعي يمكن الرجوع فيه بالقول", "مراجعة بالفعل كالمعاشرة", "استمرار النفقة في العدة"],
            "exercises": ["ما characteristics الطلاق الرجعي؟", "كيف تتم المراجعة في الطلاق الرجعي؟"]
        },
        {
            "number": "834",
            "text": "الطلاق البائن يفسخ العقد ولا تجوز المراجعة إلا بعقد جديد ومهر جديد، وينقسم إلى بينونة صغرى وكبرى.",
            "explanation": "الطلاق البائن - الانفصال التام الذي يستلزم عقداً جديداً للعودة",
            "concepts": ["الطلاق البائن", "فسخ العقد", "عقد جديد", "مهر جديد", "البينونة الصغرى", "البينونة الكبرى"],
            "examples": ["الطلاق قبل الدخول", "الخلع", "الطلاق الثالث", "التطليق للعيب"],
            "exercises": ["ما الفرق بين البينونة الصغرى والكبرى؟", "متى يقع الطلاق البائن؟"]
        },
        {
            "number": "835",
            "text": "للزوج الحق في الطلاق دون حاجة لسبب أو رضا الزوجة، ولكن يشترط أن يكون باللفظ المشروع وبحضور شاهدين.",
            "explanation": "حق الزوج في الطلاق - السلطة المطلقة للزوج في إنهاء الزواج مع الشروط الشكلية",
            "concepts": ["حق الطلاق", "دون سبب", "دون رضا", "اللفظ المشروع", "شاهدان"],
            "examples": ["طلاق بالصيغة الشرعية", "طلاق بحضور عدلين", "طلاق بدون ذكر الأسباب"],
            "exercises": ["هل يحتاج الزوج لسبب لطلاق زوجته؟", "ما الشروط الشكلية للطلاق؟"]
        },
        {
            "number": "836",
            "text": "للزوجة الحق في طلب التطليق للضرر، ويشمل الضرر المعنوي والمادي، ويجب إثبات الضرر أمام القضاء.",
            "explanation": "التطليق للضرر - حق الزوجة في إنهاء الزواج عند حصول ضرر غير محتمل",
            "concepts": ["التطليق للضرر", "الضرر المعنوي", "الضرر المادي", "إثبات الضرر", "الحكم القضائي"],
            "examples": ["تطليق للإيذاء الجسدي", "تطليق للهجران الطويل", "تطليق للإهانة المتكررة"],
            "exercises": ["ما هي أنواع الضرر التي ت justify التطليق؟", "كيف تثبت الزوجة الضرر؟"]
        },
        {
            "number": "837",
            "text": "إذا حكم بالتطليق للضرر كان بائناً بينونة صغرى، وتترتب عليه جميع آثار الطلاق البائن.",
            "explanation": "طبيعة التطليق للضرر - يكون طلاقاً بائناً تترتب عليه آثاره الكاملة",
            "concepts": ["التطليق البائن", "بينونة صغرى", "آثار الطلاق", "الانفصال النهائي", "استلزام عقد جديد"],
            "examples": ["حكم بالتطليق للإيذاء", "تطليق قضائي بائن", "انتهاء العلاقة الزوجية"],
            "exercises": ["ما نوع الطلاق في التطليق للضرر؟", "هل يمكن الرجوع بعد التطليق للضرر؟"]
        },
        {
            "number": "838",
            "text": "للزوجة الحق في الخلع بعوض تدفعه للزوج، ويكون الطلاق بائناً، ويشترط رضا الزوج أو حكم القضاء.",
            "explanation": "الخلع - إنهاء الزواج بمقابل مالي تدفعه الزوجة للزوج",
            "concepts": ["الخلع", "العوض", "الطلاق البائن", "رضا الزوج", "حكم القضاء"],
            "examples": ["خلع مقابل التنازل عن المهر", "خلع بمبلغ مالي متفق عليه", "خلع قضائي عند امتناع الزوج"],
            "exercises": ["ما هو الخلع؟", "ما الفرق بين الخلع والطلاق؟"]
        },
        {
            "number": "839",
            "text": "يكون الخلع بائناً بينونة صغرى، ولا تجوز المراجعة إلا بعقد جديد ومهر جديد برضا الطرفين.",
            "explanation": "طبيعة الخلع - الطلاق البائن الذي ينهي العلاقة الزوجية بشكل تام",
            "concepts": ["الخلع البائن", "بينونة صغرى", "عقد جديد", "مهر جديد", "رضا الطرفين"],
            "examples": ["خلع ينهي الزواج", "استلزام زواج جديد للعودة", "عدم جواز الرجعة في الخلع"],
            "exercises": ["ما نوع الطلاق في الخلع؟", "كيمكن العودة بعد الخلع؟"]
        },
        {
            "number": "840",
            "text": "يقع الطلاق باللفظ الصريح أو الكناية، فالصريح يقع بدون نية، والكناية تقع بالنية مع القرائن.",
            "explanation": "ألفاظ الطلاق - الطرق اللفظية التي يقع بها الطلاق حسب درجة الصراحة",
            "concepts": ["اللفظ الصريح", "الكناية", "النية", "القرائن", "وقوع الطلاق"],
            "examples": ["أنت طالق (صريح)", "الحقي بأهلك (كناية)", "أنت بت (كناية)"],
            "exercises": ["ما الفرق بين اللفظ الصريح والكناية؟", "كيف تثبت النية في الكناية؟"]
        },
        {
            "number": "841",
            "text": "لا يقع الطلاق المعلق على شرط إلا بتحقق الشرط، فإذا تحقق وقع الطلاق بدون حاجة لتجديد الإرادة.",
            "explanation": "الطلاق المعلق - الربط بين وقوع الطلاق وتحقق شرط معين",
            "concepts": ["الطلاق المعلق", "الشرط", "التحقق", "وقوع الطلاق", "عدم التجديد"],
            "examples": ["إذا سافرت بدون إذني فأنت طالق", "إذا دخلت هذا البيت فأنت طالق", "إذا مضى شهر فأنت طالق"],
            "exercises": ["ما هو الطلاق المعلق؟", "متى يقع الطلاق المعلق؟"]
        },
        {
            "number": "842",
            "text": "يقع الطلاق المدخول بها مرة واحدة إذا لم ينو الزوج التعدد، وإذا نوى التعدد وقع بعدد ما نوى.",
            "explanation": "الطلاق بالنية - تأثير نية الزوج في عدد الطلقات الواقعة",
            "concepts": ["الطلاق المدخول بها", "نية التعدد", "المرة الواحدة", "العدد المنوي", "تأثير النية"],
            "examples": ["طلاق بدون نية التعدد يقع واحدة", "طلاق بنية الثلاث يقع ثلاثاً", "طلاق بنية التثنية يقع مرتين"],
            "exercises": ["كيف تؤثر نية الزوج في عدد الطلقات؟", "ما حكم الطلاق بدون نية التعدد؟"]
        },
        {
            "number": "843",
            "text": "إذا طلق الزوج زوجته ثلاث طلقات حرمت عليه حتى تنكح زوجاً غيره نكاحاً صحيحاً ثم يطلقها أو يموت عنها.",
            "explanation": "الطلاق الثلاث - التحريم المؤبد حتى زواج صحيح من غيره",
            "concepts": ["الطلاق الثلاث", "التحريم", "زواج الغير", "النكاح الصحيح", "الموت أو الطلاق"],
            "examples": ["الطلاق الثالث البائن", "تحريم العودة حتى زواج آخر", "اشتراط الدخول في الزواج الجديد"],
            "exercises": ["ما حكم الطلاق ثلاثاً؟", "ما شروط زواج التحليل؟"]
        },
        {
            "number": "844",
            "text": "تجب العدة على المطلقة، وهي فترة انتظار تحرم فيها الزواج، وتختلف مدتها حسب حال المرأة.",
            "explanation": "وجوب العدة - الفترة الزمنية التي تنتظرها المطلقة قبل الزواج بغيره",
            "concepts": ["العدة", "المطلقة", "فترة الانتظار", "تحريم الزواج", "اختلاف المدة"],
            "examples": ["عدة الطلاق الرجعي", "عدة الطلاق البائن", "عدة الوفاة"],
            "exercises": ["ما الحكمة من العدة؟", "هل تجب العدة على جميع المطلقات؟"]
        },
        {
            "number": "845",
            "text": "عدة المطلقة التي تحيض ولا يئست من المحيض ثلاث حيضات كاملات، وتعتبر بالحيض لا بالأشهر.",
            "explanation": "عدة الحيض - للمرأة القادرة على الحيض تكون بثلاث دورات شهرية كاملة",
            "concepts": ["عدة الحيض", "ثلاث حيضات", "المرأة الحائض", "الدورة الشهرية", "الكمال"],
            "examples": ["ثلاث دورات متتالية", "اعتبار الطهر بين الحيضات", "انتهاء العدة بثلاث حيضات"],
            "exercises": ["كيف تحسب عدة الحائض؟", "ما معنى ثلاث حيضات كاملات؟"]
        },
        {
            "number": "846",
            "text": "عدة الآيسة من المحيض ثلاثة أشهر قمرية كاملة، وتحسب من تاريخ الطلاق.",
            "explanation": "عدة الآيسة - للمرأة التي انقطع حيضها لصغر أو كبر سن تكون بثلاثة أشهر",
            "concepts": ["الآيسة", "ثلاثة أشهر", "الأشهر القمرية", "تاريخ الطلاق", "انقطاع الحيض"],
            "examples": ["عدة الصغيرة التي لم تحض", "عدة الكبيرة التي انقطع حيضها", "حساب الأشهر الهجرية"],
            "exercises": ["من هي الآيسة من المحيض؟", "كيف تحسب عدة الآيسة؟"]
        },
        {
            "number": "847",
            "text": "عدة الحامل وضع حملها، سواء طالت المدة أو قصرت، وتنتهي العدة بالولادة فقط.",
            "explanation": "عدة الحامل - تنتهي بولادة الطفل بغض النظر عن مدة الحمل",
            "concepts": ["عدة الحامل", "وضع الحمل", "الولادة", "انتهاء العدة", "عدم اعتبار المدة"],
            "examples": ["ولادة بعد شهر من الطلاق", "ولادة بعد تسعة أشهر", "انتهاء العدة فور الولادة"],
            "exercises": ["ما عدة المرأة الحامل؟", "هل تنتهي عدة الحامل قبل الولادة؟"]
        },
        {
            "number": "848",
            "text": "تستحق المطلقة طلاقاً رجعياً النفقة والسكنى durante العدة، وتستحق المطلقة طلاقاً بائناً النفقة في العدة إذا كانت حاملاً.",
            "explanation": "النفقة في العدة - تختلف حسب نوع الطلاق وحالة المرأة",
            "concepts": ["النفقة في العدة", "الطلاق الرجعي", "الطلاق البائن", "الحامل", "السكنى"],
            "examples": ["نفقة كاملة في الطلاق الرجعي", "نفقة للحامل في الطلاق البائن", "سكنى منفصل في العدة"],
            "exercises": ["ما الفرق في النفقة بين الطلاق الرجعي والبائن؟", "هل تستحق غير الحامل نفقة في الطلاق البائن؟"]
        },
        {
            "number": "849",
            "text": "إذا طلق الزوج زوجته قبل الدخول فلا عدة عليها، وينتهي العقد فوراً، ولا تستحق نفقة عدة.",
            "explanation": "الطلاق قبل الدخول - لا تترتب عليه عدة ولا نفقة عدة",
            "concepts": ["الطلاق قبل الدخول", "عدم العدة", "انتهاء العقد", "عدم النفقة", "الفسخ الفوري"],
            "examples": ["طلاق بعد العقد وقبل الدخول", "عدم وجوب الانتظار", "انتهاء العلاقة فوراً"],
            "exercises": ["ما حكم العدة في الطلاق قبل الدخول؟", "ما الآثار المترتبة على الطلاق قبل الدخول؟"]
        },
        {
            "number": "850",
            "text": "للزوج الحق في الرجعة durante العدة في الطلاق الرجعي، وتتم الرجعة بالقول أو الفعل الدال على الإرادة.",
            "explanation": "حق الرجعة - إمكانية عودة الزوج لزوجته durante العدة في الطلاق الرجعي",
            "concepts": ["الرجعة", "خلال العدة", "الطلاق الرجعي", "القول", "الفعل الدال"],
            "examples": ["قول: راجعتك", "المعاشرة الزوجية", "الإنفاق volontariamente", "الإشهاد على الرجعة"],
            "exercises": ["كيف تتم الرجعة؟", "ما الدليل على الرجعة؟"]
        },
        {
            "number": "851",
            "text": "تسقط الرجعة بانقضاء العدة، فإذا انتهت العدة أصبح الطلاق بائناً، ولا تجوز المراجعة إلا بعقد جديد.",
            "explanation": "سقوط الرجعة - بانتهاء مدة العدة يتحول الطلاق الرجعي إلى بائن",
            "concepts": ["سقوط الرجعة", "انقضاء العدة", "التحول إلى البينونة", "عقد جديد", "انتهاء الحق"],
            "examples": ["انتهاء العدة بثلاث حيضات", "انتهاء العدة بثلاثة أشهر", "انتهاء العدة بالولادة"],
            "exercises": ["متى تسقط right الرجعة؟", "ما أثر انقضاء العدة على الطلاق الرجعي؟"]
        },
        {
            "number": "852",
            "text": "إذا مات الزوج durante العدة الرجعية ورثته زوجته، لأن العلاقة الزوجية ما زالت قائمة.",
            "explanation": "الميراث في العدة - استمرار علاقة الزوجية في الطلاق الرجعي يترتب عليه التوارث",
            "concepts": ["الميراث", "العدة الرجعية", "الوفاة", "استمرار الزوجية", "الإرث"],
            "examples": ["وفاة الزوج durante العدة", "استحقاق الزوجة للإرث", "تطبيق أنصبة الميراث"],
            "exercises": ["هل ترث الزوجة إذا مات الزوج durante العدة الرجعية؟", "ما السبب في ذلك؟"]
        },
        {
            "number": "853",
            "text": "لا توارث بين الزوجين إذا وقع الطلاق البائن، لأن العلاقة الزوجية انتهت من وقت الطلاق.",
            "explanation": "عدم التوارث في الطلاق البائن - انقطاع علاقة الزوجية يمنع التوارث",
            "concepts": ["عدم التوارث", "الطلاق البائن", "انقطاع الزوجية", "الانفصال النهائي", "انتهاء الحقوق"],
            "examples": ["الطلاق البائن بينونة صغرى", "الطلاق البائن بينونة كبرى", "الخلع"],
            "exercises": ["هل يتوارث الزوجان في الطلاق البائن؟", "ما السبب في عدم التوارث؟"]
        },
        {
            "number": "854",
            "text": "للزوجة الحق في المتعة عند الطلاق، وهي مبلغ مالي يقدم لها تخفيفاً لوطأة الطلاق، وتقدّر حسب حال الزوج.",
            "explanation": "متعة الطلاق - تعويض معنوي ومادي للزوجة تخفيفاً لآثار الطلاق",
            "concepts": ["المتعة", "التخفيف", "حال الزوج", "التقدير", "حق الزوجة"],
            "examples": ["مبلغ المتعة للغني", "مبلغ المتعة للفقير", "تقدير المتعة بالعدل"],
            "exercises": ["ما هي متعة الطلاق؟", "كيف تقدر متعة الطلاق؟"]
        },
        {
            "number": "855",
            "text": "تقدر المتعة حسب حال الزوج يسراً أو عسراً، ومراعاة لمدة الزواج ووضع الزوجة الاجتماعي.",
            "explanation": "تقدير المتعة - المعايير التي تؤخذ في الاعتبار عند تحديد مقدار المتعة",
            "concepts": ["التقدير", "حال الزوج", "مدة الزواج", "الوضع الاجتماعي", "المراعاة"],
            "examples": ["مراعاة دخل الزوج", "مراعاة سنوات الزواج", "مراعاة وضع الزوجة المعيشي"],
            "exercises": ["ما المعايير المعتبرة في تقدير المتعة؟", "من يقوم بتقدير المتعة؟"]
        },
        {
            "number": "856",
            "text": "تسقط المتعة إذا كانت الفرقة من قبل الزوجة، كما في الخلع أو التنازل عن الحق في المتعة.",
            "explanation": "سقوط المتعة - في حالات يكون الطلاق بمبادرة من الزوجة",
            "concepts": ["سقوط المتعة", "الفرقة من الزوجة", "الخلع", "التنازل", "المقابل"],
            "examples": ["الخلع بعوض", "التنازل عن المتعة في العقد", "التطليق ببدل مالي"],
            "exercises": ["متى تسقط متعة الطلاق؟", "ما العلاقة بين الخلع والمتعة؟"]
        },
        {
            "number": "857",
            "text": "يجب إشهاد شاهدي عدل على الطلاق، ويتم التوثيق في سجل خاص، ويعتبر الطلاق بدون إشهاد صحيحاً مع الإثبات.",
            "explanation": "إشهاد الطلاق - التوثيق الرسمي للطلاق بحضور شاهدين عدلين",
            "concepts": ["الإشهاد", "شاهدا عدل", "التوثيق", "السجل الخاص", "الصحة مع الإثبات"],
            "examples": ["شهادة عدلين على الطلاق", "التسجيل في محكمة الشرعية", "الإثبات بالبينة إذا لم يشهد"],
            "exercises": ["ما حكم الإشهاد على الطلاق؟", "هل يبطل الطلاق بدون إشهاد؟"]
        },
        {
            "number": "858",
            "text": "يجب تسجيل الطلاق في السجلات الرسمية المختصة خلال مدة محددة، ويعاقب الممتنع عن التسجيل.",
            "explanation": "تسجيل الطلاق - الإجراء الإداري اللازم لإثبات الطلاق وحماية الحقوق",
            "concepts": ["التسجيل", "السجلات الرسمية", "المدة المحددة", "الممتنع", "العقوبة"],
            "examples": ["التسجيل في دائرة قاضي القضاة", "التسجيل خلال أسبوع", "غرامة التأخير في التسجيل"],
            "exercises": ["ما أهمية تسجيل الطلاق؟", "ما المدة المحددة لتسجيل الطلاق؟"]
        },
        {
            "number": "859",
            "text": "إذا أنكر الزوج الطلاق فالبينة على المدعي، ويقبل إثبات الطلاق بكافة طرق الإثبات الشرعية.",
            "explanation": "إثبات الطلاق - عند الإنكار يتحمل المدعي عبء الإثبات بجميع الوسائل المشروعة",
            "concepts": ["إنكار الطلاق", "البينة على المدعي", "طرق الإثبات", "الإثبات الشرعي", "الوسائل المقبولة"],
            "examples": ["إثبات بالشهود", "إثبات بالمستندات", "إثبات بالإقرار", "إثبات بالقرائن"],
            "exercises": ["من يتحمل عبء إثبات الطلاق عند الإنكار؟", "ما طرق إثبات الطلاق؟"]
        },
        {
            "number": "860",
            "text": "تسري على الطلاق الأحكام الشرعية الإسلامية، وما ورد في هذا القانون يعتبر تطبيقاً لها ما لم يوجد نص مخالف.",
            "explanation": "المرجعية الشرعية - الأصل في أحكام الطلاق هو الشريعة الإسلامية ما لم يرد نص قانوني مخالف",
            "concepts": ["الأحكام الشرعية", "الشريعة الإسلامية", "التطبيق", "النص المخالف", "المرجعية"],
            "examples": ["تطبيق أحكام المذاهب الإسلامية", "الاستناد إلى القرآن والسنة", "مراعاة القواعد الفقهية"],
            "exercises": ["ما المرجع الأساسي لأحكام الطلاق؟", "ما دور النصوص القانونية في تنظيم الطلاق؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
def show_alimony_provisions_861_to_890():
    """المواد 861-890: أحكام النفقة - كاملة"""
    st.markdown("#### 💰 الباب الثالث: النفقة (المواد 861-890)")
    
    articles = [
        {
            "number": "861",
            "text": "النفقة تجب للزوجة على زوجها من وقت العقد الصحيح، وتشمل الطعام والكسوة والسكنى والعلاج وما في حكمها من ضروريات الحياة.",
            "explanation": "وجوب النفقة - الالتزام الكامل للزوج بتوفير متطلبات الحياة الأساسية للزوجة منذ لحظة العقد",
            "concepts": ["وجوب النفقة", "الزوجة", "الزوج", "من وقت العقد", "الضروريات", "المتطلبات الأساسية"],
            "examples": ["نفقة desde الزواج", "توفير السكن المناسب", "تأمين الرعاية الصحية", "توفير الملابس المناسبة"],
            "exercises": ["من تجب له النفقة؟", "من أي وقت تبدأ النفقة؟"]
        },
        {
            "number": "862",
            "text": "تشمل النفقة: الطعام الكافي، والكسوة الملائمة للفصول، والسكنى اللائقة، والعلاج عند المرض، ومصاريف التعليم إن لزمت.",
            "explanation": "مكونات النفقة - العناصر الأساسية التي يجب أن تغطيها النفقة بشكل كامل",
            "concepts": ["مكونات النفقة", "الطعام", "الكسوة", "السكنى", "العلاج", "التعليم"],
            "examples": ["وجبات غذائية متكاملة", "ملابس صيفية وشتوية", "سكن آمن ومريح", "رعاية طبية شاملة", "مصاريف دراسة الأبناء"],
            "exercises": ["ما هي مكونات النفقة الأساسية؟", "هل تشمل النفقة مصاريف التعليم؟"]
        },
        {
            "number": "863",
            "text": "تقدر النفقة بحال الزوج يسراً أو عسراً، وتراعى فيها العرف والعادة وحاجة الزوجة ومستواها المعيشي قبل الزواج.",
            "explanation": "تقدير النفقة - المعايير التي يتم على أساسها تحديد مقدار النفقة بشكل عادل",
            "concepts": ["تقدير النفقة", "حال الزوج", "اليسار", "الإعسار", "العرف", "العادة", "المستوى المعيشي"],
            "examples": ["نفقة تناسب دخل الزوج", "مراعاة المستوى المعيشي للزوجة", "التقدير حسب عرف المنطقة"],
            "exercises": ["كيف تقدر النفقة؟", "ما العوامل المؤثرة في تقدير النفقة؟"]
        },
        {
            "number": "864",
            "text": "إذا امتنع الزوج عن النفقة جاز للزوجة رفع الأمر للقضاء، وللقاضي إجباره على أدائها بالطرق القانونية كالحجز على الأموال أو الراتب.",
            "explanation": "الإجبار على النفقة - الآليات القانونية لإلزام الزوج بأداء النفقة عند الامتناع",
            "concepts": ["الامتناع عن النفقة", "رفع الأمر للقضاء", "الإجبار", "الحجز على الأموال", "الحجز على الراتب"],
            "examples": ["دعوى نفقة أمام المحكمة", "حجز على راتب الزوج", "حجز على ممتلكاته", "الحبس الاحتياطي"],
            "exercises": ["كيف تلزم الزوجة الزوج بالنفقة؟", "ما الإجراءات القانونية المتاحة؟"]
        },
        {
            "number": "865",
            "text": "تجب النفقة للزوجة desde العقد الصحيح ولو كانت ناشزاً، إلا أن النشوز يمنع استحقاقها للنفقة durante فترة النشوز.",
            "explanation": "النفقة والنشوز - استمرار وجوب النفقة مع إمكانية منعها durante النشوز",
            "concepts": ["النفقة desde العقد", "الناشز", "المنع", "فترة النشوز", "الاستحقاق المشروط"],
            "examples": ["نفقة منذ توقيع العقد", "منع النفقة durante الهجر غير المبرر", "استئناف النفقة بعد زوال النشوز"],
            "exercises": ["هل تستحق الناشز النفقة؟", "متى تسقط النفقة بسبب النشوز؟"]
        },
        {
            "number": "866",
            "text": "إذا كانت الزوجة غنية وجب على الزوج نفقتها، ولا تسقط النفقة بغنى الزوجة، لأنها حق مرتبط بالزوجية.",
            "explanation": "نفقة الزوجة الغنية - استمرار وجوب النفقة حتى مع غنى الزوجة",
            "concepts": ["الزوجة الغنية", "وجوب النفقة", "حق الزوجية", "عدم السقوط", "الاستقلال المالي"],
            "examples": ["زوجة ثرية يلتزم زوجها بنفقتها", "عدم تأثير ثروة الزوجة على حقها في النفقة"],
            "exercises": ["هل تسقط النفقة إذا كانت الزوجة غنية؟", "ما السبب في ذلك؟"]
        },
        {
            "number": "867",
            "text": "تجب النفقة للزوجة durante السفر والإقامة، ما لم يكن سفرها بدون إذن الزوج أو كان سفراً محرماً.",
            "explanation": "النفقة durante السفر - استمرار الاستحقاق مع مراعاة شرعية السفر",
            "concepts": ["النفقة durante السفر", "الإذن", "السفر المحرم", "الاستمرارية", "الشروط"],
            "examples": ["نفقة durante سفر الزوجة مع زوجها", "نفقة durante سفرها بإذنه", "منع النفقة في السفر المحرم"],
            "exercises": ["هل تستحق الزوجة النفقة durante السفر؟", "متى تسقط النفقة durante السفر؟"]
        },
        {
            "number": "868",
            "text": "إذا مرضت الزوجة وجب على الزوج علاجها، وتشمل النفقة مصاريف العلاج والأدوية والإقامة في المستشفى إن لزم.",
            "explanation": "نفقة العلاج - الالتزام الكامل بمصاريف الرعاية الصحية للزوجة",
            "concepts": ["نفقة العلاج", "المرض", "مصاريف العلاج", "الأدوية", "الإقامة في المستشفى"],
            "examples": ["تكاليف العمليات الجراحية", "ثمن الأدوية والمستلزمات", "مصاريف العلاج الطبيعي", "تكاليف المستشفى"],
            "exercises": ["ما حدود نفقة العلاج؟", "هل تشمل النفقة الأمراض المزمنة؟"]
        },
        {
            "number": "869",
            "text": "تجب النفقة للزوجة المعاقة، ويزداد مقدارها حسب درجة العجز ومدى احتياجها للمساعدة والإعانة.",
            "explanation": "نفقة المعاقة - الزيادة في النفقة حسب درجة العجز والاحتياجات الخاصة",
            "concepts": ["الزوجة المعاقة", "زيادة النفقة", "درجة العجز", "الاحتياجات الخاصة", "المساعدة"],
            "examples": ["نفقة لزوجة مقعدة", "تكاليف الكرسي المتحرك", "مصاريف الرعاية اليومية", "تكاليف الأجهزة المساعدة"],
            "exercises": ["كيف تؤثر الإعاقة على مقدار النفقة؟", "ما الاحتياجات الإضافية للمعاقة؟"]
        },
        {
            "number": "870",
            "text": "إذا تعددت الزوجات وجب على الزوج النفقة على كل منهن نفقة مستقلة، وتكون النفقة متساوية بينهن.",
            "explanation": "نفقة الزوجات المتعددات - الالتزام بالإنفاق المتساوي على جميع الزوجات",
            "concepts": ["تعدد الزوجات", "نفقة مستقلة", "المساواة", "العدل", "الاستقلالية"],
            "examples": ["نفقة متساوية للزوجتين", "سكن منفصل لكل زوجة", "معاملة متساوية في النفقة"],
            "exercises": ["كيف تكون نفقة الزوجات المتعددات؟", "هل يجوز تفضيل إحداهن في النفقة؟"]
        },
        {
            "number": "871",
            "text": "تسقط النفقة إذا طلقت الزوجة طلاقاً بائناً، إلا إذا كانت حاملاً فتبقى النفقة حتى وضع الحمل.",
            "explanation": "سقوط النفقة بالطلاق البائن - انتهاء الالتزام بالنفقة إلا في حالة الحمل",
            "concepts": ["سقوط النفقة", "الطلاق البائن", "الحمل", "استثناء الحمل", "وضع الحمل"],
            "examples": ["انتهاء النفقة بعد الطلاق البائن", "استمرار النفقة للحامل حتى الولادة"],
            "exercises": ["متى تسقط نفقة الزوجة؟", "ما حكم نفقة الحامل المطلقة؟"]
        },
        {
            "number": "872",
            "text": "تستحق المطلقة طلاقاً رجعياً النفقة الكاملة durante العدة، وتشمل الطعام والكسوة والسكنى والعلاج.",
            "explanation": "نفقة العدة في الطلاق الرجعي - الاستحقاق الكامل للنفقة durante فترة العدة",
            "concepts": ["نفقة العدة", "الطلاق الرجعي", "الاستحقاق الكامل", "فترة العدة", "المكونات الكاملة"],
            "examples": ["نفقة كاملة durante العدة", "سكن مستقل durante العدة", "مصاريف علاج durante العدة"],
            "exercises": ["ما حقوق المطلقة طلاقاً رجعياً في العدة؟", "هل تختلف نفقة العدة عن نفقة الزوجية؟"]
        },
        {
            "number": "873",
            "text": "إذا مات الزوج وجبت النفقة لزوجته في العدة، وتقدم من تركته، وتستحقها حتى انقضاء العدة.",
            "explanation": "نفقة العدة للوفاة - استحقاق الزوجة للنفقة من تركة الزوج المتوفي",
            "concepts": ["نفقة العدة للوفاة", "التركة", "انقضاء العدة", "الاستحقاق", "الأولوية"],
            "examples": ["نفدة من تركة الزوج", "أولوية النفقة على الديون", "استمرار النفقة حتى انقضاء العدة"],
            "exercises": ["من أين تؤخذ نفقة العدة للوفاة؟", "ما مدة استحقاق نفقة العدة للوفاة؟"]
        },
        {
            "number": "874",
            "text": "تقدر النفقة بحسب تغير أحوال الزوج، فإذا أيسر زيدت النفقة، وإذا أعسر نقصت حسب القدرة.",
            "explanation": "تعديل النفقة - مرونة التقدير حسب التغير في الظروف المالية للزوج",
            "concepts": ["تعديل النفقة", "تغير الأحوال", "الإيسار", "الإعسار", "المرونة", "القدرة"],
            "examples": ["زيادة النفقة بعد تحسن وضع الزوج", "تخفيض النفقة عند إعسار الزوج", "التقدير حسب الدخل المتغير"],
            "exercises": ["كيف يتم تعديل النفقة؟", "ما تأثير تغير حال الزوج على النفقة؟"]
        },
        {
            "number": "875",
            "text": "إذا ادعى الزوج الإعسار فعليه إثباته، وتقبل كافة طرق الإثبات، ويقدر القاضي النفقة حسب الإمكانيات.",
            "explanation": "إثبات الإعسار - عبء الإثبات على الزوج مع قبول جميع وسائل الإثبات",
            "concepts": ["ادعاء الإعسار", "إثبات الإعسار", "عبء الإثبات", "طرق الإثبات", "التقدير القضائي"],
            "examples": ["إثبات الإعسار بالشهود", "إثبات بالتقارير المالية", "تقدير النفقة حسب الإمكانيات الحقيقية"],
            "exercises": ["من يتحمل عبء إثبات الإعسار؟", "كيف يثبت الزوج إعساره؟"]
        },
        {
            "number": "876",
            "text": "يجوز للزوجين الاتفاق على مقدار النفقة وطريقة أدائها، ويكون الاتفاق ملزماً ما لم يكن فيه ضرر بأحد الطرفين.",
            "explanation": "الاتفاق على النفقة - حرية الطرفين في تحديد التفاصيل مع مراعاة عدم الضرر",
            "concepts": ["الاتفاق على النفقة", "التحديد", "طريقة الأداء", "الإلزام", "منع الضرر"],
            "examples": ["اتفاق على مبلغ محدد", "اتفاق على الدفع الشهري", "اتفاق على التحويل البنكي"],
            "exercises": ["هل يجوز الاتفاق على النفقة؟", "ما شروط صحة الاتفاق؟"]
        },
        {
            "number": "877",
            "text": "إذا امتنع الزوج عن النفقة وكان متعسفاً جاز الحكم عليه بالتعويض بالإضافة إلى النفقة.",
            "explanation": "التعويض عن الامتناع - الجزاء الإضافي عند التعسف في الامتناع عن النفقة",
            "concepts": ["الامتناع المتعسف", "التعويض", "الجزاء الإضافي", "الحكم القضائي", "الردع"],
            "examples": ["تعويض عن الضرر المعنوي", "تعويض عن التأخير", "غرامة مالية إضافية"],
            "exercises": ["متى يستحق التعويض بالإضافة إلى النفقة؟", "كيف يقدر التعويض؟"]
        },
        {
            "number": "878",
            "text": "تسقط النفقة إذا تركـت الزوجة مسكن الزوجية بدون عذر مشروع، وتبقى النفقة واجبة إذا كان لـها عذر مقبول.",
            "explanation": "سقوط النفقة بترك المسكن - انتهاء الالتزام عند ترك المسكن بدون عذر مشروع",
            "concepts": ["ترك المسكن", "العذر المشروع", "السقوط", "الاستمرارية", "المبرر"],
            "examples": ["سقوط النفقة بالهروب من البيت", "استمرار النفقة لوجود عنف أسري", "استمرار النفقة للعلاج خارج البيت"],
            "exercises": ["متى تسقط النفقة بترك المسكن؟", "ما الأعذار المقبولة لترك المسكن؟"]
        },
        {
            "number": "879",
            "text": "إذا سافر الزوج سفراً طويلاً وجبت النفقة لزوجته durante سفره، وتقدم من ماله أو وكيله.",
            "explanation": "نفقة السفر الطويل - استمرار الالتزام بالنفقة durante غياب الزوج",
            "concepts": ["السفر الطويل", "النفقة durante الغياب", "الوكيل", "الاستمرارية", "التقديم"],
            "examples": ["نفقة durante سفر العمل", "دفع النفقة عبر الوكيل", "تحويل النفقة أثناء السفر"],
            "exercises": ["هل تستمر النفقة durante سفر الزوج؟", "كيف تدفع النفقة أثناء السفر؟"]
        },
        {
            "number": "880",
            "text": "تجب النفقة للأولاد على أبيهم، وتشمل الطعام والكسوة والسكنى والعلاج والتعليم، وتقدّر حسب حال الأب.",
            "explanation": "نفقة الأولاد - الالتزام الكامل للأب بالإنفاق على أبنائه حتى بلوغهم",
            "concepts": ["نفقة الأولاد", "الأب", "الالتزام", "البلوغ", "التقدير حسب الحال"],
            "examples": ["نفقة الأبناء القاصرين", "مصاريف مدارس الأبناء", "تكاليف علاج الأولاد", "ملابس ومستلزمات الدراسة"],
            "exercises": ["من تجب له نفقة الأولاد؟", "ما مكونات نفقة الأولاد؟"]
        },
        {
            "number": "881",
            "text": "تستمر نفقة الولد حتى بلوغه سن الرشد، وإذا كان متعلماً تستمر حتى انتهاء تعليمه، وإذا كان معاقاً تستمر مدى الحياة.",
            "explanation": "مدة نفقة الأولاد - الاستمرار حسب حالة الولد وحاجته",
            "concepts": ["مدة النفقة", "سن الرشد", "التعليم", "الإعاقة", "مدى الحياة"],
            "examples": ["نفقة حتى سن 18", "نفقة durante الدراسة الجامعية", "نفقة دائمة للمعاق"],
            "exercises": ["ما المدة الأساسية لنفقة الأولاد؟", "متى ت extended نفقة الأولاد؟"]
        },
        {
            "number": "882",
            "text": "إذا لم يكن للأب مال وجبت النفقة على الجد من جهة الأب، ثم على الأم إذا لم يوجد الجد.",
            "explanation": "نفقة الأولاد عند عجز الأب - انتقال الالتزام إلى الأقارب حسب الأولوية",
            "concepts": ["عجز الأب", "الجد", "الأم", "الأولوية", "الانتقال"],
            "examples": ["نفقة الجد لحفيده", "نفقة الأم لولدها", "التسلسل في الالتزام"],
            "exercises": ["من يتحمل نفقة الأولاد إذا عجز الأب؟", "ما ترتيب الأقارب في النفقة؟"]
        },
        {
            "number": "883",
            "text": "تجب النفقة للأصول على الفروع إذا كانوا فقراء والأبناء أغنياء، وتشمل الأب والأم والجد والجدة.",
            "explanation": "نفقة الأصول - التزام الأبناء بالإنفاق على آبائهم الفقراء",
            "concepts": ["نفقة الأصول", "الفروع", "الفقر", "الغنى", "الأب والأم", "الجد والجدة"],
            "examples": ["نفقة الابن لأبيه الفقير", "نفقة للجد العاجز", "نفقة للأم المسنة"],
            "exercises": ["هل تجب نفقة الأصول على الفروع؟", "ما شروط وجوبها؟"]
        },
        {
            "number": "884",
            "text": "تقدر نفقة الأصول حسب حال المنفق عليه وحال المنفق، وتراعى فيها الضروريات دون الكماليات.",
            "explanation": "تقدير نفقة الأصول - المرونة في التقدير مع التركيز على الأساسيات",
            "concepts": ["تقدير نفقة الأصول", "حال المنفق عليه", "حال المنفق", "الضروريات", "الكماليات"],
            "examples": ["نفقة تكفي لمعيشة كريمة", "مراعاة إمكانيات الابن", "الاقتصار على الأساسيات"],
            "exercises": ["كيف تقدر نفقة الأصول؟", "هل تشمل نفقة الأصول الكماليات؟"]
        },
        {
            "number": "885",
            "text": "تجب النفقة للحمل desde لحظة ثبوت الحمل، وتقدم للأم، وتستمر حتى الوضع، ثم تنتقل نفقة الولد بعد الولادة.",
            "explanation": "نفقة الحمل - الالتزام بالإنفاق على الجنين desde ثبوت الحمل",
            "concepts": ["نفقة الحمل", "ثبوت الحمل", "الأم", "حتى الوضع", "انتقال النفقة"],
            "examples": ["نفدة desde الشهر الأول", "مصاريف متابعة الحمل", "رعاية ما بعد الولادة"],
            "exercises": ["من تجب له نفقة الحمل؟", "ما مدة نفقة الحمل؟"]
        },
        {
            "number": "886",
            "text": "إذا تعدد المنفق عليهم قدّم الأقرب فالأقرب، ويبدأ بالزوجة ثم الأولاد ثم الأصول.",
            "explanation": "أولوية النفقة - الترتيب في تقديم النفقة عند تعدد المستحقين",
            "concepts": ["تعدد المستحقين", "الأولوية", "الزوجة", "الأولاد", "الأصول"],
            "examples": ["تقديم نفقة الزوجة", "ثم نفقة الأولاد", "ثم نفقة الوالدين"],
            "exercises": ["ما ترتيب أولوية النفقة؟", "لماذا تقدم الزوجة على غيرها؟"]
        },
        {
            "number": "887",
            "text": "يجوز طلب نفقة مؤقتة في حالة الاستعجال، ويحكم بها القاضي بناء على طلب عاجل لحين الفصل في الموضوع.",
            "explanation": "النفقة المؤقتة - الإجراء العاجل لتأمين النفقة أثناء نظر الدعوى",
            "concepts": ["النفقة المؤقتة", "الاستعجال", "الطلب العاجل", "الفصل في الموضوع", "الحماية المؤقتة"],
            "examples": ["نفقة طارئة للمطلقة", "نفقة عاجلة للأولاد", "حكم مؤقت بالنفقة"],
            "exercises": ["ما هي النفقة المؤقتة؟", "متى تطلب النفقة المؤقتة؟"]
        },
        {
            "number": "888",
            "text": "تحسب النفقة الشهرية من تاريخ الحكم، ويلزم بها المدين desde هذا التاريخ، وتستحق بشكل دوري.",
            "explanation": "استحقاق النفقة - التوقيت والدورية في استحقاق النفقة بعد الحكم",
            "concepts": ["استحقاق النفقة", "تاريخ الحكم", "الالتزام", "الدورية", "الاستمرارية"],
            "examples": ["نفقة من تاريخ الحكم", "دفع شهري للنفقة", "التزام desde تاريخ الحكم"],
            "exercises": ["من أي تاريخ تستحق النفقة؟", "كيف تدفع النفقة الشهرية؟"]
        },
        {
            "number": "889",
            "text": "يسقط الحق في المطالبة بالنفقة المتقدمة بانقضاء ثلاث سنوات من تاريخ استحقاقها، ما لم يكن هناك عذر مقبول.",
            "explanation": "تقادم النفقة - سقوط الحق في المطالبة بالنفقة القديمة بعد ثلاث سنوات",
            "concepts": ["تقادم النفقة", "ثلاث سنوات", "تاريخ الاستحقاق", "العذر المقبول", "السقوط"],
            "examples": ["سقوط نفقة سنوات سابقة", "استثناء حالات الغياب القسري", "تأخير بسبب ظروف قاهرة"],
            "exercises": ["متى يسقط الحق في المطالبة بالنفقة؟", "ما استثناءات تقادم النفقة؟"]
        },
        {
            "number": "890",
            "text": "تسري على النفقة الأحكام العامة للالتزامات النقدية، ما لم تتعارض مع طبيعتها الخاصة وأحكام الشريعة.",
            "explanation": "الأحكام العامة - تطبيق القواعد النقدية مع مراعاة الخصوصية الشرعية للنفقة",
            "concepts": ["الأحكام العامة", "الالتزامات النقدية", "الطبيعة الخاصة", "الشريعة", "عدم التعارض"],
            "examples": ["تطبيق أحكام وفاء النقود", "مراعاة أحكام النفقة الشرعية", "التوفيق بين القوانين"],
            "exercises": ["ما القانون الذي يحكم النفقة؟", "هل تخضع النفقة لنفس قواعد الديون العادية؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
def show_custody_provisions_891_to_920():
    """المواد 891-920: أحكام الحضانة - كاملة"""
    st.markdown("#### 👶 الباب الرابع: الحضانة (المواد 891-920)")
    
    articles = [
        {
            "number": "891",
            "text": "الحضانة هي تربية الطفل ورعايته والمحافظة على صحته وأخلاقه حتى بلوغه سن التمييز، وتشمل الرعاية البدنية والنفسية والتربوية.",
            "explanation": "تعريف الحضانة - الرعاية الشاملة للطفل التي تضمن نموه السليم في جميع الجوانب",
            "concepts": ["تعريف الحضانة", "التربية", "الرعاية", "الصحة", "الأخلاق", "سن التمييز"],
            "examples": ["رعاية الطفل الصغير", "المحافظة على صحته النفسية", "تربيته على القيم والأخلاق"],
            "exercises": ["ما هو التعريف الشامل للحضانة؟", "ما الفرق بين الحضانة والولاية؟"]
        },
        {
            "number": "892",
            "text": "الحضانة حق للصغير على من له ولاية عليه، وهي واجبة على الحاضن وتستمر حتى بلوغ الصغير سن الرشد.",
            "explanation": "طبيعة الحضانة - الحق الواجب الذي يمارسه الكبار تجاه الصغار",
            "concepts": ["حق الصغير", "الولاية", "الوجوب", "سن الرشد", "الاستمرارية"],
            "examples": ["حق الطفل في الرعاية", "واجب الأب في النفقة", "استمرار الحضانة حتى البلوغ"],
            "exercises": ["من المستفيد من حق الحضانة؟", "ما طبيعة هذا الحق؟"]
        },
        {
            "number": "893",
            "text": "تكون الحضانة للأم ثم لأقاربها من النساء حسب الأولوية، ثم لأقارب الأب، ويقدم الأقرب فالأقرب.",
            "explanation": "أولوية الحضانة - التسلسل في استحقاق الحضانة حسب القرابة والجنس",
            "concepts": ["أولوية الحضانة", "الأم", "أقارب الأم", "أقارب الأب", "الأقرب فالأقرب"],
            "examples": ["الأم أولاً", "ثم الجدة لأم", "ثم الجدة لأب", "ثم الخالة", "ثم العمة"],
            "exercises": ["ما ترتيب أولوية الحضانة؟", "لماذا تقدم الأم على غيرها؟"]
        },
        {
            "number": "894",
            "text": "يشترط في الحاضن أن يكون بالغاً عاقلاً أميناً قادراً على تربية الطفل، وأن يكون خالياً من الأمراض المعدية.",
            "explanation": "شروط الحاضن - المواصفات الواجب توفرها في الشخص الذي يتولى الحضانة",
            "concepts": ["شروط الحاضن", "البلوغ", "العقل", "الأمانة", "القدرة على التربية", "الخلو من الأمراض"],
            "examples": ["أن يكون بالغاً راشداً", "أن يكون سليم العقل", "أن يكون معروفاً بالاستقامة"],
            "exercises": ["ما الشروط الواجب توفرها في الحاضن؟", "ما أهمية شرط الأمانة؟"]
        },
        {
            "number": "895",
            "text": "لا يجوز أن يكون الحاضن متزوجاً من أجنبي عن المحضون إذا كان ذلك يضر بمصلحة الطفل.",
            "explanation": "زواج الحاضن - القيود المفروضة على زواج الحاضن حماية لمصلحة الطفل",
            "concepts": ["زواج الحاضن", "الأجنبي", "الضرر", "مصلحة الطفل", "المنع"],
            "examples": ["منع الأم من الزواج بأجنبي", "استمرار الحضانة مع الزواج بقريب", "تقدير الضرر من قبل القضاء"],
            "exercises": ["ما حكم زواج الحاضن بأجنبي؟", "كيف يتم تقدير الضرر؟"]
        },
        {
            "number": "896",
            "text": "إذا تزوجت الحاضنة بأجنبي سقط حقها في الحضانة، إلا إذا كان الزواج لا يضر بمصلحة الطفل وأقرته المحكمة.",
            "explanation": "سقوط الحضانة بالزواج - الانتقاص من حق الحاضنة عند الزواج بأجنبي",
            "concepts": ["سقوط الحضانة", "الزواج بأجنبي", "الاستثناء", "إقرار المحكمة", "تقدير المصلحة"],
            "examples": ["سقوط حق الأم بالزواج", "استمرار الحضانة بإذن القاضي", "مراجعة ظروف كل حالة"],
            "exercises": ["هل يسقط حق الحضانة بالزواج دائماً؟", "ما دور المحكمة في هذه الحالة؟"]
        },
        {
            "number": "897",
            "text": "للأب حق الإشراف على تربية ابنه المحضون، وله زيارة ابنه في الأوقات المناسبة، ولا يجوز للحاضن منعه.",
            "explanation": "حق الأب في الإشراف - السلطة التربوية المستمرة للأب على ابنه aunque في حضانة الآخر",
            "concepts": ["حق الإشراف", "التربية", "الزيارة", "الأوقات المناسبة", "عدم المنع"],
            "examples": ["زيارة الأب لابنه في العطلات", "مشاركة الأب في القرارات التربوية", "الاتصال الهاتفي المنتظم"],
            "exercises": ["ما حقوق الأب تجاه ابنه المحضون؟", "كيف يتم تنظيم الزيارة؟"]
        },
        {
            "number": "898",
            "text": "يجب على الحاضن تربية المحضون تربية صالحة، وتعليمه وتنشئته على القيم والأخلاق الحميدة، والمحافظة على دينه.",
            "explanation": "واجبات الحاضن التربوية - المسؤولية الكاملة عن التنشئة السليمة للطفل",
            "concepts": ["التربية الصالحة", "التعليم", "التنشئة", "القيم", "الأخلاق", "المحافظة على الدين"],
            "examples": ["تعليم الطفل الصلاة", "تنمية القيم الأخلاقية", "الاهتمام بالتعليم المدرسي"],
            "exercises": ["ما واجبات الحاضن التربوية؟", "كيف يتم المحافظة على دين الطفل؟"]
        },
        {
            "number": "899",
            "text": "يلتزم الحاضن بالمحافظة على صحة المحضون وعلاجه عند المرض، وتوفير الرعاية الصحية المناسبة له.",
            "explanation": "الرعاية الصحية - الالتزام الكامل بالعناية بصحة الطفل وعلاجه",
            "concepts": ["المحافظة على الصحة", "العلاج", "الرعاية الصحية", "التوفير", "المناسبة"],
            "examples": ["المتابعة الدورية مع الطبيب", "توفير الأدوية اللازمة", "الرعاية في المستشفى عند الحاجة"],
            "exercises": ["ما واجبات الحاضن الصحية؟", "من يتحمل تكاليف العلاج؟"]
        },
        {
            "number": "900",
            "text": "للصغير الحق في البقاء مع حاضنه في المسكن المعد له، ولا يجوز نقله إلى مسكن آخر بدون سبب مشروع.",
            "explanation": "استقرار المسكن - حق الطفل في الاستقرار في مسكن واحد لحماية استقراره النفسي",
            "concepts": ["حق البقاء", "المسكن المعد", "نقل المسكن", "السبب المشروع", "الاستقرار النفسي"],
            "examples": ["بقاء الطفل في بيت الأم", "عدم نقله بين المنازل المتكرر", "النقل لسبب كالسفر للعلاج"],
            "exercises": ["ما أهمية استقرار مسكن الطفل؟", "متى يجوز نقل الطفل لمسكن آخر؟"]
        },
        {
            "number": "901",
            "text": "إذا اختلف الحاضنان في تربية المحضون قدمت مصلحة المحضون، وللقاضي فصل الخلاف بما يراه محققاً للمصلحة.",
            "explanation": "حل الخلافات - تقديم مصلحة الطفل كمعيار أعلى لحل النزاعات بين الحاضنين",
            "concepts": ["الخلاف", "مصلحة المحضون", "الفصل القضائي", "التقدير", "تحقيق المصلحة"],
            "examples": ["الخلاف على المدرسة", "الاختلاف في طريقة التربية", "تدخل القاضي لحل النزاع"],
            "exercises": ["كيف يتم حل الخلافات بين الحاضنين؟", "ما دور القاضي في هذه الحالات؟"]
        },
        {
            "number": "902",
            "text": "تنتهي الحضانة ببلوغ الصغير سن التمييز، ويخير بين أبويه، إلا إذا كانت مصلحته في غير ما يختار.",
            "explanation": "انتهاء الحضانة بالتمييز - انتقال الحق في الاختيار للطفل مع مراعاة مصلحته",
            "concepts": ["انتهاء الحضانة", "سن التمييز", "الاختيار", "مصلحة الطفل", "الاستثناء"],
            "examples": ["بلوغ سن السابعة", "اختيار الطفل للعيش مع أحد الوالدين", "تجاوز رغبة الطفل إذا تضررت مصلحته"],
            "exercises": ["متى تنتهي الحضانة؟", "ما حق الطفل بعد بلوغ سن التمييز؟"]
        },
        {
            "number": "903",
            "text": "سن التمييز هي سبع سنوات للصغير، فإذا بلغها خير بين أبويه، فإن اختار أحدهما قدم ما اختاره.",
            "explanation": "سن التمييز المحدد - العمر الذي يصبح فيه الطفل قادراً على الاختيار بين والديه",
            "concepts": ["سن التمييز", "سبع سنوات", "الاختيار", "التقديم", "القدرة على التمييز"],
            "examples": ["بلوغ الطفل السابعة", "سؤاله عن رغبته في العيش", "احترام اختياره ما لم يضر به"],
            "exercises": ["ما سن التمييز المحدد؟", "كيف يتم ممارسة حق الاختيار؟"]
        },
        {
            "number": "904",
            "text": "إذا بلغ الصغير سن الرشد انتهت الحضانة، وأصبح مستقلاً في شؤونه، ما لم يكن محجوراً عليه.",
            "explanation": "انتهاء الحضانة بالرشد - الانتقال الكامل للاستقلالية عند البلوغ القانوني",
            "concepts": ["انتهاء الحضانة", "سن الرشد", "الاستقلالية", "الشؤون الشخصية", "الحجر"],
            "examples": ["بلوغ 18 سنة", "استقلال الشاب في قراراته", "استمرار الولاية على المحجور"],
            "exercises": ["ما سن الرشد الذي تنتهي عنده الحضانة؟", "ما استثناءات انتهاء الحضانة؟"]
        },
        {
            "number": "905",
            "text": "يسقط حق الحاضن في الحضانة إذا أخل بشروطها، أو ثبت عدم أهليته، أو ارتكب ما يضر بالمحضون.",
            "explanation": "سقوط الحق في الحضانة - الانتقاص من الحق عند الإخلال بالشروط أو الإضرار بالطفل",
            "concepts": ["سقوط الحق", "الإخلال بالشروط", "عدم الأهلية", "الضرر", "الإثبات"],
            "examples": ["إهمال في الرعاية", "تعريض الطفل للخطر", "سلوك منحرف يؤثر على الطفل"],
            "exercises": ["متى يسقط حق الحاضن في الحضانة؟", "كيف يثبت الإخلال بالشروط؟"]
        },
        {
            "number": "906",
            "text": "إذا سقط حق الحاضن انتقلت الحضانة إلى من يليه في الأولوية، ويشترط توفر الشروط فيه.",
            "explanation": "انتقال الحضانة - الانتقال التلقائي للحضانة عند سقوط حق الحاضن الأول",
            "concepts": ["انتقال الحضانة", "الأولوية", "الشروط", "التوفر", "التسلسل"],
            "examples": ["انتقال الحضانة من الأم إلى الجدة", "تولي الخالة بعد سقوط حق الأم", "ضرورة توفر الشروط في الحاضن الجديد"],
            "exercises": ["كيف تنتقل الحضانة عند سقوط الحق؟", "ما شروط الحاضن البديل؟"]
        },
        {
            "number": "907",
            "text": "للأب حق مطالبة ابنه المحضون بزيارته والإقامة معه فترات مناسبة، ولا يجوز للحاضن منع ذلك بدون مبرر.",
            "explanation": "حق زيارة الأب - الحق الطبيعي للأب في التواصل مع ابنه والإقامة معه فترات محددة",
            "concepts": ["حق المطالبة", "الزيارة", "الإقامة", "الفترات المناسبة", "المنع بدون مبرر"],
            "examples": ["زيارة نهاية الأسبوع", "الإقامة durante العطلات", "المشاركة في المناسبات العائلية"],
            "exercises": ["ما حقوق الأب في زيارة ابنه؟", "كيف يتم تنظيم فترات الزيارة؟"]
        },
        {
            "number": "908",
            "text": "إذا امتنع الحاضن عن تسليم المحضون لمن له حق الزيارة جاز للقاضي إجباره على التسليم، ويعاقب على الامتناع.",
            "explanation": "إجبار التسليم - السلطة القضائية في إلزام الحاضن بتسليم الطفل للزيارة",
            "concepts": ["الامتناع عن التسليم", "الإجبار القضائي", "التسليم", "العقوبة", "الامتثال"],
            "examples": ["حكم قضائي بالتسليم", "غرامة مالية على الامتناع", "التنفيذ الجبري بالقوة إذا لزم"],
            "exercises": ["كيف يتم إجبار الحاضن على التسليم؟", "ما العقوبات على الامتناع؟"]
        },
        {
            "number": "909",
            "text": "يجب على الحاضن إبلاغ الأب بحالة الابن الصحية والتعليمية، وإطلاعه على تقارير المدارس والطبيب.",
            "explanation": "واجب الإبلاغ - الشفافية في إطلاع الأب على تطورات حالة الطفل",
            "concepts": ["واجب الإبلاغ", "الحالة الصحية", "الحالة التعليمية", "التقارير", "الشفافية"],
            "examples": ["إبلاغ الأب بمرض الابن", "إرسال تقارير المدارس", "إطلاعه على نتائج الفحوصات"],
            "exercises": ["ما واجبات الحاضن تجاه إبلاغ الأب؟", "ما أهمية هذا الواجب؟"]
        },
        {
            "number": "910",
            "text": "للأب حق اختيار مدرسة الابن وتحديد اتجاهه التعليمي، ما لم يكن في ذلك ضرر بمصلحة الابن.",
            "explanation": "حق الأب التعليمي - السلطة في توجيه التعليم واختيار المؤسسات التعليمية",
            "concepts": ["حق الاختيار", "المدرسة", "الاتجاه التعليمي", "الضرر", "مصلحة الابن"],
            "examples": ["اختيار المدرسة المناسبة", "تحديد نوع التعليم", "مراعاة ميول وقدرات الابن"],
            "exercises": ["ما حقوق الأب في مجال تعليم الابن؟", "ما حدود هذه الحقوق؟"]
        },
        {
            "number": "911",
            "text": "إذا اختلف الأب والحاضن في أمر يخص المحضون قدمت مصلحة المحضون، وللقاضي الفصل في الخلاف.",
            "explanation": "حل الخلافات التعليمية - تقديم مصلحة الطفل كمعيار لحل النزاعات بين الأب والحاضن",
            "concepts": ["الخلاف", "مصلحة المحضون", "الفصل القضائي", "التقدير", "الحل العادل"],
            "examples": ["الخلاف على نوع المدرسة", "الاختلاف في النشاطات الإضافية", "تدخل القاضي لتحديد الأفضل"],
            "exercises": ["كيف يتم حل الخلافات بين الأب والحاضن؟", "ما دور المصلحة في الحل؟"]
        },
        {
            "number": "912",
            "text": "للأم الحق في حضانة بنتها حتى بلوغها سن التسع سنوات، والذكر حتى بلوغه سن السبع سنوات.",
            "explanation": "مدة حضانة الأم - الفترات المختلفة حسب جنس الطفل",
            "concepts": ["مدة الحضانة", "البنت", "الذكر", "تسع سنوات", "سبع سنوات"],
            "examples": ["حضانة البنت حتى 9 سنوات", "حضانة الذكر حتى 7 سنوات", "التمييز بين الجنسين في المدة"],
            "exercises": ["ما مدة حضانة الأم للبنت؟", "ما مدة حضانة الأم للذكر؟"]
        },
        {
            "number": "913",
            "text": "إذا انتهت مدة حضانة الأم خير الصغير بين أبويه، فإن اختار أحدهما قدم ما اختاره ما لم تكن المصلحة في غيره.",
            "explanation": "الاختيار بعد انتهاء المدة - انتقال الحق للطفل مع مراقبة المصلحة",
            "concepts": ["انتهاء المدة", "الاختيار", "التقديم", "مراقبة المصلحة", "الاستثناء"],
            "examples": ["اختيار البنت العيش مع الأب", "تجاوز الاختيار إذا كان ضاراً", "تدخل القاضي لحماية المصلحة"],
            "exercises": ["ما حق الطفل بعد انتهاء مدة حضانة الأم؟", "متى يتجاوز القاضي اختيار الطفل؟"]
        },
        {
            "number": "914",
            "text": "يجوز للقاضي تمديد مدة الحضانة إذا كانت مصلحة المحضون تقتضي ذلك، ولو تجاوز السن المحدد.",
            "explanation": "تمديد الحضانة - المرونة في مدد الحضانة حسب ظروف كل حالة ومصلحة الطفل",
            "concepts": ["تمديد الحضانة", "مصلحة المحضون", "تجاوز السن", "المرونة", "التقدير القضائي"],
            "examples": ["تمديد حضانة طفل معاق", "استمرار الحضانة لظروف خاصة", "قرار قضائي بالتمديد"],
            "exercises": ["متى يجوز تمديد مدة الحضانة؟", "من يقرر تمديد الحضانة؟"]
        },
        {
            "number": "915",
            "text": "إذا كان المحضون معاقاً أو مريضاً مرضاً مزمناً تستمر الحضانة ما دام محتاجاً للرعاية الخاصة.",
            "explanation": "حضانة المعاق والمريض - الاستمرارية في الحضانة لحين زوال الحاجة للرعاية",
            "concepts": ["المعاق", "المريض المزمن", "الرعاية الخاصة", "الاستمرارية", "زوال الحاجة"],
            "examples": ["حضانة طفل مصاب بالتوحد", "رعاية مريض بإعاقة حركية", "استمرار الحضانة حتى التحسن"],
            "exercises": ["ما حكم حضانة الطفل المعاق؟", "متى تنتهي حضانة المعاق؟"]
        },
        {
            "number": "916",
            "text": "يجب على الحاضن توفير البيئة المناسبة لنمو المحضون، وحمايته من المخاطر، وعدم تعريضه للضرر.",
            "explanation": "البيئة الآمنة - توفير الظروف الملائمة للنمو والحماية من الأخطار",
            "concepts": ["البيئة المناسبة", "النمو", "الحماية", "المخاطر", "عدم التعريض للضرر"],
            "examples": ["توفير سكن آمن", "حماية من العنف الأسري", "منع التواصل مع رفاق السوء"],
            "exercises": ["ما واجبات الحاضن في توفير البيئة الآمنة؟", "كيف يتم حماية الطفل من المخاطر؟"]
        },
        {
            "number": "917",
            "text": "إذا أخل الحاضن بواجباته جاز للقاضي نقله إلى حاضن آخر، بعد التحقق من وجود المقتضى.",
            "explanation": "نقل الحضانة - التغيير في الحاضن عند الإخلال بالواجبات",
            "concepts": ["نقل الحضانة", "الإخلال بالواجبات", "التحقق", "المقتضى", "الحاضن البديل"],
            "examples": ["نقل الحضانة لإهمال في الرعاية", "التغيير لوجود خطر على الطفل", "انتقال الحضانة لشخص آخر"],
            "exercises": ["متى يجوز نقل الحضانة؟", "كيف يتم التحقق من الإخلال؟"]
        },
        {
            "number": "918",
            "text": "للأب حق استضافة الابن في الإجازات والعطلات، وتحدد فترات الاستضافة بما لا يضر بمصلحة الابن.",
            "explanation": "حق الاستضافة - تخصيص فترات للإقامة مع الأب durante العطلات",
            "concepts": ["حق الاستضافة", "الإجازات", "العطلات", "التحديد", "عدم الضرر"],
            "examples": ["إقامة durante العطلة الصيفية", "زيارة في عطلات الأعياد", "تقسيم العطلات بين الوالدين"],
            "exercises": ["ما حق الأب في استضافة الابن؟", "كيف يتم تنظيم فترات الاستضافة؟"]
        },
        {
            "number": "919",
            "text": "إذا سافر الحاضن سفراً طويلاً جاز للأب المطالبة بالحضانة durante السفر، أو تحديد زيارة منتظمة.",
            "explanation": "الحضانة durante السفر - التعديل في الترتيبات عند سفر الحاضن",
            "concepts": ["سفر الحاضن", "المطالبة بالحضانة", "خلال السفر", "الزيارة المنتظمة", "التعديل"],
            "examples": ["سفر الأم للعلاج", "انتقال الحضانة للأب durante السفر", "تنظيم زيارات مكثفة"],
            "exercises": ["ما تأثير سفر الحاضن على الحضانة؟", "ما الخيارات المتاحة للأب؟"]
        },
        {
            "number": "920",
            "text": "تسري على الحضانة الأحكام الشرعية، وما ورد في هذا القانون يعتبر تطبيقاً لها، مع مراعاة مصلحة المحضون.",
            "explanation": "المرجعية الشرعية - الأصل في أحكام الحضانة هو الشريعة الإسلامية مع التركيز على مصلحة الطفل",
            "concepts": ["الأحكام الشرعية", "التطبيق", "مصلحة المحضون", "المراعاة", "المرجعية"],
            "examples": ["تطبيق أحكام المذاهب الإسلامية", "الاستناد إلى القواعد الفقهية", "تقديم المصلحة في التطبيق"],
            "exercises": ["ما المرجع الأساسي لأحكام الحضانة؟", "ما دور مصلحة الطفل في التطبيق؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
def show_inheritance_provisions_921_to_950():
    """المواد 921-950: أحكام الميراث - كاملة"""
    st.markdown("#### 📜 الباب الخامس: الميراث (المواد 921-950)")
    
    articles = [
        {
            "number": "921",
            "text": "الإرث هو انتقال مال الميت إلى ورثته الأحياء، ويشمل الأموال والحقوق والديون، ويتم حسب الأنصبة المقررة شرعاً.",
            "explanation": "تعريف الإرث - الانتقال القانوني للملكية من المتوفي إلى ورثته وفقاً للشريعة الإسلامية",
            "concepts": ["تعريف الإرث", "انتقال المال", "الورثة الأحياء", "الأنصبة الشرعية", "الحقوق والديون"],
            "examples": ["توزيع تركة المتوفي", "انتقال الملكية للورثة", "تطبيق الفرائض الشرعية"],
            "exercises": ["ما هو التعريف القانوني للإرث؟", "ما الفرق بين الإرث والوصية؟"]
        },
        {
            "number": "922",
            "text": "يشترط في المورث أن يكون ميتاً حقيقة أو حكماً، وفي الوارث أن يكون حياً عند موت المورث، وفي الموروث أن يكون قابلاً للتوريث.",
            "explanation": "شروط الإرث - العناصر الأساسية التي يجب توفرها لقيام الإرث",
            "concepts": ["شروط الإرث", "موت المورث", "حياة الوارث", "قابلية التوريث", "الموت الحكمي"],
            "examples": ["وفاة حقيقية", "حكم بالموت غيبة", "حياة الوارث عند الوفاة", "مال قابلاً للتوريث"],
            "exercises": ["ما شروط قيام الإرث؟", "ما معنى الموت الحكمي؟"]
        },
        {
            "number": "923",
            "text": "ينقسم الورثة إلى أصحاب فروض وعصبات، فأصحاب الفروض هم من لهم أنصبة محددة، والعصبات هم من يأخذون الباقي.",
            "explanation": "أقسام الورثة - التقسيم الأساسي للورثة حسب طبيعة استحقاقهم",
            "concepts": ["أصحاب الفروض", "العصبات", "الأنصبة المحددة", "الباقي", "التقسيم"],
            "examples": ["البنات صاحبات فرض", "الأبناء عصبة", "الأم صاحبة فرض", "الأب عصبة"],
            "exercises": ["ما الفرق بين أصحاب الفروض والعصبات؟", "من يأخذ الباقي بعد الفروض؟"]
        },
        {
            "number": "924",
            "text": "أصحاب الفروض هم: الزوج، والزوجة، والأم، والأب، والجد، والجدة، والبنات، وبنات الابن، والأخوات.",
            "explanation": "أصحاب الفروض المحددون - الورثة الذين لهم أنصبة محددة في القرآن والسنة",
            "concepts": ["أصحاب الفروض", "الزوج", "الزوجة", "الأم", "الأب", "الجد", "الجدة", "البنات", "بنات الابن", "الأخوات"],
            "examples": ["للزوج النصف مع عدم الولد", "للأم الثلث مع عدم الولد", "للأب السدس مع الولد"],
            "exercises": ["من هم أصحاب الفروض؟", "ما هي بعض الأنصبة المحددة؟"]
        },
        {
            "number": "925",
            "text": "للزوج النصف من تركة زوجته إذا لم يكن لها ولد، والربع إذا كان لها ولد، سواء كان الولد منه أو من غيره.",
            "explanation": "نصيب الزوج - المقدار المحدد للزوج حسب وجود الولد من عدمه",
            "concepts": ["نصيب الزوج", "النصف", "الربع", "وجود الولد", "التركة"],
            "examples": ["نصف التركة بدون أولاد", "ربع التركة مع وجود أولاد", "الولد يشمل الذكر والأنثى"],
            "exercises": ["ما نصيب الزوج بدون أولاد؟", "كيف يتغير نصيبه مع وجود الأولاد؟"]
        },
        {
            "number": "926",
            "text": "للزوجة الربع من تركة زوجها إذا لم يكن له ولد، والثمن إذا كان له ولد، سواء كان الولد منها أو من غيرها.",
            "explanation": "نصيب الزوجة - المقدار المحدد للزوجة حسب وجود الولد من عدمه",
            "concepts": ["نصيب الزوجة", "الربع", "الثمن", "وجود الولد", "التركة"],
            "examples": ["ربع التركة بدون أولاد", "ثمن التركة مع وجود أولاد", "تعدد الزوجات يقتسمن النصيب"],
            "exercises": ["ما نصيب الزوجة بدون أولاد؟", "كيف يتغير نصيبها مع وجود الأولاد؟"]
        },
        {
            "number": "927",
            "text": "للأم الثلث من تركة ولدها إذا لم يكن له ولد، والسدس إذا كان له ولد، وتأخذ الثلث مع وجود الإخوة في بعض الحالات.",
            "explanation": "نصيب الأم - المقدار المتغير حسب وجود الأحفاد والإخوة",
            "concepts": ["نصيب الأم", "الثلث", "السدس", "وجود الولد", "وجود الإخوة"],
            "examples": ["ثلث التركة بدون أولاد", "سدس التركة مع وجود أولاد", "ثلث الباقي مع الإخوة لأم"],
            "exercises": ["ما نصيب الأم بدون أولاد؟", "متى تأخذ الأم الثلث مع وجود أولاد؟"]
        },
        {
            "number": "928",
            "text": "للأب السدس من تركة ابنه مع وجود الولد الذكر، ويأكل التركة كلها بالتعصيب إذا لم يكن هناك وارث آخر.",
            "explanation": "نصيب الأب - الجمع بين الفرض والتعصيب حسب وجود الورثة الآخرين",
            "concepts": ["نصيب الأب", "السدس", "التعصيب", "الولد الذكر", "أكل التركة"],
            "examples": ["سدس مع الابن", "تعصيب مع البنت", "أكل كل التركة عند انفرادها"],
            "exercises": ["ما نصيب الأب مع الابن؟", "متى يأخذ الأب كل التركة؟"]
        },
        {
            "number": "929",
            "text": "للابن الذكر مثل حظ الأنثيين، ويأخذ الباقي بعد أصحاب الفروض، وإذا انفرد أخذ كل التركة.",
            "explanation": "نصيب الابن - التفضيل في الميراث مع حق التعصيب",
            "concepts": ["الابن الذكر", "مثل حظ الأنثيين", "الباقي", "التعصيب", "الانفراد"],
            "examples": ["ضعف نصيب الأخت", "أخذ الباقي بعد الأم", "أخذ كل التركة عند عدم وجود وارث"],
            "exercises": ["ما نسبة تفضيل الذكر على الأنثى؟", "كيف يأخذ الابن الباقي؟"]
        },
        {
            "number": "930",
            "text": "للابنة النصف من تركة أبيها إذا انفردت، والثلثين إذا تعددت البنات، وتأخذ الباقي مع الابن بالتعصيب.",
            "explanation": "نصيب البنت - الأنصبة المختلفة حسب الانفراد والتعدد والاشتراك مع الذكور",
            "concepts": ["البنت", "النصف", "الثلثان", "التعدد", "التعصيب"],
            "examples": ["نصف التركة لبنت واحدة", "ثلثا التركة لبنتين فأكثر", "الباقي مع الابن"],
            "exercises": ["ما نصيب البنت المنفردة؟", "كيف يتغير نصيب البنات بالتعدد؟"]
        },
        {
            "number": "931",
            "text": "للجد السدس مع وجود الابن، ويأخذ الباقي بالتعصيب إذا لم يوجد ابن، ويتحاذى مع الإخوة في بعض الحالات.",
            "explanation": "نصيب الجد - التوسط بين الفرض والتعصيب مع الاشتراك مع الإخوة",
            "concepts": ["نصيب الجد", "السدس", "التعصيب", "الابن", "التحاذي مع الإخوة"],
            "examples": ["سدس مع الابن", "تعصيب مع البنت", "تحاذي مع الأخ"],
            "exercises": ["ما نصيب الجد مع الابن؟", "كيف يتعامل الجد مع الإخوة؟"]
        },
        {
            "number": "932",
            "text": "للجدة السدس من تركة حفيدها إذا كانت أم الأم أو أم الأب، ولا ترث الجدة من جهة الأب مع وجود الجد.",
            "explanation": "نصيب الجدة - النصيب المحدد مع شروط الاستحقاق",
            "concepts": ["نصيب الجدة", "السدس", "أم الأم", "أم الأب", "شروط الاستحقاق"],
            "examples": ["سدس لأم الأم", "سدس لأم الأب", "منع الجدة مع وجود الجد"],
            "exercises": ["ما نصيب الجدة؟", "متى لا ترث الجدة؟"]
        },
        {
            "number": "933",
            "text": "للأخ الشقيق النصف إذا انفرد، والثلثين إذا تعدد، ويأخذ الباقي مع الأخت بالتعصيب، ولا يرث مع الابن.",
            "explanation": "نصيب الأخ الشقيق - الأنصبة المختلفة حسب القرابة والورثة الآخرين",
            "concepts": ["الأخ الشقيق", "النصف", "الثلثان", "التعصيب", "المنع مع الابن"],
            "examples": ["نصف التركة لأخ شقيق منفرد", "ثلثا التركة لأخوين شقيقين", "الباقي مع الأخت الشقيقة"],
            "exercises": ["ما نصيب الأخ الشقيق المنفرد؟", "متى لا يرث الأخ الشقيق؟"]
        },
        {
            "number": "934",
            "text": "للأخت الشقيقة النصف إذا انفردت، والثلثين إذا تعددت، وتأخذ الباقي مع الأخ بالتعصيب، ولا ترث مع الابن.",
            "explanation": "نصيب الأخت الشقيقة - الأنصبة المختلفة حسب الانفراد والتعدد والاشتراك",
            "concepts": ["الأخت الشقيقة", "النصف", "الثلثان", "التعصيب", "المنع مع الابن"],
            "examples": ["نصف التركة لأخت شقيقة منفردة", "ثلثا التركة لأختين شقيقتين", "الباقي مع الأخ الشقيق"],
            "exercises": ["ما نصيب الأخت الشقيقة المنفردة؟", "كيف ترث الأخت الشقيقة مع الأخ؟"]
        },
        {
            "number": "935",
            "text": "للأخ لأم السدس إذا انفرد، والثلث إذا تعدد، ويقتسمون الثلث بالتساوي بين الذكور والإناث.",
            "explanation": "نصيب الأخ لأم - النصيب المحدد مع المساواة بين الذكور والإناث",
            "concepts": ["الأخ لأم", "السدس", "الثلث", "التساوي", "الذكور والإناث"],
            "examples": ["سدس لأخ لأم منفرد", "ثلث لأخوين لأم", "تساوي الذكر والأنثى في النصيب"],
            "exercises": ["ما نصيب الأخ لأم المنفرد؟", "كيف يتغير نصيبه بالتعدد؟"]
        },
        {
            "number": "936",
            "text": "للأخت لأم السدس إذا انفردت، والثلث إذا تعددت، وتقتسم الثلث بالتساوي مع الإخوة لأم.",
            "explanation": "نصيب الأخت لأم - النصيب المحدد مع المساواة الكاملة مع الإخوة",
            "concepts": ["الأخت لأم", "السدس", "الثلث", "التساوي", "الاقتسام"],
            "examples": ["سدس لأخت لأم منفردة", "ثلث لأختين لأم", "تساوي النصيب مع الإخوة لأم"],
            "exercises": ["ما نصيب الأخت لأم المنفردة؟", "هل تفضل الذكور على الإناث في هذا النصيب؟"]
        },
        {
            "number": "937",
            "text": "إذا اجتمعت الفروض وزادت على التركة عمل بالعول، فينقص من جميع الأنصبة بنسبة زيادة الفروض.",
            "explanation": "العول - التخفيض النسبي في الأنصبة عند زيادة مجموع الفروض على أصل التركة",
            "concepts": ["العول", "اجتماع الفروض", "الزيادة", "التخفيض النسبي", "الأنصبة"],
            "examples": ["عول من 6 إلى 7", "عول من 12 إلى 13", "تخفيض جميع الأنصبة بنسبة واحدة"],
            "exercises": ["ما هو العول؟", "كيف يتم توزيع التركة في حالة العول؟"]
        },
        {
            "number": "938",
            "text": "إذا فضلت التركة بعد توزيع الفروض ولم يكن هناك عصبة ردت الزيادة على أصحاب الفروض بنسبة أنصبهم.",
            "explanation": "الرد - إعادة الزيادة إلى أصحاب الفروض عند عدم وجود عصبة",
            "concepts": ["الرد", "فضل التركة", "أصحاب الفروض", "النسبة", "عدم وجود عصبة"],
            "examples": ["رد الزيادة على البنات", "رد على الأم", "التوزيع النسبي للزيادة"],
            "exercises": ["ما هو الرد؟", "كيف يتم توزيع الزيادة في الرد؟"]
        },
        {
            "number": "939",
            "text": "يحجب بعض الورثة بعضاً، فالحاجب هو الذي يمنع غيره من الإرث، والمحجوب هو الممنوع من الإرث.",
            "explanation": "الحجب - المنع من الإرث أو من بعضه بسبب وجود وارث آخر",
            "concepts": ["الحجب", "الحاجب", "المحجوب", "المنع", "الإرث"],
            "examples": ["حجب الإخوة بالابن", "حجب الجدة بالجد", "حجب الأخت بالأخ"],
            "exercises": ["ما هو الحجب؟", "ما الفرق بين الحاجب والمحجوب؟"]
        },
        {
            "number": "940",
            "text": "الحجب نوعان: حجب حرمان وهو منع الإرث كلياً، وحجب نقصان وهو منع بعض الإرث.",
            "explanation": "أنواع الحجب - التقسيم حسب درجة المنع",
            "concepts": ["حجب حرمان", "حجب نقصان", "المنع الكلي", "المنع الجزئي", "الدرجة"],
            "examples": ["حرمان الأخ بالابن", "نقصان الأم من الثلث إلى السدس", "حرمان الجدة بالجد"],
            "exercises": ["ما الفرق بين حجب الحرمان وحجب النقصان؟", "أعط أمثلة على كل نوع"]
        },
        {
            "number": "941",
            "text": "لا يرث القاتل من المقتول، سواء كان القتل عمداً أو خطأ، وتنتقل تركته إلى الورثة الآخرين.",
            "explanation": "حرمان القاتل - المنع الكلي من الإرث بسبب القتل",
            "concepts": ["القاتل", "المقتول", "الحرمان", "القتل العمد", "القتل الخطأ"],
            "examples": ["حرمان الابن القاتل لأبيه", "انتقال التركة للورثة الآخرين", "تطبيق الحرمان في جميع حالات القتل"],
            "exercises": ["هل يرث القاتل من المقتول؟", "ما أنواع القتل التي يطبق فيها الحرمان؟"]
        },
        {
            "number": "942",
            "text": "لا يرث المختلفون في الدين، فلا يرث المسلم غير المسلم، ولا يرث غير المسلم المسلم.",
            "explanation": "حرمان المختلفين في الدين - المنع المتبادل بين المسلمين وغير المسلمين",
            "concepts": ["اختلاف الدين", "الحرمان", "المسلم", "غير المسلم", "المنع المتبادل"],
            "examples": ["عدم توريث الأب غير المسلم لابنه المسلم", "عدم توريث الابن غير المسلم لأبيه المسلم"],
            "exercises": ["هل يرث غير المسلم من المسلم؟", "ما حكم توريث المسلم من غير المسلم؟"]
        },
        {
            "number": "943",
            "text": "يرث الرقيق من سيده، ولا يرث السيد من رقيقه، وتوزع تركته على ورثة سيده.",
            "explanation": "ميراث الرقيق - الاستثناء في توريث العبد من سيده",
            "concepts": ["الرقيق", "السيد", "الإرث", "الاستثناء", "توريث العبد"],
            "examples": ["إرث العبد من سيده", "عدم إرث السيد من عبده", "توزيع تركة العبد على ورثة السيد"],
            "exercises": ["من يرث من الرقيق؟", "هل يرث السيد من رقيقه؟"]
        },
        {
            "number": "944",
            "text": "توزع التركة بعد سداد الديون وتنفيذ الوصية، ويبدأ بأصحاب الفروض ثم العصبات.",
            "explanation": "ترتيب التوزيع - الأولويات في توزيع التركة بعد الوفاء بالالتزامات",
            "concepts": ["ترتيب التوزيع", "سداد الديون", "تنفيذ الوصية", "أصحاب الفروض", "العصبات"],
            "examples": ["سداد ديون المتوفي أولاً", "تنفيذ الوصية الواجبة", "توزيع الباقي على الورثة"],
            "exercises": ["ما ترتيب توزيع التركة؟", "متى يتم توزيع التركة على الورثة؟"]
        },
        {
            "number": "945",
            "text": "تجوز الوصية بحدود الثلث لغير الوارث، ولا تجوز للوارث إلا برضا الورثة الآخرين بعد الموت.",
            "explanation": "الوصية - التبرع بجزء من التركة بعد الوفاة ضمن الحدود المسموحة",
            "concepts": ["الوصية", "الثلث", "غير الوارث", "الوارث", "رضا الورثة"],
            "examples": ["الوصية بثلث التركة لابن السبيل", "الوصية للوارث برضا الباقين", "تحديد الثلث كحد أقصى"],
            "exercises": ["ما الحد الأقصى للوصية؟", "هل تجوز الوصية للوارث؟"]
        },
        {
            "number": "946",
            "text": "إذا أوصى بأكثر من الثلث لم تنفذ الزيادة إلا برضا الورثة، فإن رضوا نفذت، وإن لم يرضوا لم تنفذ.",
            "explanation": "الوصية فوق الثلث - المشروطية في تنفيذ الزيادة عن الثلث",
            "concepts": ["الوصية فوق الثلث", "الزيادة", "رضا الورثة", "التنفيذ", "الرفض"],
            "examples": ["الوصية بالنصف", "رضا الورثة بالزيادة", "رفض الورثة للزيادة"],
            "exercises": ["ما حكم الوصية بأكثر من الثلث؟", "كيف تنفذ الوصية الزائدة عن الثلث؟"]
        },
        {
            "number": "947",
            "text": "تسقط الوصية إذا مات الموصى له قبل الموصي، إلا إذا كان وارثاً فرضت في تركته.",
            "explanation": "سقوط الوصية - انتهاء الوصية بوفاة الموصى له قبل الموصي",
            "concepts": ["سقوط الوصية", "موت الموصى له", "قبل الموصي", "الوارث", "التركة"],
            "examples": ["وفاة الابن الموصى له قبل الأب", "سقوط الوصية", "استثناء الوصية للوارث"],
            "exercises": ["متى تسقط الوصية؟", "ما استثناءات سقوط الوصية؟"]
        },
        {
            "number": "948",
            "text": "يجوز الرجوع في الوصية ما دام الموصي حياً، ولا يجوز الرجوع بعد موته إلا بشروط.",
            "explanation": "الرجوع في الوصية - إمكانية الإلغاء durante حياة الموصي",
            "concepts": ["الرجوع في الوصية", "حياة الموصي", "الإلغاء", "بعد الموت", "الشروط"],
            "examples": ["إلغاء الوصية كتابة", "الرجوع شفوياً", "استحالة الرجوع بعد الوفاة"],
            "exercises": ["هل يجوز الرجوع في الوصية؟", "متى يمكن الرجوع في الوصية؟"]
        },
        {
            "number": "949",
            "text": "تقدم الوصية الواجبة على الوصية الاختيارية، وتشمل الأقارب الذين لا يرثون كالأحفاد.",
            "explanation": "الوصية الواجبة - الإلزام القانوني بالوصية لبعض الأقارب المحرومين",
            "concepts": ["الوصية الواجبة", "الوصية الاختيارية", "التقديم", "الأقارب", "الأحفاد"],
            "examples": ["وصية واجبة للحفيد", "تقدم على الوصايا الأخرى", "تحديد مقدارها"],
            "exercises": ["ما هي الوصية الواجبة؟", "لمن تجب الوصية الواجبة؟"]
        },
        {
            "number": "950",
            "text": "تسري على الميراث الأحكام الشرعية الإسلامية، وما ورد في هذا القانون يعتبر تطبيقاً لها ما لم يوجد نص مخالف.",
            "explanation": "المرجعية الشرعية - الأصل في أحكام الميراث هو الشريعة الإسلامية",
            "concepts": ["الأحكام الشرعية", "الشريعة الإسلامية", "التطبيق", "النص المخالف", "المرجعية"],
            "examples": ["تطبيق الفرائض الشرعية", "الاستناد إلى القرآن والسنة", "مراعاة المذاهب الإسلامية"],
            "exercises": ["ما المرجع الأساسي لأحكام الميراث؟", "ما دور النصوص القانونية في الميراث؟"]
        }
    ]
    
    for article in articles:
        with st.expander(f"📌 المادة {article['number']}: {article['explanation']}", expanded=False):
            show_article_detail(article)
                                                              
# ==========================
# 🎯 نظام التقدم والتقييم
# ==========================

def setup_progress_tracking():
    """إعداد نظام تتبع التقدم"""
    if 'civil_law_progress' not in st.session_state:
        st.session_state.civil_law_progress = {
            'book_1': {f'group_{i}': 0 for i in range(1, 6)},
            'book_2': 0,
            'book_3': 0, 
            'book_4': 0,
            'book_5': 0
        }
    
    if 'completed_articles' not in st.session_state:
        st.session_state.completed_articles = set()

def show_progress_dashboard():
    """عرض لوحة التقدم"""
    st.sidebar.markdown("## 📊 تقدم الدراسة")
    
    total_articles = 50  # للكتاب الأول فقط
    completed = len(st.session_state.completed_articles)
    
    st.sidebar.progress(completed / total_articles)
    st.sidebar.write(f"**المواد المكتملة:** {completed} / {total_articles}")
    
    # تقدم الكتب
    for book in range(1, 6):
        progress = st.session_state.civil_law_progress.get(f'book_{book}', 0)
        st.sidebar.write(f"الكتاب {book}: {progress}%")

# ==========================
# 🚀 التشغيل الرئيسي
# ==========================

def main():
    """الدالة الرئيسية للتشغيل"""
    setup_progress_tracking()
    
    st.set_page_config(
        page_title="القانون المدني الأردني - النظام الشامل",
        page_icon="🏛️",
        layout="wide"
    )
    
    # تحميل CSS
    with open('style.css') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    
    show_comprehensive_civil_law_system()
    show_progress_dashboard()

if __name__ == "__main__":
    main()