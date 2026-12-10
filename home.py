"""Home screen: a clean dashboard-style way into the app.

- A greeting with the visitor's local date
- A clear (not shouting) emergency card for danger signs
- Tools grouped as "Check your health", "Track and improve", "Learn" and
  "For health workers", each a card with a line icon, title and one line
  of explanation. On phones the cards stack into a simple list.

Icons are small inline SVG line drawings (no emojis), so they look the same
on every phone and computer.

The current page is kept in st.session_state.page ("home" by default).
"""

import streamlit as st

import i18n
from i18n import t

# page key -> (Material icon for the sidebar/back bar, step)
PAGES = {
    "page_danger": ("emergency", 1), "page_education": ("menu_book", 1),
    "page_risk": ("quiz", 2), "page_measure": ("back_hand", 2),
    "page_tracker": ("monitor_heart", 3), "page_habits": ("self_improvement", 3),
    "page_ai": ("insights", 4),
    "page_chp": ("diversity_3", 5), "page_dashboard": ("assignment_ind", 5),
    "page_account": ("person", 0), "page_about": ("info", 0),
}

i18n.register({
    "home": {"en": "Home", "sw": "Mwanzo"},
    "home_back": {"en": "← Home", "sw": "← Mwanzo"},
    "home_hello": {"en": "Hello, {name} 👋", "sw": "Habari, {name} 👋"},
    "home_sub": {
        "en": "Start with Step 1 and move on at your own pace. Everything here is free.",
        "sw": "Anza na Hatua ya 1 na uendelee kwa kasi yako. Kila kitu hapa ni bure.",
    },
    "home_need": {"en": "What do you need today?", "sw": "Unahitaji nini leo?"},
    "q_unwell": {"en": "🚨 Someone is sick: should we go to hospital?", "sw": "🚨 Mtu anaumwa: twende hospitali?"},
    "q_risk": {"en": "🤔 Am I at risk of diabetes or high BP?", "sw": "🤔 Je, niko hatarini ya kisukari au BP?"},
    "q_reading": {"en": "🩺 I have a BP or sugar reading to record", "sw": "🩺 Nina kipimo cha BP au sukari cha kuweka"},
    "q_learn": {"en": "📚 I want to learn about a disease", "sw": "📚 Nataka kujifunza kuhusu ugonjwa"},
    "home_all": {"en": "Or follow the steps", "sw": "Au fuata hatua"},
    "home_open": {"en": "Open →", "sw": "Fungua →"},
    "home_start": {"en": "⭐ Start here", "sw": "⭐ Anza hapa"},
    "jump": {"en": "Go to a page", "sw": "Nenda kwenye ukurasa"},
    "page_ai": {"en": "AI risk tools", "sw": "Zana za AI za hatari"},
    "home_choose": {"en": "Choose a tool. New here? Start with ⭐",
                    "sw": "Chagua zana. Mgeni hapa? Anza na ⭐"},
    "home_sos": {"en": "🚨 Someone is very sick? Check danger signs",
                 "sw": "🚨 Mtu anaumwa sana? Angalia dalili za hatari"},
    "home_tap": {"en": "Tap any icon to open · 🏠 Home is always in the menu",
                 "sw": "Gusa ikoni yoyote kufungua · 🏠 Mwanzo iko kwenye menyu daima"},
    "ai_pick": {"en": "Which risk?", "sw": "Hatari ipi?"},
    "s_page_danger": {"en": "Danger signs ⭐", "sw": "Dalili za hatari ⭐"},
    "s_page_risk": {"en": "Am I at risk?", "sw": "Niko hatarini?"},
    "s_page_measure": {"en": "Measure by hand", "sw": "Pima kwa mkono"},
    "s_page_tracker": {"en": "My tracker", "sw": "Kifuatilia changu"},
    "s_page_habits": {"en": "Habits", "sw": "Tabia"},
    "s_page_education": {"en": "Learn", "sw": "Jifunze"},
    "s_page_ai": {"en": "AI risk", "sw": "Hatari kwa AI"},
    "s_page_chp": {"en": "CHP mode", "sw": "Hali ya CHP"},
    "s_page_dashboard": {"en": "Patients", "sw": "Wagonjwa"},
    "d_page_ai": {"en": "AI estimates of diabetes and heart disease risk.",
                  "sw": "Makadirio ya AI ya hatari ya kisukari na ugonjwa wa moyo."},

    "step_1": {"en": "Step 1 · Learn and stay safe", "sw": "Hatua ya 1 · Jifunze na uwe salama"},
    "step_1_sub": {"en": "No equipment, no numbers. Know the warning signs.",
                   "sw": "Bila kifaa, bila namba. Jua dalili za hatari."},
    "step_2": {"en": "Step 2 · Check yourself (no machine needed)", "sw": "Hatua ya 2 · Jipime (bila kifaa)"},
    "step_2_sub": {"en": "Simple questions and your own hands.",
                   "sw": "Maswali rahisi na mikono yako mwenyewe."},
    "step_3": {"en": "Step 3 · Track and improve", "sw": "Hatua ya 3 · Fuatilia na uboreshe"},
    "step_3_sub": {"en": "Record readings over time and build healthy habits.",
                   "sw": "Weka vipimo kwa muda na ujenge tabia za afya."},
    "step_4": {"en": "Step 4 · Advanced: AI risk tools", "sw": "Hatua ya 4 · Ya juu: zana za AI"},
    "step_4_sub": {"en": "For people who know their lab results (glucose, cholesterol).",
                   "sw": "Kwa wanaojua matokeo yao ya maabara (sukari, kolesteroli)."},
    "step_5": {"en": "For health workers", "sw": "Kwa wahudumu wa afya"},
    "step_5_sub": {"en": "Community Health Promoters and clinic staff.",
                   "sw": "Wahudumu wa Afya ya Jamii na wafanyakazi wa kliniki."},

    "d_page_danger": {"en": "Signs that mean go to hospital now: adults, pregnancy, children, newborns.",
                      "sw": "Dalili zinazomaanisha nenda hospitali sasa: watu wazima, ujauzito, watoto, wachanga."},
    "d_page_education": {"en": "Causes, symptoms, treatment and prevention of any disease.",
                         "sw": "Visababishi, dalili, matibabu na kinga ya ugonjwa wowote."},
    "d_page_risk": {"en": "8 quick questions about your diabetes and blood pressure risk.",
                    "sw": "Maswali 8 ya haraka kuhusu hatari yako ya kisukari na shinikizo la damu."},
    "d_page_measure": {"en": "Check a pulse, a child's breathing or a child's arm (MUAC).",
                       "sw": "Pima mapigo ya moyo, pumzi za mtoto au mkono wa mtoto (MUAC)."},
    "d_page_tracker": {"en": "Save your BP, sugar and weight and see your trends.",
                       "sw": "Hifadhi BP, sukari na uzito wako na uone mwenendo."},
    "d_page_habits": {"en": "Daily challenge, Kenyan food guide, quiz and reminders.",
                      "sw": "Changamoto ya kila siku, mwongozo wa chakula, maswali na vikumbusho."},
    "d_page_diabetes": {"en": "AI estimate of diabetes risk from lab values.",
                        "sw": "Makadirio ya AI ya hatari ya kisukari kutoka vipimo vya maabara."},
    "d_page_heart": {"en": "AI estimate of heart disease risk from clinical values.",
                     "sw": "Makadirio ya AI ya hatari ya ugonjwa wa moyo kutoka vipimo vya kliniki."},
    "d_page_chp": {"en": "Register households, record home visits, refer and follow up.",
                   "sw": "Sajili kaya, rekodi kutembelea nyumbani, toa rufaa na fuatilia."},
    "d_page_dashboard": {"en": "Register patients with ICD-11 diagnoses and see analytics.",
                         "sw": "Sajili wagonjwa kwa misimbo ya ICD-11 na uone takwimu."},
})


i18n.register({
    "hm_morning": {"en": "Good morning", "sw": "Habari za asubuhi"},
    "hm_afternoon": {"en": "Good afternoon", "sw": "Habari za mchana"},
    "hm_evening": {"en": "Good evening", "sw": "Habari za jioni"},
    "hm_sub": {"en": "What would you like to do today?", "sw": "Ungependa kufanya nini leo?"},
    "hm_urgent_t": {"en": "Is someone very sick right now?", "sw": "Kuna mtu anaumwa sana sasa hivi?"},
    "hm_urgent_d": {
        "en": "Check the danger signs and find out if they need hospital now.",
        "sw": "Angalia dalili za hatari na ujue kama anahitaji hospitali sasa.",
    },
    "hm_urgent_go": {"en": "Check danger signs", "sw": "Angalia dalili za hatari"},
    "hm_sec_check": {"en": "Check your health", "sw": "Angalia afya yako"},
    "hm_sec_track": {"en": "Track and improve", "sw": "Fuatilia na uboreshe"},
    "hm_sec_learn": {"en": "Learn", "sw": "Jifunze"},
    "hm_sec_work": {"en": "For health workers", "sw": "Kwa wahudumu wa afya"},
    "c_page_danger": {"en": "Danger signs", "sw": "Dalili za hatari"},
    "c_page_risk": {"en": "Am I at risk?", "sw": "Niko hatarini?"},
    "c_page_measure": {"en": "Measure by hand", "sw": "Pima kwa mkono"},
    "c_page_tracker": {"en": "Blood pressure tracker", "sw": "Kifuatilia shinikizo la damu"},
    "c_page_habits": {"en": "Healthy habits", "sw": "Tabia za afya"},
    "c_page_education": {"en": "Health education", "sw": "Elimu ya afya"},
    "c_page_ai": {"en": "AI risk tools", "sw": "Zana za AI za hatari"},
    "c_page_chp": {"en": "CHP households", "sw": "Kaya za CHP"},
    "c_page_dashboard": {"en": "Patient records", "sw": "Kumbukumbu za wagonjwa"},
    "e_page_danger": {"en": "Adults, pregnancy, children and newborns.",
                      "sw": "Watu wazima, ujauzito, watoto na wachanga."},
    "e_page_risk": {"en": "8 questions on diabetes and blood pressure risk.",
                    "sw": "Maswali 8 kuhusu hatari ya kisukari na shinikizo la damu."},
    "e_page_measure": {"en": "Pulse, a child's breathing and arm (MUAC).",
                       "sw": "Mapigo ya moyo, pumzi na mkono wa mtoto (MUAC)."},
    "e_page_tracker": {"en": "Save readings and see what they mean.",
                       "sw": "Hifadhi vipimo na uone maana yake."},
    "e_page_habits": {"en": "Daily check-in, food guide and reminders.",
                      "sw": "Kujipima kila siku, mwongozo wa chakula na vikumbusho."},
    "e_page_education": {"en": "Guides on common conditions, read aloud.",
                         "sw": "Miongozo ya magonjwa ya kawaida, inayosomwa kwa sauti."},
    "e_page_ai": {"en": "If you know your lab results.",
                  "sw": "Kama unajua matokeo yako ya maabara."},
    "e_page_chp": {"en": "Households, home visits and referrals.",
                   "sw": "Kaya, kutembelea nyumbani na rufaa."},
    "e_page_dashboard": {"en": "Practice records and analytics.",
                         "sw": "Kumbukumbu za mazoezi na takwimu."},
})

SECTIONS = [
    ("hm_sec_check", ["page_risk", "page_measure"]),
    ("hm_sec_track", ["page_tracker", "page_habits"]),
    ("hm_sec_learn", ["page_education", "page_ai"]),
    ("hm_sec_work", ["page_chp", "page_dashboard"]),
]

# Simple line icons (24 x 24, drawn with the current text colour)
_SVG = {
    "page_danger": '<path d="M12 3 2.5 20h19L12 3z"/><path d="M12 10v4"/><path d="M12 17.2v.1"/>',
    "page_risk": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/>'
                 '<path d="M12 17.2v.1"/>',
    "page_measure": '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V12"/><path d="M11 11V4.5a1.5 1.5 0 0 1 3 0V12"/>'
                    '<path d="M14 11V6a1.5 1.5 0 0 1 3 0v8a7 7 0 0 1-7 7h-.5A6.5 6.5 0 0 1 4 16l-1.3-3a1.6 1.6 0 0 1 2.8-1.5L8 15"/>',
    "page_tracker": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "page_habits": '<path d="M20 6 9 17l-5-5"/>',
    "page_education": '<path d="M3 5h6a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H3z"/><path d="M21 5h-6a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h7z"/>',
    "page_ai": '<path d="M4 19V5"/><path d="M4 19h16"/><path d="m7 15 4-4 3 3 5-6"/>',
    "page_chp": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "page_dashboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="M8.5 10h7"/>'
                      '<path d="M8.5 14h7"/><path d="M8.5 18h4"/>',
}


def _icon(page, size=22):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{_SVG[page]}</svg>')


def current():
    return st.session_state.get("page", "home")


def go(page):
    st.session_state.page = page


def _jumped():
    go(st.session_state.nav_jump)


def sidebar():
    """Home button and a compact 'go to' list for people who know where they're going."""
    st.sidebar.button(t("home"), icon=":material/home:", on_click=go, args=("home",), width="stretch")
    options = ["home"] + list(PAGES)
    st.session_state.nav_jump = current() if current() in options else "home"
    st.sidebar.selectbox(
        t("jump"), options, key="nav_jump", on_change=_jumped,
        format_func=lambda p: t("home") if p == "home" else t(p),
    )


def back_bar(page):
    """'Home' button and the section this page belongs to, shown at the top of each page."""
    left, right = st.columns([1, 3])
    left.button(t("home"), icon=":material/arrow_back:", on_click=go, args=("home",), key="back_home")
    section = "hm_sec_check" if page == "page_danger" else next(
        (title for title, pages in SECTIONS if page in pages), None)
    if section:
        right.caption(t(section))


def _css(c):
    return f"""<style>
    /* Every card is a container with key card_... ; its (invisible) button covers the whole card */
    [class*="st-key-card_"] {{ position: relative; gap: 0 !important; }}
    [class*="st-key-card_"] [data-testid="stElementContainer"]:has(.stButton) {{
        position: absolute; inset: 0; z-index: 3; margin: 0 !important; }}
    [class*="st-key-card_"] .stButton, [class*="st-key-card_"] .stButton > button {{
        width: 100% !important; height: 100% !important; }}
    [class*="st-key-card_"] .stButton > button {{ opacity: 0; cursor: pointer; }}
    [class*="st-key-card_"]:hover .hm-card {{ border-color: {c['accent']}; box-shadow: 0 4px 14px rgba(0,0,0,.06); }}
    [class*="st-key-card_"]:has(button:focus-visible) .hm-card {{ outline: 2px solid {c['accent']}; outline-offset: 2px; }}

    .hm-head h2 {{ margin: 0; font-size: 26px; font-weight: 700; color: {c['text']}; }}
    .hm-head p {{ margin: 4px 0 14px; color: {c['muted']}; font-size: 15px; }}
    .hm-date {{ font-size: 13px; color: {c['muted']}; margin-bottom: 2px; }}

    .hm-card {{
        display: flex; align-items: center; gap: 14px; min-height: 84px;
        background: {c['surface']}; border: 1px solid {c['border']}; border-radius: 12px;
        padding: 14px 16px; transition: border-color .15s, box-shadow .15s; box-sizing: border-box; }}
    .hm-ic {{ flex: 0 0 42px; height: 42px; border-radius: 10px; display: flex; align-items: center;
              justify-content: center; background: {c['accent']}14; color: {c['accent']}; }}
    .hm-tx {{ flex: 1; min-width: 0; }}
    .hm-t {{ font-weight: 600; font-size: 15.5px; color: {c['text']}; line-height: 1.25; }}
    .hm-d {{ font-size: 13.5px; color: {c['muted']}; margin-top: 3px; line-height: 1.35; }}
    .hm-chev {{ color: {c['muted']}; flex: 0 0 auto; }}

    .hm-urgent {{ background: #FDF1EF; border-color: #F2C9C2; }}
    .hm-urgent .hm-ic {{ background: #C0392B; color: #FFFFFF; }}
    .hm-urgent .hm-t {{ color: #8E2A1F; }}
    .hm-urgent .hm-d {{ color: #7A4A43; }}
    .hm-go {{ font-size: 13.5px; font-weight: 600; color: #C0392B; white-space: nowrap; }}

    .hm-sec {{ font-size: 12.5px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
               color: {c['muted']}; margin: 18px 0 2px; }}
    @media (max-width: 640px) {{ .hm-go {{ display: none; }} }}
    </style>"""


_CHEVRON = ('<svg class="hm-chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="m9 6 6 6-6 6"/></svg>')


def _card(page, title, text, extra_class="", right=_CHEVRON, key=None):
    """One clickable card: HTML for the look, a transparent button on top for the click."""
    key = key or page
    with st.container(key=f"card_{key}"):
        st.html(f"""<div class="hm-card {extra_class}">
              <div class="hm-ic">{_icon(page)}</div>
              <div class="hm-tx"><div class="hm-t">{title}</div><div class="hm-d">{text}</div></div>
              {right}</div>""")
        st.button(title, key=f"open_{key}", on_click=go, args=(page,), width="stretch")


def render(theme, user_name):
    st.html(_css(theme))
    now = i18n.local_now()
    greet = "hm_morning" if now.hour < 12 else "hm_afternoon" if now.hour < 17 else "hm_evening"
    first = (user_name or "").split(" ")[0].strip().capitalize()
    st.html(f"""<div class="hm-head">
        <div class="hm-date">{i18n.long_date(now)}</div>
        <h2>{t(greet)}{", " + first if first else ""}</h2>
        <p>{t("hm_sub")}</p></div>""")

    _card("page_danger", t("hm_urgent_t"), t("hm_urgent_d"), "hm-urgent",
          right=f'<span class="hm-go">{t("hm_urgent_go")} →</span>', key="urgent")

    for title_key, pages in SECTIONS:
        st.html(f'<div class="hm-sec">{t(title_key)}</div>')
        cols = st.columns(2)
        for col, page in zip(cols, pages):
            with col:
                _card(page, t("c_" + page), t("e_" + page))
