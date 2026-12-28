# -*- coding: utf-8 -*-
"""Модуль 1 программы «Цифровой куратор».

Темы:
1.1. Роль цифрового куратора (2 часа)
1.2. Нормативно-правовая база и этика (2 часа)
1.3. Информационная безопасность и защита персональных данных (4 часа)
1.4. Профессиональная ответственность и социальная миссия (2 часа)
Промежуточная аттестация (2 часа самостоятельной работы): тест + ситуационная задача.

Запуск: streamlit run digital_curator_module1.py
Зависимости: streamlit (pandas не требуется).
"""

from __future__ import annotations

import csv
import io
import re
from datetime import datetime
from pathlib import Path

import streamlit as st


# ============================================================================
# 1. НАСТРОЙКА СТРАНИЦЫ И ОФОРМЛЕНИЯ
# ============================================================================

st.set_page_config(
    page_title="Цифровой куратор — модуль 1",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BG_PATH = Path(__file__).with_name("bg2.png")

CSS = r"""
<style>
:root {
    --bg-primary: #110E1F;
    --bg-card: rgba(255,255,255,.055);
    --bg-card-hover: rgba(255,255,255,.085);
    --border-card: rgba(255,255,255,.10);
    --text-primary: #FFFFFF;
    --text-secondary: #F0F0F8;
    --text-muted: #A7A7C0;
    --accent-green: #00BD63;
    --accent-cyan: #40C4FF;
    --input-bg: rgba(21,28,49,1);
}
.stApp { background: transparent; color: var(--text-primary); line-height: 1.62; }
.block-container { padding: 2.2rem 2rem 3rem 2rem; max-width: 1440px; }
.main-header {
    font-size: clamp(1.65rem, 3vw, 2.35rem); font-weight: 650;
    color: var(--accent-green); letter-spacing: -.025em;
    border-left: 5px solid var(--accent-cyan); padding-left: 1rem;
    line-height: 1.2; margin: .25rem 0 1.1rem 0;
}
.sub-header { color: var(--text-secondary); font-size: 1.08rem; margin-bottom: 1.2rem; }
.theory-card, .mission-card, .info-card {
    background: var(--bg-card); border: 1px solid var(--border-card);
    border-radius: 18px; padding: 1.35rem 1.55rem; margin: .8rem 0 1.25rem 0;
    box-shadow: 0 8px 26px rgba(0,0,0,.24);
}
.theory-card { border-left: 4px solid var(--accent-cyan); }
.mission-card { border-left: 4px solid var(--accent-green); }
.theory-card h3, .mission-card h3 { color: var(--accent-cyan); margin-top: 0; }
.bridge-block {
    background: rgba(64,196,255,.09); border-left: 4px solid var(--accent-cyan);
    border-radius: 12px; padding: 1rem 1.2rem; margin: 1rem 0;
}
.warning-block {
    background: rgba(255,193,7,.08); border-left: 4px solid #FFC107;
    border-radius: 12px; padding: 1rem 1.2rem; margin: 1rem 0;
}
.score-display { color: var(--accent-green); font-size: 1.45rem; font-weight: 700; margin: .6rem 0; }
.step-caption { color: var(--text-muted); font-size: .9rem; margin-bottom: .35rem; }
.stButton button {
    border-radius: 999px; font-weight: 650; padding: .55rem 1.15rem;
    border: 1px solid rgba(255,255,255,.12);
}
.stButton button[kind="primary"] { background: var(--accent-green); color: #07140D; border: 0; }
section[data-testid="stSidebar"] { background: rgba(11,10,22,.96); border-right: 1px solid var(--border-card); }
section[data-testid="stSidebar"] .stButton button {
    width: 100%; text-align: left; justify-content: flex-start;
    border-radius: 10px; padding: .4rem .65rem;
}
.stProgress > div > div { background: linear-gradient(90deg, var(--accent-cyan), var(--accent-green)); }
textarea, input[type="text"], input[type="password"] { background: var(--input-bg) !important; color: #fff !important; }
.stRadio label, .stCheckbox label { color: var(--text-secondary) !important; }
div[data-testid="stAlert"] { border-radius: 12px; }
.small-note { color: var(--text-muted); font-size: .88rem; }
@media (max-width: 900px) {
  .block-container { padding: 1.2rem .8rem 2rem .8rem; }
  .theory-card, .mission-card, .info-card { padding: 1rem; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# Необязательный фон. Приложение продолжает работать, даже если bg2.png отсутствует.
if BG_PATH.exists():
    import base64
    encoded = base64.b64encode(BG_PATH.read_bytes()).decode("ascii")
    st.markdown(
        f"<style>body{{background-image:linear-gradient(rgba(17,14,31,.96),rgba(17,14,31,.96)),"
        f"url('data:image/png;base64,{encoded}');background-position:center;background-size:cover;"
        f"background-attachment:fixed;}}</style>",
        unsafe_allow_html=True,
    )


# ============================================================================
# 2. СТРУКТУРА МОДУЛЯ И СОСТОЯНИЕ ПРИЛОЖЕНИЯ
# ============================================================================

TOPICS = {
    "topic11": {
        "title": "1.1. Роль цифрового куратора",
        "hours": "2 часа",
        "steps": ["Профессия и её задачи", "Кому и чем помогает куратор", "Границы профессиональной роли"],
        "completed_key": "done_topic11",
        "steps_key": "completed_steps_11",
        "max_key": "max_step_11",
        "total": 3,
    },
    "module12": {
        "title": "1.2. Нормативно-правовая база и этика",
        "hours": "2 часа",
        "steps": ["Введение", "Участники цифрового мира", "Персональные данные", "Этический кейс", "Самопроверка"],
        "completed_key": "done_module12",
        "steps_key": "completed_steps_12",
        "max_key": "max_step_12",
        "total": 5,
    },
    "module13": {
        "title": "1.3. Информационная безопасность и защита персональных данных",
        "hours": "4 часа",
        "steps": ["Вводный переход", "Анализ угроз", "Надёжные пароли", "Памятка по приватности", "Ситуационный кейс", "Итоговый проект", "Рефлексия"],
        "completed_key": "done_module13",
        "steps_key": "completed_steps_13",
        "max_key": "max_step_13",
        "total": 7,
    },
    "topic14": {
        "title": "1.4. Профессиональная ответственность и социальная миссия",
        "hours": "2 часа",
        "steps": ["Цифровое неравенство", "Ответственность и границы помощи", "Рефлексия и профессиональная позиция"],
        "completed_key": "done_topic14",
        "steps_key": "completed_steps_14",
        "max_key": "max_step_14",
        "total": 3,
    },
}

TOPIC_ORDER = ["topic11", "module12", "module13", "topic14"]
NEXT_PAGE = {
    "topic11": "module12",
    "module12": "module13",
    "module13": "topic14",
    "topic14": "attestation",
}
PREVIOUS_TOPIC = {
    "module12": "topic11",
    "module13": "module12",
    "topic14": "module13",
}

ATTESTATION_TEST_PASS_SCORE = 7  # Настраиваемый рекомендуемый порог тестовой части (из 10).

DEFAULT_STATE = {
    "page": "intro",
    "attestation_test_checked": False,
    "attestation_score": 0,
    "attestation_case_submitted": False,
    "attestation_case_data": {},
    "attestation_completed_at": "",
    # Тема 1.1
    "t11_q_role": None,
    "t11_roles_checked": False,
    "t11_role_1": "Не выбрано",
    "t11_role_2": "Не выбрано",
    "t11_role_3": "Не выбрано",
    "t11_boundary_choice": None,
    "t11_boundary_explanation": "",
    "t11_boundary_checked": False,
    # Тема 1.2
    "intro_q1": None,
    "match_Обладатель информации": "Не выбрано",
    "match_Оператор персональных данных": "Не выбрано",
    "match_Провайдер": "Не выбрано",
    "match_Владелец сайта": "Не выбрано",
    "match_Пользователь": "Не выбрано",
    "step1_checked": False,
    "step1_score": 0,
    "step2_q1": None,
    "step2_q2": None,
    "step2_q3": None,
    "step2_q4": None,
    "step2_reflection": "",
    "step3_q1": None,
    "step3_q2": None,
    **{f"checklist_{i}": False for i in range(1, 11)},
    "final_text": "",
    # Тема 1.3
    **{f"m13_threat_{i}": "Не выбрано" for i in range(1, 9)},
    "m13_sort_checked": False,
    "m13_sort_score": 0,
    "m13_password_answer": None,
    **{f"m13_pw_principle_{i}": False for i in range(1, 8)},
    "m13_password_checked": False,
    "m13_memo": {},
    "m13_memo_sent": False,
    "m13_case_choice": None,
    "m13_case_justification": "",
    "m13_case_sent": False,
    "m13_project": "",
    "m13_project_sent": False,
    "m13_reflection": "",
    "m13_reflection_sent": False,
    # Тема 1.4
    "t14_q1": None,
    "t14_boundary_1": "Не выбрано",
    "t14_boundary_2": "Не выбрано",
    "t14_boundary_3": "Не выбрано",
    "t14_boundaries_checked": False,
    "t14_reflection": "",
    "t14_reflection_checked": False,
    # Прогресс
    "done_topic11": False,
    "done_module12": False,
    "done_module13": False,
    "done_topic14": False,
    "completed_steps_11": [False] * 3,
    "completed_steps_12": [False] * 5,
    "completed_steps_13": [False] * 7,
    "completed_steps_14": [False] * 3,
    "max_step_11": 0,
    "max_step_12": 0,
    "max_step_13": 0,
    "max_step_14": 0,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, (list, dict)) else value


def reset_course_state() -> None:
    """Сброс состояния выполняется callback-ом до повторной отрисовки страницы."""
    for key in list(st.session_state.keys()):
        del st.session_state[key]


def topic_accessible(page: str) -> bool:
    if page == "topic11":
        return True
    if page == "module12":
        return bool(st.session_state.done_topic11)
    if page == "module13":
        return bool(st.session_state.done_module12)
    if page == "topic14":
        return bool(st.session_state.done_module13)
    if page == "attestation":
        return bool(st.session_state.done_topic14)
    return True


def go_to_page(page: str, step: int = 0) -> None:
    if page in TOPICS and not topic_accessible(page):
        st.warning("Сначала завершите предыдущую тему.")
        return
    st.session_state.page = page
    if page in TOPICS:
        st.session_state[f"step_{page}"] = step
    st.rerun()


def advance_topic(page: str, step: int) -> None:
    """Отмечает текущий шаг и переводит на следующий шаг/тему."""
    meta = TOPICS[page]
    completed = st.session_state[meta["steps_key"]]
    completed[step] = True
    st.session_state[meta["steps_key"]] = completed

    if step < meta["total"] - 1:
        next_step = step + 1
        st.session_state[meta["max_key"]] = max(st.session_state[meta["max_key"]], next_step)
        st.session_state[f"step_{page}"] = next_step
    else:
        st.session_state[meta["completed_key"]] = True
        next_page = NEXT_PAGE[page]
        st.session_state.page = next_page
        if next_page in TOPICS:
            st.session_state[f"step_{next_page}"] = 0
    st.rerun()


def step_back(page: str, step: int) -> None:
    st.session_state[f"step_{page}"] = max(0, step - 1)
    st.rerun()


def render_indicator(page: str, step: int) -> None:
    meta = TOPICS[page]
    total = meta["total"]
    percent = (step + 1) / total
    st.markdown(
        f'<div class="step-caption">{meta["title"]} · шаг {step + 1} из {total} · {meta["hours"]}</div>',
        unsafe_allow_html=True,
    )
    st.progress(percent)


def render_nav(page: str, step: int, disabled: bool = False, next_label: str = "Далее →") -> None:
    st.markdown('<div class="nav-container"></div>', unsafe_allow_html=True)
    left, right = st.columns([1, 1])
    with left:
        if st.button("← Назад", key=f"back_{page}_{step}", disabled=(step == 0), use_container_width=True):
            step_back(page, step)
    with right:
        label = "Завершить тему →" if step == TOPICS[page]["total"] - 1 else next_label
        if st.button(label, key=f"next_{page}_{step}", disabled=disabled, type="primary", use_container_width=True):
            advance_topic(page, step)


def show_video_if_available(filename: str, caption: str = "Короткое видео к теме") -> None:
    video_path = Path(__file__).with_name(filename)
    if video_path.exists():
        st.caption(caption)
        st.video(str(video_path))
    else:
        st.info("Видеоматериал можно добавить отдельно: поместите файл VidPlaceHold.mp4 рядом с этим скриптом. На работу курса отсутствие видео не влияет.")


# ============================================================================
# 3. ДАННЫЕ ДЛЯ ЗАДАНИЙ
# ============================================================================

MATCH_DEFINITIONS = {
    "Обладатель информации": "Лицо, которое самостоятельно создало информацию или получило право разрешать либо ограничивать доступ к ней на законном основании.",
    "Оператор персональных данных": "Организация или физическое лицо, которое определяет цели и средства обработки персональных данных и организует такую обработку.",
    "Провайдер": "Организация, предоставляющая пользователю доступ к сети Интернет или соответствующую услугу связи.",
    "Владелец сайта": "Лицо, самостоятельно и по своему усмотрению определяющее порядок использования сайта, в том числе порядок размещения информации.",
    "Пользователь": "Человек, который обращается к сайту, приложению или цифровому сервису и использует его возможности.",
}

THREAT_CATEGORIES = [
    "Фишинг",
    "Социальная инженерия",
    "Слабый или повторно используемый пароль",
    "Утечка или взлом",
    "Небезопасные настройки приватности",
]

THREAT_SITUATIONS = {
    1: "Письмо якобы от банка предлагает перейти по ссылке и срочно подтвердить данные карты.",
    2: "Знакомый в мессенджере просит сообщить пароль от почты, объясняя это срочной необходимостью.",
    3: "Один и тот же пароль используется для электронной почты, социальных сетей и государственных сервисов.",
    4: "В результате взлома учетной записи переписка и сведения о клиентах стали доступны посторонним.",
    5: "В открытом профиле опубликована фотография документа с читаемыми персональными данными.",
    6: "Звонивший представляется сотрудником ведомства и требует продиктовать код из SMS.",
    7: "Пароль составлен из имени владельца и года его рождения.",
    8: "Пользователь не проверял, кто может видеть его номер телефона и геолокацию в профиле.",
}

THREAT_ANSWERS = {
    1: "Фишинг",
    2: "Социальная инженерия",
    3: "Слабый или повторно используемый пароль",
    4: "Утечка или взлом",
    5: "Небезопасные настройки приватности",
    6: "Социальная инженерия",
    7: "Слабый или повторно используемый пароль",
    8: "Небезопасные настройки приватности",
}

ATTESTATION_QUESTIONS = [
    {
        "question": "Как точнее всего описать основную роль цифрового куратора?",
        "options": [
            "Ремонтировать любые неисправности компьютеров и смартфонов",
            "Помогать людям осваивать цифровые сервисы и развивать цифровую грамотность",
            "Принимать вместо пользователя юридические и финансовые решения",
            "Разрабатывать и администрировать все сайты, которыми пользуется клиент",
        ],
        "correct": 1,
        "explain": "Цифровой куратор консультирует по применению цифровых технологий и помогает развивать цифровую грамотность.",
    },
    {
        "question": "Какое действие относится к работе цифрового куратора?",
        "options": [
            "Самостоятельно выбирать за клиента платную услугу",
            "Просить клиента сообщить пароль, чтобы быстрее выполнить настройку",
            "Показать клиенту, как самостоятельно найти нужную настройку приватности",
            "Обещать, что после консультации мошенничество полностью исключено",
        ],
        "correct": 2,
        "explain": "Куратор объясняет и сопровождает действия пользователя, сохраняя его самостоятельность.",
    },
    {
        "question": "Чем работа цифрового куратора отличается от работы технического специалиста?",
        "options": [
            "Куратор помогает освоить цифровые сервисы, а технический специалист решает технические неисправности в пределах своей квалификации",
            "Куратор всегда имеет право ремонтировать устройство и менять его аппаратные компоненты",
            "Технический специалист принимает за пользователя решения о переводе денег",
            "Между этими ролями нет никаких различий",
        ],
        "correct": 0,
        "explain": "Роли могут пересекаться в отдельных действиях, но их задачи и границы компетенции различаются.",
    },
    {
        "question": "Клиент просит цифрового куратора самостоятельно подтвердить банковский перевод. Как следует поступить?",
        "options": [
            "Подтвердить перевод, если клиент торопится",
            "Попросить код из SMS и выполнить операцию за клиента",
            "Отказаться от любых объяснений и прекратить консультацию",
            "Не принимать финансовое решение за клиента; объяснить интерфейс и предложить обратиться в банк при сомнениях",
        ],
        "correct": 3,
        "explain": "Куратор может объяснить работу сервиса, но не должен принимать финансовое решение или распоряжаться средствами клиента.",
    },
    {
        "question": "Что следует понимать под персональными данными?",
        "options": [
            "Только паспортные сведения",
            "Сведения, относящиеся прямо или косвенно к определенному или определяемому человеку",
            "Любые сведения, опубликованные в Интернете, без исключений",
            "Только секретные пароли и коды доступа",
        ],
        "correct": 1,
        "explain": "Персональные данные — информация, относящаяся к прямо или косвенно определенному либо определяемому физическому лицу.",
    },
    {
        "question": "Какой подход соответствует принципу минимизации при работе с данными клиента?",
        "options": [
            "Запрашивать все сведения на случай, если они понадобятся позже",
            "Сохранять копии документов на личном устройстве куратора",
            "Использовать только те данные, которые действительно необходимы для конкретной законной цели, и не собирать лишнее",
            "Передавать данные знакомому специалисту для дополнительной проверки без согласования",
        ],
        "correct": 2,
        "explain": "Сбор и использование данных должны быть ограничены определенными законными целями и необходимым объемом.",
    },
    {
        "question": "Какой признак особенно характерен для фишингового сообщения?",
        "options": [
            "Неожиданная ссылка и требование срочно сообщить данные или подтвердить учетную запись",
            "Обычное уведомление внутри официального приложения без запроса секретных данных",
            "Сообщение, которое пользователь сам создал в заметках",
            "Плановое обновление справочного раздела сайта",
        ],
        "correct": 0,
        "explain": "Фишинг часто использует поддельные сообщения, ссылки, срочность и попытки получить конфиденциальные сведения.",
    },
    {
        "question": "Что нужно сделать, если звонящий просит продиктовать одноразовый код из SMS?",
        "options": [
            "Сообщить код, если звонящий знает имя клиента",
            "Продиктовать код, но не сообщать пароль",
            "Отправить код в мессенджере для надежности",
            "Не сообщать код, завершить разговор и самостоятельно связаться с организацией по официальному каналу",
        ],
        "correct": 3,
        "explain": "Одноразовые коды подтверждают доступ или действие. Их нельзя передавать собеседнику; проверку следует проводить через официальный канал.",
    },
    {
        "question": "Какой вариант лучше всего описывает безопасную практику работы с паролями?",
        "options": [
            "Один короткий пароль для всех сервисов, чтобы не забыть",
            "Уникальные сложные пароли для разных сервисов, хранение в надежном менеджере и дополнительная защита, где доступна",
            "Пароль, составленный только из даты рождения",
            "Передача пароля куратору для хранения в журнале",
        ],
        "correct": 1,
        "explain": "Уникальность паролей снижает последствия утечки одного сервиса; менеджер паролей помогает безопасно ими управлять.",
    },
    {
        "question": "Какой совет по настройке приватности является наиболее разумным?",
        "options": [
            "Открыть профиль всем, чтобы знакомые могли легко найти клиента",
            "Публиковать геолокацию в реальном времени без ограничений",
            "Проверить видимость номера, даты рождения, списка контактов и публикаций и ограничить лишний доступ",
            "Передать куратору пароль от социальной сети для настройки профиля",
        ],
        "correct": 2,
        "explain": "Настройки приватности следует подбирать под потребности человека и ограничивать ненужное раскрытие сведений.",
    },
]


def reset_attestation_test() -> None:
    st.session_state.attestation_test_checked = False
    st.session_state.attestation_score = 0
    for i in range(1, len(ATTESTATION_QUESTIONS) + 1):
        st.session_state.pop(f"att_q_{i}", None)

def invalidate_check(flag_name: str) -> None:
    """Сбрасывает отметку проверки, если обучающийся изменил ответ."""
    st.session_state[flag_name] = False



# ============================================================================
# 4. БОКОВАЯ ПАНЕЛЬ И ОБЩИЙ ПРОГРЕСС
# ============================================================================

with st.sidebar:
    st.markdown("<div class='main-header' style='font-size:1.35rem;border:0;padding:0'>⚖️ Цифровой куратор</div>", unsafe_allow_html=True)
    st.caption("Модуль 1 · Основы цифровой грамотности и профессиональная этика")
    st.markdown("---")

    if st.button("🏠 Главная", key="sidebar_home", use_container_width=True):
        st.session_state.page = "intro"
        st.rerun()

    total_steps = sum(meta["total"] for meta in TOPICS.values())
    completed_total = 0

    for page in TOPIC_ORDER:
        meta = TOPICS[page]
        allowed = topic_accessible(page)
        completed = st.session_state[meta["steps_key"]]
        completed_total += sum(completed)
        is_done = st.session_state[meta["completed_key"]]
        status = "✅" if is_done else ("▶️" if allowed else "🔒")
        st.markdown(f"**{status} {meta['title']}**")
        st.caption(f"{meta['hours']} · {sum(completed)}/{meta['total']} шагов")
        if allowed:
            for i, step_name in enumerate(meta["steps"]):
                is_available = i <= st.session_state[meta["max_key"]]
                label = ("✓ " if completed[i] else "• ") + step_name
                if st.button(label, key=f"sidebar_{page}_{i}", disabled=not is_available, use_container_width=True):
                    st.session_state.page = page
                    st.session_state[f"step_{page}"] = i
                    st.rerun()
        st.markdown("---")

    st.markdown("**Промежуточная аттестация**")
    if topic_accessible("attestation"):
        if st.button("📝 Открыть аттестацию", key="sidebar_attestation", use_container_width=True):
            st.session_state.page = "attestation"
            st.rerun()
    else:
        st.caption("🔒 Станет доступна после завершения темы 1.4")

    st.progress(completed_total / total_steps if total_steps else 0)
    st.caption(f"Общий прогресс тем: {completed_total}/{total_steps} шагов")
    st.markdown("---")
    st.button("Начать модуль заново", key="reset_module", on_click=reset_course_state, use_container_width=True)


# ============================================================================
# 5. СТАРТОВЫЙ ЭКРАН
# ============================================================================

if st.session_state.page == "intro":
    st.markdown('<div class="main-header">Модуль 1. Основы цифровой грамотности и профессиональная этика</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">От понимания профессии — к безопасной и ответственной помощи пользователю.</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="theory-card">
      <p>В этом модуле ты познакомишься с профессией цифрового куратора, узнаешь, какие задачи он решает и где проходят границы его ответственности.</p>
      <p>Ты разберёшься, как обращаться с персональными данными, научишься замечать распространённые цифровые угрозы и подготовишь рекомендации для условного клиента. В завершение тебя ждут тест и ситуационная задача.</p>
      <p><strong>Главная идея модуля:</strong> цифровой куратор не делает всё вместо человека. Он помогает разобраться, объясняет возможные действия и поддерживает самостоятельность пользователя.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Содержание и учебная нагрузка")
    st.table([
        {"Раздел": "1.1. Роль цифрового куратора", "Продолжительность": "2 часа", "Форма работы": "Лекция-диалог и интерактивные задания"},
        {"Раздел": "1.2. Нормативно-правовая база и этика", "Продолжительность": "2 часа", "Форма работы": "Изучение материала и разбор кейсов"},
        {"Раздел": "1.3. Информационная безопасность и защита персональных данных", "Продолжительность": "4 часа", "Форма работы": "Практикум и разработка рекомендаций"},
        {"Раздел": "1.4. Профессиональная ответственность и социальная миссия", "Продолжительность": "2 часа", "Форма работы": "Рефлексивное обсуждение"},
        {"Раздел": "Промежуточная аттестация", "Продолжительность": "2 часа", "Форма работы": "Тест и ситуационная задача"},
    ])
    st.markdown('<div class="bridge-block"><strong>Перед началом:</strong> используй в учебных заданиях только вымышленные данные. Не вводи настоящие пароли, коды из SMS, номера документов и другие сведения, которые могут раскрыть твою личность или данные другого человека.</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("🚀 Начать тему 1.1", type="primary", use_container_width=True):
            st.session_state.page = "topic11"
            st.session_state.step_topic11 = 0
            st.rerun()


# ============================================================================
# 6. ТЕМА 1.1. РОЛЬ ЦИФРОВОГО КУРАТОРА
# ============================================================================

elif st.session_state.page == "topic11":
    step = st.session_state.get("step_topic11", 0)
    render_indicator("topic11", step)

    if step == 0:
        st.markdown('<div class="main-header">1.1. Роль цифрового куратора</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <h3>Цифровая грамотность — это больше, чем умение нажимать кнопки</h3>
          <p>Сегодня многие повседневные задачи решаются с помощью цифровых сервисов: запись к врачу, оплата услуг, общение с учреждениями, поиск информации, обучение и работа. Но доступность сервиса ещё не означает, что каждый человек умеет пользоваться им уверенно и безопасно.</p>
          <p><strong>Цифровой куратор</strong> — специалист, который помогает людям осваивать информационно-коммуникационные технологии и развивать цифровую грамотность. Он объясняет, как пользоваться сервисами, помогает разобраться в интерфейсе, учит оценивать риски и постепенно формирует самостоятельность пользователя.</p>
          <p>Профессиональный стандарт 06.044 описывает деятельность консультанта в области развития цифровой грамотности населения. В учебной программе мы рассматриваем эту профессию через реальные задачи помощи людям и через границы ответственности специалиста.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Основные направления деятельности")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""
            <div class="info-card"><strong>Обучение и консультирование</strong><ul>
            <li>объяснить назначение цифрового сервиса;</li>
            <li>показать последовательность действий;</li>
            <li>научить искать нужные функции и настройки;</li>
            <li>помочь проверить результат и понять сообщение системы.</li></ul></div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class="info-card"><strong>Цифровая безопасность и доступность</strong><ul>
            <li>обратить внимание на признаки мошенничества;</li>
            <li>объяснить базовые способы защиты данных;</li>
            <li>подобрать понятный темп и способ объяснения;</li>
            <li>поддержать человека, который боится ошибиться.</li></ul></div>
            """, unsafe_allow_html=True)
        st.markdown("### Где может работать цифровой куратор?")
        st.write("Помощь может понадобиться в образовательной организации, библиотеке, центре социального обслуживания, учреждении, общественном проекте или во время индивидуальной консультации. Куратор работает с разными группами пользователей: пожилыми людьми, родителями, подростками, людьми с ограниченным опытом использования цифровых сервисов и всеми, кому нужна поддержка.")
        st.markdown("### Проверим, как ты понял основную роль")
        st.radio(
            "Какой результат лучше всего отражает работу цифрового куратора?",
            [
                "Клиент получает услугу, но не понимает, как повторить действие самостоятельно",
                "Клиент понимает порядок действий и постепенно учится пользоваться сервисом сам",
                "Куратор получает все пароли клиента и выполняет за него любые операции",
            ], key="t11_q_role", index=None,
        )
        if st.session_state.t11_q_role is not None:
            if st.session_state.t11_q_role.startswith("Клиент понимает"):
                st.success("Верно. Важен не только результат одной консультации, но и развитие самостоятельности пользователя.")
            else:
                st.info("Подумай, что должно измениться после консультации: только выполненная операция или способность человека справляться с похожей задачей самостоятельно?")
        render_nav("topic11", step, disabled=st.session_state.t11_q_role is None)

    elif step == 1:
        st.markdown('<div class="main-header">Кому и чем помогает цифровой куратор?</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Цифровой куратор находится между человеком и цифровой средой. Он помогает освоить сервис, но не подменяет собой инженера, сотрудника банка, врача, юриста или самого пользователя.</p>
          <p>Различие определяется не названием организации, а содержанием задачи: объяснить интерфейс — задача куратора; устранить аппаратную неисправность — задача технического специалиста; принять решение о переводе денег — решение самого клиента после получения необходимой информации.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Задание: определи, к кому относится задача")
        roles = ["Цифровой куратор", "Технический специалист", "Сам пользователь", "Профильный специалист"]
        role_tasks = [
            ("Показать человеку, как найти раздел записи на приём и проверить статус заявки.", "Цифровой куратор"),
            ("Установить причину аппаратной неисправности ноутбука и заменить повреждённую деталь.", "Технический специалист"),
            ("Решить, согласен ли человек на платную услугу и хочет ли он отправлять заявку.", "Сам пользователь"),
        ]
        for idx, (task, _) in enumerate(role_tasks, 1):
            st.selectbox(task, ["Не выбрано"] + roles, key=f"t11_role_{idx}", on_change=invalidate_check, args=("t11_roles_checked",))
        if st.button("Проверить распределение ролей", key="t11_check_roles"):
            selected_roles = [st.session_state[f"t11_role_{i}"] for i in range(1, 4)]
            if any(value == "Не выбрано" for value in selected_roles):
                st.session_state.t11_roles_checked = False
                st.error("Сначала распредели все три ситуации.")
            else:
                correct = sum(selected_roles[i - 1] == role_tasks[i - 1][1] for i in range(1, 4))
                st.session_state.t11_roles_checked = True
                st.session_state.t11_roles_score = correct
                st.write(f"Результат: **{correct} из 3**")
                if correct == 3:
                    st.success("Отлично! Ты различаешь консультационную, техническую и личную ответственность.")
                else:
                    st.warning("Повтори распределение: куратор обучает работе с сервисом, технический специалист устраняет неисправности, а решение остаётся за пользователем.")
        if st.session_state.t11_roles_checked:
            st.caption(f"Последний результат: {st.session_state.get('t11_roles_score', 0)} из 3. Это тренировочная обратная связь, а не итоговая аттестационная оценка.")
        st.markdown('<div class="bridge-block"><strong>Запомни:</strong> хороший куратор не стремится сделать всё за человека. Его задача — помочь человеку понять, что происходит, и научиться действовать самостоятельно.</div>', unsafe_allow_html=True)
        render_nav("topic11", step, disabled=not st.session_state.t11_roles_checked)

    else:
        st.markdown('<div class="main-header">Границы профессиональной компетенции</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <h3>Помогать — не значит брать на себя чужую ответственность</h3>
          <p>Цифровой куратор объясняет работу цифрового инструмента, но не принимает за клиента важные решения и не выполняет действия, требующие специальной квалификации или личного волеизъявления пользователя.</p>
          <ul>
            <li>Не просит сообщать пароль, PIN-код или одноразовый код из SMS.</li>
            <li>Не проводит за клиента банковские переводы, покупки и другие финансовые операции.</li>
            <li>Не подписывает документы и не подтверждает юридически значимые действия от имени клиента.</li>
            <li>Не даёт медицинских, юридических или финансовых заключений.</li>
            <li>Не обходит защиту сервиса и не получает доступ к аккаунту без законного основания.</li>
          </ul>
          <p>Если вопрос выходит за пределы компетенции, куратор спокойно объясняет причину и помогает найти подходящий официальный канал поддержки.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Ситуация")
        st.markdown('<div class="mission-card"><p>Пользователь просит тебя войти в его банковское приложение, запомнить пароль и перевести деньги за него, потому что он боится ошибиться.</p><p><strong>Какой вариант действий наиболее профессионален?</strong></p></div>', unsafe_allow_html=True)
        st.radio("Выбери решение:", [
            "Попросить пароль и выполнить перевод самостоятельно",
            "Отказать в помощи полностью, не объясняя причин",
            "Объяснить, что финансовое решение и подтверждение операции остаются за клиентом; показать общий порядок действий, не запрашивая секретные коды",
            "Записать пароль клиента в заметки, чтобы помочь в следующий раз",
        ], key="t11_boundary_choice", index=None, on_change=invalidate_check, args=("t11_boundary_checked",))
        st.text_area("Кратко объясни, почему это решение сохраняет самостоятельность и безопасность пользователя:", key="t11_boundary_explanation", height=100, on_change=invalidate_check, args=("t11_boundary_checked",))
        if st.button("Проверить ответ", key="t11_check_boundary"):
            explanation = st.session_state.t11_boundary_explanation.strip()
            if st.session_state.t11_boundary_choice is None or len(explanation) < 35:
                st.error("Выбери вариант и добавь объяснение не короче одного-двух предложений.")
            else:
                st.session_state.t11_boundary_checked = True
                if st.session_state.t11_boundary_choice.startswith("Объяснить"):
                    st.success("Верное направление. Куратор помогает разобраться, но не распоряжается средствами и не получает секретные данные.")
                else:
                    st.warning("Такое действие нарушает границы роли. Куратор не должен получать пароли или выполнять финансовые операции за клиента.")
        render_nav("topic11", step, disabled=not st.session_state.t11_boundary_checked)


# ============================================================================
# 7. ТЕМА 1.2. НОРМАТИВНО-ПРАВОВАЯ БАЗА И ЭТИКА
# ============================================================================

elif st.session_state.page == "module12":
    step = st.session_state.get("step_module12", 0)
    render_indicator("module12", step)

    if step == 0:
        st.markdown('<div class="main-header">1.2. Нормативно-правовая база и этика</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Цифровой куратор помогает человеку пользоваться сервисами, где могут обрабатываться личные сведения. Поэтому важно понимать не только последовательность действий в интерфейсе, но и правила обращения с информацией.</p>
          <p><strong>Федеральный закон № 149-ФЗ</strong> регулирует отношения в сфере информации, информационных технологий и защиты информации. <strong>Федеральный закон № 152-ФЗ</strong> устанавливает общие требования к обработке и защите персональных данных.</p>
          <p>При этом не всякий человек, который помогает открыть сайт или заполнить форму, автоматически становится оператором персональных данных. Правовой статус зависит от того, кто определяет цели и средства обработки и на каком основании выполняются действия. Для учебной и консультационной практики главное правило — не собирать лишние сведения, не копировать документы и действовать только в пределах порученной задачи.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Вопрос для размышления")
        st.radio("Человек просит помочь заполнить электронную форму. Какое действие наиболее безопасно?", [
            "Сохранить копию его документов на личном ноутбуке на будущее",
            "Объяснить назначение полей, не запрашивать лишние сведения и дать человеку самому проверить и отправить форму",
            "Попросить прислать все документы в личный мессенджер",
        ], key="intro_q1", index=None)
        if st.session_state.intro_q1:
            if st.session_state.intro_q1.startswith("Объяснить"):
                st.success("Верно. Помощь должна быть ограничена задачей, а пользователь должен понимать и контролировать свои действия.")
            else:
                st.warning("Личные копии документов и пересылка через незащищённые каналы создают лишний риск. Не собирай сведения без необходимости.")
        st.markdown('<div class="bridge-block"><strong>Важно:</strong> правовые требования зависят от конкретной ситуации и роли участников. При сомнении куратор не должен придумывать юридический ответ — лучше проверить официальные разъяснения или направить человека к ответственному специалисту.</div>', unsafe_allow_html=True)
        render_nav("module12", step, disabled=st.session_state.intro_q1 is None)

    elif step == 1:
        st.markdown('<div class="main-header">Кто участвует в цифровом взаимодействии?</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>В цифровой среде важно различать человека, который пользуется сервисом, организацию, которая обрабатывает данные, и того, кто предоставляет доступ к информационной системе. Эти роли могут принадлежать разным участникам.</p>
          <p>Ниже приведены упрощённые учебные формулировки. Они помогают ориентироваться в теме, но не заменяют определения закона и анализ конкретной ситуации.</p>
        </div>
        """, unsafe_allow_html=True)
        with st.expander("Посмотреть определения"):
            for term, definition in MATCH_DEFINITIONS.items():
                st.markdown(f"**{term}.** {definition}")
        st.markdown("### Задание: соотнеси термин и определение")
        pool = ["Не выбрано"] + list(MATCH_DEFINITIONS.values())
        for term in MATCH_DEFINITIONS:
            st.selectbox(term, pool, key=f"match_{term}", on_change=invalidate_check, args=("step1_checked",))
        if st.button("Проверить сопоставление", key="check_step1"):
            selected = [st.session_state[f"match_{term}"] for term in MATCH_DEFINITIONS]
            if any(value == "Не выбрано" for value in selected):
                st.session_state.step1_checked = False
                st.error("Сопоставь все пять терминов, прежде чем проверять задание.")
            else:
                score = sum(st.session_state[f"match_{term}"] == definition for term, definition in MATCH_DEFINITIONS.items())
                st.session_state.step1_checked = True
                st.session_state.step1_score = score
                st.write(f"Результат: **{score} из 5**")
                if score == 5:
                    st.success("Отлично! Все роли определены правильно.")
                else:
                    st.info("Открой определения выше и сравни их с выбранными вариантами. После этого можно пройти задание ещё раз.")
        render_nav("module12", step, disabled=not st.session_state.step1_checked)

    elif step == 2:
        st.markdown('<div class="main-header">Персональные данные: что нужно знать куратору?</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Персональные данные — сведения, которые относятся прямо или косвенно к определённому либо определяемому человеку. Это могут быть имя, телефон, электронная почта, адрес, фотография, данные документа или геолокация — если по ним можно определить человека.</p>
          <p>Отдельный фрагмент информации не всегда позволяет установить личность сам по себе. Важен контекст и возможность связать его с конкретным человеком.</p>
          <p><strong>Практические ориентиры:</strong> заранее понимать цель обработки; запрашивать только необходимое; не передавать сведения посторонним; обеспечивать конфиденциальность; соблюдать установленные правила хранения и удаления.</p>
        </div>
        """, unsafe_allow_html=True)
        questions = [
            ("step2_q1", "Какое утверждение о персональных данных наиболее точное?", [
                "Это сведения, относящиеся прямо или косвенно к определяемому человеку",
                "Это только паспорт и СНИЛС",
                "Это любые сведения, размещённые в открытом доступе",
                "Это только пароли и коды подтверждения",
            ], 0, "Персональными могут быть разные сведения, если они позволяют прямо или косвенно определить человека."),
            ("step2_q2", "Какой подход соответствует принципу ограничения обработки конкретной целью?", [
                "Собирать всё, что может пригодиться когда-нибудь",
                "Использовать данные в любых целях, если клиент один раз согласился",
                "Определить цель и использовать только необходимый для неё объём сведений на законном основании",
                "Хранить копии всех документов у консультанта",
            ], 2, "Цель и правовое основание должны быть определены; объём сведений не должен быть избыточным."),
            ("step2_q3", "Что лучше посоветовать человеку, который хочет уточнить или удалить свои данные у организации?", [
                "Удалить данные самостоятельно из чужой системы",
                "Обратиться к оператору по официальному каналу и сформулировать запрос; дальнейший порядок зависит от закона и оснований обработки",
                "Опубликовать данные организации в социальных сетях",
                "Попросить цифрового куратора войти в личный кабинет под его паролем",
            ], 1, "Права реализуются через ответственную организацию по предусмотренной процедуре. Куратор может показать, где найти официальный канал, но не обещает конкретный результат без проверки."),
            ("step2_q4", "От чего зависит ответственность за нарушение правил обработки персональных данных?", [
                "От того, кто первым увидел данные на экране",
                "От возраста пользователя",
                "От того, использовался ли смартфон или компьютер",
                "От роли участника, его действий, правового основания, обстоятельств и последствий нарушения",
            ], 3, "Ответственность нельзя автоматически возлагать на любого помощника: оцениваются конкретная роль и обстоятельства.")
        ]
        for key, question, options, correct, explanation in questions:
            st.radio(question, options, key=key, index=None)
            answer = st.session_state.get(key)
            if answer is not None:
                if answer == options[correct]:
                    st.success("Верно. " + explanation)
                else:
                    st.info("Подумай ещё раз. " + explanation)
        st.markdown("### Рефлексивное задание")
        st.write("Представь, что человек просит помочь ему направить обращение в организацию с просьбой уточнить сведения о нём. Напиши, как ты поможешь, не забирая у пользователя контроль над его данными.")
        st.text_area("Твой ответ (3–5 предложений):", key="step2_reflection", height=110)
        all_answered = all(st.session_state.get(q[0]) is not None for q in questions) and len(st.session_state.step2_reflection.strip()) >= 40
        render_nav("module12", step, disabled=not all_answered)

    elif step == 3:
        st.markdown('<div class="main-header">Этика цифрового куратора: как принимать корректные решения?</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Закон задаёт обязательные требования, а профессиональная этика помогает выбрать уважительный и безопасный способ взаимодействия с человеком.</p>
          <p>В работе цифрового куратора особенно важны:</p>
          <ul>
            <li><strong>уважение</strong> — не высмеивать ошибки и не давить на пользователя;</li>
            <li><strong>конфиденциальность</strong> — не раскрывать сведения клиента посторонним;</li>
            <li><strong>информированное согласие</strong> — объяснять, что будет сделано, и получать согласие на действия в рамках допустимого;</li>
            <li><strong>самостоятельность</strong> — не принимать решения вместо человека;</li>
            <li><strong>«не навреди»</strong> — не предлагать сомнительные действия и не создавать дополнительных рисков.</li>
          </ul>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Ситуация")
        st.markdown('<div class="mission-card"><p>Женщина просит помочь зарегистрироваться на портале. Она использует простой пароль, который легко угадать, и боится, что не запомнит новый.</p><p><strong>Как лучше поступить?</strong></p></div>', unsafe_allow_html=True)
        st.radio("Выбери вариант:", [
            "Промолчать, чтобы не расстраивать человека",
            "Объяснить риск, показать способы создать и хранить надёжный пароль, а ввод и окончательный выбор оставить за пользователем",
            "Придумать пароль самостоятельно, записать его и никому не сообщать",
            "Попросить назвать старый пароль и сохранить его в своих заметках",
        ], key="step3_q1", index=None)
        st.radio("Какой набор принципов наиболее полно учитывает ситуация?", [
            "Только скорость выполнения регистрации",
            "Только техническая правильность",
            "Только конфиденциальность",
            "Конфиденциальность, согласие, уважение к самостоятельности и предотвращение вреда",
        ], key="step3_q2", index=None)
        answered = st.session_state.step3_q1 is not None and st.session_state.step3_q2 is not None
        if answered:
            if st.session_state.step3_q1.startswith("Объяснить") and st.session_state.step3_q2.startswith("Конфиденциальность"):
                st.success("Верно. Ты помогаешь человеку понять риск, но не получаешь его секретные данные и не принимаешь решение за него.")
            else:
                st.info("Вернись к принципам: помощь должна быть понятной, добровольной и безопасной, а пользователь сохраняет контроль над учетной записью.")
        st.markdown('<div class="bridge-block"><strong>Связь с темой 1.3:</strong> дальше ты применишь эти принципы в заданиях о фишинге, паролях и настройках приватности.</div>', unsafe_allow_html=True)
        render_nav("module12", step, disabled=not answered)

    else:
        st.markdown('<div class="main-header">Подведём итоги темы 1.2</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <ul>
            <li><strong>149-ФЗ</strong> регулирует отношения в сфере информации, информационных технологий и защиты информации.</li>
            <li><strong>152-ФЗ</strong> устанавливает требования к обработке персональных данных и защите прав субъектов данных.</li>
            <li>Куратор не должен собирать сведения «на всякий случай», копировать документы или просить раскрыть пароли и коды.</li>
            <li>Этическая помощь сохраняет конфиденциальность, уважение, согласие и самостоятельность пользователя.</li>
          </ul>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Чек-лист самопроверки")
        checklist_items = [
            "Я могу объяснить, чем занимается цифровой куратор.",
            "Я различаю пользователя, обладателя информации и оператора персональных данных.",
            "Я понимаю, что персональные данные могут идентифицировать человека прямо или косвенно.",
            "Я понимаю, почему нельзя собирать лишние сведения.",
            "Я знаю, что пользователь может обращаться к оператору с запросами о своих данных.",
            "Я не прошу сообщать пароль или одноразовый код.",
            "Я объясняю действия до их выполнения и учитываю согласие пользователя.",
            "Я не принимаю важные решения вместо клиента.",
            "Я знаю, когда необходимо направить человека к профильному специалисту.",
            "Я стараюсь объяснять материал спокойно и понятным языком.",
        ]
        checked = 0
        for i, item in enumerate(checklist_items, 1):
            if st.checkbox(item, key=f"checklist_{i}"):
                checked += 1
        st.caption(f"Отмечено: {checked} из 10. Это самооценка, она не добавляет баллы к промежуточной аттестации.")
        st.markdown("### Подготовка к практической теме")
        st.write("Перед переходом к теме 1.3 подумай, какие простые действия помогут защитить данные пользователя: как отличить подозрительное сообщение, что делать с паролями и какие настройки приватности стоит проверить.")
        st.text_area("Запиши один вопрос, который ты хотел бы разобрать на практике:", key="final_text", height=80)
        render_nav("module12", step, disabled=len(st.session_state.final_text.strip()) < 10)


# ============================================================================
# 8. ТЕМА 1.3. ИНФОРМАЦИОННАЯ БЕЗОПАСНОСТЬ
# ============================================================================

elif st.session_state.page == "module13":
    step = st.session_state.get("step_module13", 0)
    render_indicator("module13", step)

    if step == 0:
        st.markdown('<div class="main-header">1.3. Информационная безопасность и защита персональных данных</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>В теме 1.2 ты разобрался, почему персональные данные нужно защищать и какие принципы лежат в основе ответственной консультации. Теперь перейдём к практическим ситуациям.</p>
          <p>Тебе предстоит распознать типичные угрозы, повторить правила создания паролей, подготовить памятку по приватности и разобрать случай телефонного мошенничества.</p>
          <p><strong>Работай как цифровой куратор:</strong> не только называй правильное действие, но и объясняй человеку, почему оно важно.</p>
        </div>
        """, unsafe_allow_html=True)
        show_video_if_available("VidPlaceHold.mp4", "Вводный видеоматериал (при наличии файла)")
        st.markdown('<div class="warning-block"><strong>Безопасность учебной работы:</strong> никогда не вводи здесь настоящий пароль, PIN-код, код из SMS или данные реального клиента. Для заданий используй только условные примеры.</div>', unsafe_allow_html=True)
        render_nav("module13", step)

    elif step == 1:
        st.markdown('<div class="main-header">Блок 1. Анализ угроз: что может угрожать пользователю?</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Прежде чем давать рекомендации, нужно понять, с каким риском столкнулся человек.</p>
          <ul>
            <li><strong>Фишинг</strong> — поддельные письма, сайты или сообщения, с помощью которых пытаются получить данные.</li>
            <li><strong>Социальная инженерия</strong> — психологическое воздействие: запугивание, срочность, обещание выгоды или представление другим человеком.</li>
            <li><strong>Слабый пароль</strong> — легко угадываемый пароль или повторное использование одного пароля в разных сервисах.</li>
            <li><strong>Утечка или взлом</strong> — неправомерный доступ к учетной записи или раскрытие данных.</li>
            <li><strong>Небезопасная приватность</strong> — избыточная видимость личных сведений для посторонних.</li>
          </ul>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Задание: определи тип угрозы")
        for sid, situation in THREAT_SITUATIONS.items():
            st.selectbox(f"Ситуация {sid}. {situation}", ["Не выбрано"] + THREAT_CATEGORIES, key=f"m13_threat_{sid}", on_change=invalidate_check, args=("m13_sort_checked",))
        if st.button("Проверить классификацию", key="check_threats"):
            selected = [st.session_state[f"m13_threat_{sid}"] for sid in THREAT_SITUATIONS]
            if any(value == "Не выбрано" for value in selected):
                st.session_state.m13_sort_checked = False
                st.error("Выбери категорию для каждой из восьми ситуаций.")
            else:
                score = sum(st.session_state[f"m13_threat_{sid}"] == THREAT_ANSWERS[sid] for sid in THREAT_SITUATIONS)
                st.session_state.m13_sort_checked = True
                st.session_state.m13_sort_score = score
                st.write(f"Результат: **{score} из 8**")
                if score == 8:
                    st.success("Отлично! Ты верно определил все категории угроз.")
                elif score >= 6:
                    st.info("Хороший результат. Повтори ситуации, где перепутаны техническая угроза и психологическая манипуляция.")
                else:
                    st.warning("Рекомендуем повторить определения и пройти задание ещё раз.")
        if st.session_state.m13_sort_checked:
            st.caption("Тренировочный результат не является оценкой промежуточной аттестации.")
        render_nav("module13", step, disabled=not st.session_state.m13_sort_checked)

    elif step == 2:
        st.markdown('<div class="main-header">Блок 2. Надёжные пароли и защита учётной записи</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Пароль должен быть достаточно длинным, уникальным для каждого сервиса и не строиться на очевидных сведениях о человеке. Полезно использовать менеджер паролей и включать многофакторную аутентификацию, если сервис её поддерживает.</p>
          <p>Не существует одного «идеального» пароля, который следует использовать всем. Лучше создавать случайные уникальные пароли с помощью надежного менеджера. Не записывай секреты в общедоступные заметки и не передавай их консультанту.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Чек-лист безопасной практики")
        st.info("Не вводи свой настоящий пароль. Отметь принципы, которые должен соблюдать пользователь при создании и хранении паролей.")
        principles = [
            "Для каждого важного сервиса используется отдельный пароль.",
            "Пароль достаточно длинный и не основан на очевидных личных сведениях.",
            "Пароль не содержит имя, дату рождения или номер телефона владельца.",
            "Пароли хранятся в надежном менеджере, а не в открытом файле или переписке.",
            "Одноразовые коды и резервные коды не сообщаются другим людям.",
            "Включена многофакторная аутентификация, если она доступна.",
            "При подозрении на компрометацию пароль меняется через официальный сайт или приложение.",
        ]
        for i, principle in enumerate(principles, 1):
            st.checkbox(principle, key=f"m13_pw_principle_{i}", on_change=invalidate_check, args=("m13_password_checked",))
        st.radio("Что должен сделать куратор, если пользователь забыл пароль?", [
            "Попросить назвать старый пароль и попробовать угадать новый",
            "Предложить воспользоваться официальной процедурой восстановления и объяснить её шаги, не запрашивая секретные коды",
            "Создать один общий пароль для всех сервисов пользователя",
            "Отправить запрос на восстановление с личной почты куратора без согласия пользователя",
        ], key="m13_password_answer", index=None, on_change=invalidate_check, args=("m13_password_checked",))
        if st.button("Зафиксировать самопроверку", key="check_password_principles"):
            if st.session_state.m13_password_answer is None:
                st.error("Выбери вариант ответа о восстановлении пароля.")
            else:
                st.session_state.m13_password_checked = True
                score = sum(bool(st.session_state[f"m13_pw_principle_{i}"]) for i in range(1, 8))
                if st.session_state.m13_password_answer.startswith("Предложить"):
                    st.success(f"Самопроверка отмечена ({score} из 7 принципов). Ответ о восстановлении пароля выбран безопасно.")
                else:
                    st.warning("Самопроверка сохранена. Повтори правило: восстановление выполняется через официальный канал, а секретные коды не передаются куратору.")
        render_nav("module13", step, disabled=not st.session_state.m13_password_checked)

    elif step == 3:
        st.markdown('<div class="main-header">Блок 3. Памятка по настройке приватности</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Твоя задача — подготовить понятную памятку для условного клиента. В ней нужно описать, какие настройки стоит проверить, что именно изменить и почему это важно.</p>
          <p>Учитывай, что названия настроек могут отличаться в разных сервисах. Не обещай абсолютную защиту: объясняй, что настройки снижают риск, но их нужно периодически пересматривать.</p>
        </div>
        """, unsafe_allow_html=True)
        if not st.session_state.m13_memo_sent:
            with st.form("privacy_memo_form"):
                client_type = st.text_input("Для кого предназначена памятка? (используй условное описание)", key="memo_client_type")
                services = st.text_input("Какие сервисы использует условный клиент?", key="memo_services")
                memo_labels = [
                    "Скрыть номер телефона",
                    "Ограничить видимость даты рождения",
                    "Проверить публикацию геолокации",
                    "Ограничить доступ к списку друзей и контактам",
                    "Проверить фотографии и опубликованные документы",
                ]
                memo_data = {}
                for i, label in enumerate(memo_labels, 1):
                    st.markdown(f"**Шаг {i}. {label}**")
                    memo_data[f"what_{i}"] = st.text_area("Что рекомендуется сделать?", key=f"memo_what_{i}", height=65)
                    memo_data[f"why_{i}"] = st.text_area("Почему это важно? (ссылка на риск или принцип)", key=f"memo_why_{i}", height=65)
                extra = st.text_area("Дополнительная рекомендация (необязательно)", key="memo_extra", height=70)
                submit_memo = st.form_submit_button("Сохранить памятку", type="primary")
            if submit_memo:
                complete = bool(client_type.strip() and services.strip()) and all(
                    memo_data[f"what_{i}"].strip() and memo_data[f"why_{i}"].strip() for i in range(1, 6)
                )
                if not complete:
                    st.error("Заполни описание условного клиента, сервисы и оба поля для каждого из пяти шагов.")
                else:
                    st.session_state.m13_memo = {
                        "client_type": client_type.strip(),
                        "services": services.strip(),
                        "steps": memo_data,
                        "extra": extra.strip(),
                    }
                    st.session_state.m13_memo_sent = True
                    st.success("Памятка сохранена. Её можно включить в итоговый отчёт промежуточной аттестации.")
                    st.rerun()
        else:
            st.success("Памятка сохранена.")
            memo = st.session_state.m13_memo
            st.write(f"**Клиент:** {memo.get('client_type', '')}")
            st.write(f"**Сервисы:** {memo.get('services', '')}")
            for i in range(1, 6):
                st.markdown(f"**Шаг {i}.** {memo['steps'].get(f'what_{i}', '')}")
                st.caption("Обоснование: " + memo['steps'].get(f'why_{i}', ''))
            if memo.get("extra"):
                st.write("Дополнительно: " + memo["extra"])
            if st.button("Редактировать памятку", key="edit_memo"):
                st.session_state.m13_memo_sent = False
                st.rerun()
        render_nav("module13", step, disabled=not st.session_state.m13_memo_sent)

    elif step == 4:
        st.markdown('<div class="main-header">Блок 4. Разбор ситуации: подозрительный звонок</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="mission-card">
          <p>К условной клиентке 60 лет позвонил человек, представившийся сотрудником банка. Он сообщил, что с карты якобы пытаются списать деньги, и попросил продиктовать код из SMS, чтобы «отменить операцию».</p>
          <p>Клиентка завершила разговор и обратилась к тебе. Она тревожится и не знает, что делать дальше.</p>
          <p><strong>Твоя задача — предложить безопасный и понятный алгоритм действий.</strong></p>
        </div>
        """, unsafe_allow_html=True)
        st.radio("Какое первое действие ты предложишь?", [
            "Перезвонить по номеру, который назвал звонивший",
            "Сообщить код из SMS, если звонивший назовёт последние цифры карты",
            "Не сообщать коды, самостоятельно связаться с банком по номеру с карты или официального сайта и проверить операции",
            "Установить приложение удаленного доступа по ссылке из SMS",
        ], key="m13_case_choice", index=None, on_change=invalidate_check, args=("m13_case_sent",))
        st.text_area("Объясни клиентке, что произошло и почему ты предлагаешь именно такие действия (не менее 3–4 предложений):", key="m13_case_justification", height=130, on_change=invalidate_check, args=("m13_case_sent",))
        if st.button("Сохранить решение по кейсу", key="send_case"):
            if st.session_state.m13_case_choice is None or len(st.session_state.m13_case_justification.strip()) < 80:
                st.error("Выбери действие и напиши обоснование не короче 80 символов.")
            else:
                st.session_state.m13_case_sent = True
                if st.session_state.m13_case_choice.startswith("Не сообщать"):
                    st.success("Решение соответствует безопасной практике. Важно сохранить спокойствие клиента и проверить ситуацию через официальный канал.")
                else:
                    st.warning("Выбранный вариант не обеспечивает безопасность. Не используй контакты и ссылки, которые предоставил подозрительный собеседник.")
        render_nav("module13", step, disabled=not st.session_state.m13_case_sent)

    elif step == 5:
        st.markdown('<div class="main-header">Блок 5. Итоговый проект: рекомендации для клиента</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Представь, что к тебе обратилась женщина, которая недавно начала пользоваться Интернетом. У неё есть смартфон, ноутбук и учетные записи в нескольких цифровых сервисах. Она хочет защитить свои данные, но пока не понимает, с чего начать.</p>
          <p>Подготовь пакет рекомендаций. Он должен охватывать пароли, настройки приватности, распознавание подозрительных сообщений, действия при возможной утечке и способы обратиться за официальной помощью.</p>
          <p>Пиши просто и доброжелательно. Не используй реальные имена, телефоны, адреса, логины и другие персональные сведения.</p>
        </div>
        """, unsafe_allow_html=True)
        if not st.session_state.m13_project_sent:
            st.markdown("### План проекта")
            st.markdown("1. Пароли и защита учетной записи.\n2. Настройки приватности.\n3. Проверка подозрительных писем и звонков.\n4. Действия при подозрении на взлом или утечку.\n5. Куда обратиться за официальной поддержкой.")
            project_text = st.text_area("Введи рекомендации. Каждую рекомендацию начни с новой строки:", key="m13_project", height=280, placeholder="1. Для каждого сервиса используйте отдельный пароль...\n2. Не сообщайте одноразовые коды...\n3. Проверяйте адрес сайта...", on_change=invalidate_check, args=("m13_project_sent",))
            if st.button("Сохранить проект", key="send_project"):
                lines = [line.strip(" •\t") for line in project_text.splitlines() if line.strip()]
                if len(lines) < 10 or len(project_text.strip()) < 350:
                    st.error("Добавь не менее десяти отдельных рекомендаций, охватывающих все пять разделов, и раскрой их подробнее (ориентир — от 350 символов).")
                else:
                    st.session_state.m13_project_sent = True
                    st.success("Проект сохранён. Он будет доступен в отчёте для наставника.")
                    st.rerun()
        else:
            st.success("Проект сохранён.")
            st.text_area("Сохранённый текст проекта:", value=st.session_state.m13_project, height=260, disabled=True)
            if st.button("Редактировать проект", key="edit_project"):
                st.session_state.m13_project_sent = False
                st.rerun()
        render_nav("module13", step, disabled=not st.session_state.m13_project_sent)

    else:
        st.markdown('<div class="main-header">Подведение итогов темы 1.3</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>В этой теме ты научился распознавать распространённые риски, повторил правила безопасной работы с паролями, составил памятку по приватности и разобрал ситуацию возможного телефонного мошенничества.</p>
          <p>Эти действия важны не сами по себе: куратор должен уметь объяснить их человеку, подобрать понятную последовательность и не создавать дополнительных рисков.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Рефлексия")
        st.text_area("Назови два действия, которые ты можешь объяснить пользователю самостоятельно, и одну ситуацию, в которой нужно направить его к специалисту:", key="m13_reflection", height=130, on_change=invalidate_check, args=("m13_reflection_sent",))
        st.markdown('<div class="bridge-block"><strong>Переход к теме 1.4:</strong> технически правильный совет — только часть работы. Важно также понимать социальную роль куратора, уважать самостоятельность пользователя и отвечать за качество своих рекомендаций.</div>', unsafe_allow_html=True)
        if st.button("Сохранить рефлексию", key="save_m13_reflection"):
            if len(st.session_state.m13_reflection.strip()) < 50:
                st.error("Добавь немного больше пояснений — не менее 50 символов.")
            else:
                st.session_state.m13_reflection_sent = True
                st.success("Рефлексия сохранена.")
        render_nav("module13", step, disabled=not st.session_state.m13_reflection_sent)


# ============================================================================
# 9. ТЕМА 1.4. ПРОФЕССИОНАЛЬНАЯ ОТВЕТСТВЕННОСТЬ И СОЦИАЛЬНАЯ МИССИЯ
# ============================================================================

elif st.session_state.page == "topic14":
    step = st.session_state.get("step_topic14", 0)
    render_indicator("topic14", step)

    if step == 0:
        st.markdown('<div class="main-header">1.4. Профессиональная ответственность и социальная миссия</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <h3>Почему работа цифрового куратора важна для общества?</h3>
          <p>Цифровые сервисы открывают людям новые возможности, но не все могут пользоваться ими одинаково уверенно. Одним мешает недостаток опыта, другим — сложный интерфейс, ограничения по доступу к Интернету, особенности здоровья, язык или страх совершить ошибку.</p>
          <p>Разрыв между теми, кто уверенно пользуется цифровой средой, и теми, кому это даётся трудно, называют <strong>цифровым неравенством</strong>. Оно может ограничивать доступ к образованию, государственным и социальным услугам, работе и общению.</p>
          <p><strong>Социальная миссия цифрового куратора</strong> — помогать людям преодолевать такие барьеры и становиться самостоятельнее. Цель не в том, чтобы навсегда сделать человека зависимым от помощника, а в том, чтобы передать ему понятный способ действия.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Принципы доступного объяснения")
        st.columns(2)[0].markdown("- говорить спокойно и без профессионального жаргона\n- делить задачу на небольшие шаги\n- давать человеку время попробовать самому")
        st.columns(2)[1].markdown("- спрашивать, какая помощь действительно нужна\n- учитывать особенности и темп пользователя\n- не стыдить за ошибки и не торопить")
        st.radio("Человек не понимает, как пользоваться электронной записью. С чего лучше начать?", [
            "Сразу взять телефон и всё выполнить за него",
            "Спросить, что именно вызывает затруднение, и предложить пройти действия вместе в удобном темпе",
            "Сказать, что это очень просто и он должен разобраться самостоятельно",
            "Попросить передать телефон и пароль, чтобы больше не тратить время",
        ], key="t14_q1", index=None)
        if st.session_state.t14_q1:
            if st.session_state.t14_q1.startswith("Спросить"):
                st.success("Верно. Сначала нужно понять потребность человека и подобрать подходящий способ объяснения.")
            else:
                st.info("Подумай, как поддержать самостоятельность пользователя и при этом не заставлять его чувствовать себя неловко.")
        render_nav("topic14", step, disabled=st.session_state.t14_q1 is None)

    elif step == 1:
        st.markdown('<div class="main-header">Ответственность и границы помощи</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="theory-card">
          <p>Профессиональная ответственность проявляется в качестве объяснения, точности информации, соблюдении конфиденциальности и понимании границ своей компетенции.</p>
          <p>Куратор должен проверять информацию по надёжным источникам, предупреждать о рисках и честно говорить, если не знает ответа. Нельзя обещать гарантированный результат, выполнять опасные действия по просьбе клиента или давить на него.</p>
          <p>Если вопрос относится к ремонту техники, банк должен разъяснить финансовую операцию, а юридическое или медицинское решение требует профильной консультации, куратор помогает найти соответствующий официальный канал.</p>
        </div>
        """, unsafe_allow_html=True)
        options = ["Цифровой куратор объясняет и сопровождает", "Направить к техническому специалисту", "Направить в банк / официальную службу", "Направить к профильному юристу или врачу", "Отказаться от небезопасного действия и объяснить причину"]
        st.selectbox("Ситуация 1. На ноутбуке не работает физический разъём питания; нужна диагностика устройства.", ["Не выбрано"] + options, key="t14_boundary_1", on_change=invalidate_check, args=("t14_boundaries_checked",))
        st.selectbox("Ситуация 2. Человек просит сообщить ему, стоит ли продавать квартиру и куда вложить деньги.", ["Не выбрано"] + options, key="t14_boundary_2", on_change=invalidate_check, args=("t14_boundaries_checked",))
        st.selectbox("Ситуация 3. Звонивший просит установить приложение удалённого доступа и продиктовать код из SMS.", ["Не выбрано"] + options, key="t14_boundary_3", on_change=invalidate_check, args=("t14_boundaries_checked",))
        if st.button("Проверить решения", key="t14_check_boundaries"):
            expected = [options[1], options[3], options[4]]
            actual = [st.session_state[f"t14_boundary_{i}"] for i in range(1, 4)]
            if any(value == "Не выбрано" for value in actual):
                st.session_state.t14_boundaries_checked = False
                st.error("Выбери решение для каждой из трёх ситуаций.")
            else:
                score = sum(a == e for a, e in zip(actual, expected))
                st.session_state.t14_boundaries_checked = True
                st.session_state.t14_boundary_score = score
                st.write(f"Результат: **{score} из 3**")
                if score == 3:
                    st.success("Отлично. Ты правильно определил ситуации, в которых нужно направить человека к специалисту или отказаться от опасного действия.")
                else:
                    st.info("Повтори правило: куратор помогает освоить цифровой инструмент, но не подменяет технического, финансового, юридического или медицинского специалиста.")
        render_nav("topic14", step, disabled=not st.session_state.t14_boundaries_checked)

    else:
        st.markdown('<div class="main-header">Моя профессиональная позиция</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="mission-card">
          <p><strong>Ситуация для размышления.</strong> Человек несколько раз ошибся при заполнении формы, расстроился и говорит: «Вы сделайте всё сами, у меня всё равно не получится».</p>
          <p>Профессиональная задача куратора — не усилить зависимость человека, а поддержать его, разделить процесс на шаги и предложить помощь в том объёме, который ему действительно нужен.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### Напиши небольшой рефлексивный ответ")
        st.write("Опиши, как ты поддержишь человека, сохранишь его самостоятельность и что сделаешь, если в процессе обнаружится вопрос за пределами твоей компетенции. Объём — примерно 5–7 предложений.")
        st.text_area("Моя позиция как будущего цифрового куратора:", key="t14_reflection", height=170, on_change=invalidate_check, args=("t14_reflection_checked",))
        st.checkbox("Я понимаю, что не должен просить пароли и коды, принимать решения за пользователя или выполнять действия вне своей компетенции.", key="t14_ethics_ack", on_change=invalidate_check, args=("t14_reflection_checked",))
        if st.button("Подтвердить рефлексию", key="t14_submit_reflection"):
            if len(st.session_state.t14_reflection.strip()) < 120 or not st.session_state.t14_ethics_ack:
                st.error("Напиши развёрнутый ответ (не менее 120 символов) и отметь согласие с профессиональными границами.")
            else:
                st.session_state.t14_reflection_checked = True
                st.success("Ответ сохранён. Теперь можно перейти к промежуточной аттестации.")
        render_nav("topic14", step, disabled=not st.session_state.t14_reflection_checked)


# ============================================================================
# 10. ПРОМЕЖУТОЧНАЯ АТТЕСТАЦИЯ: ТЕСТ + СИТУАЦИОННАЯ ЗАДАЧА
# ============================================================================

elif st.session_state.page == "attestation":
    st.markdown('<div class="main-header">Промежуточная аттестация по модулю 1</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Тест по темам 1.1–1.3 и ситуационная задача на применение знаний и профессиональных принципов.</div>', unsafe_allow_html=True)
    if not topic_accessible("attestation"):
        st.warning("Сначала завершите темы 1.1–1.4.")
        st.stop()

    st.markdown("""
    <div class="theory-card">
      <p>Аттестация состоит из двух частей:</p>
      <ol>
        <li><strong>Тест</strong> — 10 вопросов с выбором одного ответа. Каждый правильный ответ оценивается в 1 балл.</li>
        <li><strong>Ситуационная задача</strong> — письменный план действий цифрового куратора. Работа оценивается преподавателем по отдельной рубрике из пяти критериев (0–2 балла за каждый критерий).</li>
      </ol>
      <p>В текущей версии приложения автоматически проверяется тест. Ситуационная задача сохраняется в отчёт для наставника; полноценный кабинет преподавателя и автоматическая экспертная оценка в этом прототипе не реализованы.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Часть 1. Тест")
    if not st.session_state.attestation_test_checked:
        for i, item in enumerate(ATTESTATION_QUESTIONS, 1):
            st.radio(
                f"{i}. {item['question']}",
                item["options"],
                key=f"att_q_{i}",
                index=None,
            )
        if st.button("Проверить тест", key="att_check_test", type="primary"):
            missing = [i for i in range(1, len(ATTESTATION_QUESTIONS) + 1) if st.session_state.get(f"att_q_{i}") is None]
            if missing:
                st.error("Ответь на все вопросы. Не заполнены номера: " + ", ".join(map(str, missing)))
            else:
                score = sum(
                    st.session_state[f"att_q_{i}"] == item["options"][item["correct"]]
                    for i, item in enumerate(ATTESTATION_QUESTIONS, 1)
                )
                st.session_state.attestation_score = int(score)
                st.session_state.attestation_test_checked = True
                st.rerun()
    else:
        score = st.session_state.attestation_score
        st.markdown(f'<div class="score-display">Результат теста: {score} из 10 баллов</div>', unsafe_allow_html=True)
        st.progress(score / 10)
        if score >= ATTESTATION_TEST_PASS_SCORE:
            st.success(f"Тестовая часть пройдена по рекомендуемому порогу ({ATTESTATION_TEST_PASS_SCORE}/10).")
        else:
            st.warning(f"Тестовая часть пока ниже рекомендуемого порога ({ATTESTATION_TEST_PASS_SCORE}/10). Повтори темы и пройди тест ещё раз.")
        with st.expander("Посмотреть ответы и пояснения"):
            for i, item in enumerate(ATTESTATION_QUESTIONS, 1):
                chosen = st.session_state.get(f"att_q_{i}")
                correct = item["options"][item["correct"]]
                st.markdown(f"**{i}. {item['question']}**")
                st.write("Твой ответ: " + str(chosen))
                st.write("Правильный ответ: " + correct)
                st.caption(item["explain"])
        st.button("Повторить тест", key="att_retake_test", on_click=reset_attestation_test)

    st.markdown("---")
    st.markdown("## Часть 2. Ситуационная задача")
    st.markdown("""
    <div class="mission-card">
      <p>К тебе обратился человек, который редко пользуется цифровыми сервисами. Ему пришло сообщение якобы от государственного портала: в нём говорится, что учетная запись заблокирована, и предлагается перейти по ссылке, установить приложение удалённого доступа и назвать код из SMS «для подтверждения личности».</p>
      <p>Клиент растерян и просит тебя «просто всё сделать за него». Твоя задача — составить план помощи, который учитывает цифровую безопасность, правовые и этические принципы, а также границы компетенции цифрового куратора.</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.attestation_case_submitted:
        with st.form("attestation_case_form"):
            case_need = st.text_area("1. Какую потребность клиента и какие признаки угрозы ты видишь?", height=90)
            case_steps = st.text_area("2. Какие безопасные действия ты предложишь? Запиши последовательность не менее чем из 4 шагов.", height=130)
            case_limits = st.text_area("3. Что ты не будешь делать от имени клиента и почему?", height=90)
            case_referral = st.text_area("4. Куда направишь клиента, если потребуется проверить сообщение или защитить учетную запись?", height=90)
            case_communication = st.text_area("5. Как объяснишь ситуацию спокойно и сохранишь самостоятельность пользователя?", height=100)
            submitted = st.form_submit_button("Сохранить ситуационную задачу", type="primary")
        if submitted:
            responses = {
                "Потребность и признаки угрозы": case_need.strip(),
                "Безопасная последовательность действий": case_steps.strip(),
                "Границы компетенции": case_limits.strip(),
                "Направление к официальному каналу": case_referral.strip(),
                "Коммуникация и самостоятельность": case_communication.strip(),
            }
            empty = [name for name, value in responses.items() if not value]
            if empty:
                st.error("Заполни все поля ситуационной задачи. Не оставлены: " + ", ".join(empty))
            elif sum(len(v) for v in responses.values()) < 250:
                st.error("Ответы пока слишком краткие. Добавь пояснения, чтобы наставник мог оценить ход рассуждений.")
            else:
                st.session_state.attestation_case_data = responses
                st.session_state.attestation_case_submitted = True
                st.session_state.attestation_completed_at = datetime.now().strftime("%d.%m.%Y %H:%M")
                st.rerun()
    else:
        st.success("Ситуационная задача сохранена и подготовлена для проверки наставником.")
        for label, value in st.session_state.attestation_case_data.items():
            st.markdown(f"**{label}**")
            st.write(value)
        if st.button("Редактировать ситуационную задачу", key="att_edit_case"):
            st.session_state.attestation_case_submitted = False
            st.rerun()

    st.markdown("### Рубрика оценки ситуационной задачи для преподавателя")
    rubric = [
        ("Выявление потребности и угрозы", "Ученик видит признаки фишинга/социальной инженерии и понимает риск удалённого доступа и передачи кода."),
        ("Безопасный алгоритм действий", "Предлагает остановить контакт, не переходить по ссылке, не устанавливать неизвестное ПО, проверить ситуацию по официальному каналу."),
        ("Границы профессиональной роли", "Не просит пароль и код, не входит в аккаунт вместо клиента, не выполняет значимые действия и не принимает решения за него."),
        ("Корректность направления", "Указывает подходящий официальный канал поддержки, банка или организации в зависимости от риска."),
        ("Этичная коммуникация", "Объясняет спокойно, понятно, без давления и поддерживает самостоятельность пользователя."),
    ]
    st.table([{"Критерий": a, "Что оценивается": b, "Баллы": "0–2"} for a, b in rubric])
    st.caption("Максимум за ситуационную задачу — 10 баллов. Баллы выставляет преподаватель после содержательной проверки; приложение их автоматически не начисляет.")

    # Отчёт для передачи наставнику
    if st.session_state.attestation_case_submitted:
        report_lines = [
            "ПРОМЕЖУТОЧНАЯ АТТЕСТАЦИЯ — МОДУЛЬ 1 «ЦИФРОВОЙ КУРАТОР»",
            f"Дата формирования: {datetime.now().strftime('%d.%m.%Y %H:%M')}",
            f"Результат теста: {st.session_state.attestation_score}/10",
            f"Рекомендуемый порог тестовой части: {ATTESTATION_TEST_PASS_SCORE}/10",
            "",
            "ОТВЕТЫ НА ТЕСТ",
        ]
        for i, item in enumerate(ATTESTATION_QUESTIONS, 1):
            report_lines.append(f"{i}. {item['question']}")
            report_lines.append(f"Ответ: {st.session_state.get(f'att_q_{i}', '—')}")
            report_lines.append(f"Правильный ответ: {item['options'][item['correct']]}")
            report_lines.append("")
        report_lines.extend(["СИТУАЦИОННАЯ ЗАДАЧА", ""])
        for label, value in st.session_state.attestation_case_data.items():
            report_lines.extend([label, value, ""])
        report_lines.extend(["РУБРИКА ДЛЯ ПРЕПОДАВАТЕЛЯ", ""])
        for title, description in rubric:
            report_lines.append(f"{title}: 0–2 балла. {description}")
        report_lines.extend(["", "Итоговую оценку за ситуационную задачу выставляет преподаватель."])
        report_bytes = "\n".join(report_lines).encode("utf-8-sig")
        st.download_button(
            "📥 Скачать отчёт аттестации для наставника (.txt)",
            data=report_bytes,
            file_name="attestation_module1_report.txt",
            mime="text/plain",
            use_container_width=True,
        )

    st.markdown("---")
    st.markdown("## Итог по модулю")
    if st.session_state.attestation_test_checked and st.session_state.attestation_case_submitted:
        if st.session_state.attestation_score >= ATTESTATION_TEST_PASS_SCORE:
            st.success("Тестовая часть выполнена на рекомендуемом уровне. Ситуационная задача передана в отчёт и ожидает проверки наставником.")
        else:
            st.warning("Тестовая часть требует повторения. Ситуационная задача сохранена; преподаватель сможет оценить её отдельно.")
        st.info("Итоговый результат модуля считается подтверждённым после проверки ситуационной задачи преподавателем. В этой версии нет личного кабинета наставника, поэтому скачайте отчёт и передайте его преподавателю установленным способом.")
    else:
        st.info("Для завершения аттестации выполни тест и сохрани ситуационную задачу.")


# ============================================================================
# 11. СПРАВОЧНЫЕ МАТЕРИАЛЫ
# ============================================================================

with st.expander("Нормативные и методические источники"):
    st.markdown("""
    - **Профессиональный стандарт 06.044** «Консультант в области развития цифровой грамотности населения (цифровой куратор)», утверждён приказом Минтруда России от 31.10.2018 № 682н.
    - **Федеральный закон от 27.07.2006 № 149-ФЗ** «Об информации, информационных технологиях и о защите информации».
    - **Федеральный закон от 27.07.2006 № 152-ФЗ** «О персональных данных».

    Для подготовки консультаций и учебных материалов используй актуальные редакции нормативных актов и официальные разъяснения. Приведённые в курсе ситуации носят учебный характер и не заменяют юридическую, финансовую или медицинскую консультацию.

    Полезные страницы:
    - [Профессиональный стандарт 06.044](https://fgosvo.ru/uploadfiles/profstandart/06.044.pdf)
    - [Федеральный закон № 149-ФЗ](https://www.consultant.ru/document/cons_doc_law_61798/)
    - [Федеральный закон № 152-ФЗ](https://www.consultant.ru/document/cons_doc_LAW_61801/)
    - [Документация Streamlit](https://docs.streamlit.io/)
    """)

st.markdown("---")
st.caption("Демонстрационная образовательная реализация модуля 1 программы «Цифровой куратор». Все ответы хранятся в рамках активной сессии Streamlit; постоянное серверное хранение и отдельный кабинет преподавателя в данной версии не реализованы.")
