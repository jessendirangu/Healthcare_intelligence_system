"""Welcome page shown when someone first opens the website.

Kept short and personal: a plain headline, the founder's own story,
what the site does, and a way in. Everything is in English and Kiswahili.

Facts and sources (checked November 2026):
- Kenya STEPwise survey 2015 (Mohamed SF et al., BMC Public Health 2018):
  age-standardised hypertension prevalence 24.5% (about 1 in 4 adults);
  only 15.6% of those with hypertension were aware of it (about 1 in 6).
- WHO: hypertension can be treated with safe, low-cost generic medicines.
"""

import base64
from pathlib import Path

import streamlit as st

import about
import i18n
from i18n import t

i18n.register({
    "in_kicker": {"en": "HEALTHCARE INTELLIGENCE SYSTEM", "sw": "HEALTHCARE INTELLIGENCE SYSTEM"},
    "in_headline": {
        "en": "Most Kenyans with high blood pressure<br>don't know they have it.",
        "sw": "Wakenya wengi wenye shinikizo la juu la damu<br>hawajui kuwa wanalo.",
    },
    "in_lead": {
        "en": "A free health tool in English and Kiswahili, made by a Kenyan nurse. Check for "
              "danger signs, keep track of your blood pressure, and know when it's time to see "
              "a health worker.",
        "sw": "Zana ya afya ya bure kwa Kiingereza na Kiswahili, imetengenezwa na muuguzi Mkenya. "
              "Angalia dalili za hatari, fuatilia shinikizo lako la damu, na ujue ni wakati gani "
              "wa kumwona mhudumu wa afya.",
    },
    "in_enter": {"en": "Get started →", "sw": "Anza →"},
    "in_enter_bottom": {"en": "Sign in or create a free account →", "sw": "Ingia au fungua akaunti ya bure →"},

    "in_sources": {
        "en": "Kenya figures: Kenya STEPwise Survey 2015, reported in Mohamed et al., "
              "BMC Public Health (2018).",
        "sw": "Takwimu za Kenya: Utafiti wa STEPwise Kenya 2015, kama ulivyoripotiwa na Mohamed "
              "na wenzake, BMC Public Health (2018).",
    },

    # Why
    "in_why_label": {"en": "WHY THIS EXISTS", "sw": "KWA NINI TUMEANZISHA HII"},
    "in_why_title": {
        "en": "A note from the founder",
        "sw": "Ujumbe kutoka kwa mwanzilishi",
    },
    "in_why_body": {
        "en": "I trained as a community health nurse at Kenya Medical Training College. Even as a "
              "student, I kept meeting patients with high blood pressure who had no idea they had "
              "it. Later, working in triage, emergency and outpatient clinics, I saw the same thing "
              "again and again. People found out late, when it was already chronic.<br><br>"
              "It isn't just what I saw. Kenya's 2015 national survey found that about one in four "
              "adults had high blood pressure, and only about one in six of them knew.<br><br>"
              "Then it happened to me. I walked into a clinic, checked my blood pressure and got "
              "144/84. I checked four times. The top number stayed above 140. One day of readings "
              "isn't a diagnosis, so now I'm checking at home with this platform, the way I'd "
              "advise any patient.<br><br>"
              "High blood pressure is easy to miss, but it's easy to measure and cheap to treat. "
              "What people need is a reason to check, help understanding their numbers, and someone "
              "to follow up. That's what I'm building, in English and in Kiswahili.",
        "sw": "Nilisomea uuguzi wa afya ya jamii katika Chuo cha Mafunzo ya Matibabu Kenya (KMTC). "
              "Hata nikiwa mwanafunzi, nilikutana mara kwa mara na wagonjwa wenye shinikizo la juu "
              "la damu ambao hawakujua wanalo. Baadaye, nikifanya kazi katika triage, dharura na "
              "kliniki za wagonjwa wa nje, niliona jambo hilo hilo tena na tena. Watu waligundua "
              "kuchelewa, likiwa tayari ugonjwa sugu.<br><br>"
              "Si mimi tu niliyeona hivyo. Utafiti wa kitaifa wa Kenya wa mwaka 2015 ulionyesha "
              "kwamba takriban mtu mzima mmoja kati ya wanne alikuwa na shinikizo la juu la damu, "
              "na ni takriban mmoja tu kati ya sita wao aliyejua.<br><br>"
              "Kisha ikanitokea mimi. Niliingia kliniki, nikapima shinikizo la damu, nikapata "
              "144/84. Nilipima mara nne. Namba ya juu ilibaki zaidi ya 140. Vipimo vya siku moja "
              "si utambuzi, kwa hiyo sasa ninapima nyumbani kwa kutumia jukwaa hili, kama "
              "ninavyomshauri mgonjwa yeyote.<br><br>"
              "Shinikizo la juu la damu ni rahisi kulikosa, lakini ni rahisi kupima na ni nafuu "
              "kutibu. Watu wanahitaji sababu ya kupima, msaada wa kuelewa vipimo vyao, na mtu wa "
              "kuwafuatilia. Hicho ndicho ninachojenga, kwa Kiingereza na kwa Kiswahili.",
    },
    "in_why_sign": {
        "en": "Jesse Kigo Ndirangu, RN · Founder",
        "sw": "Jesse Kigo Ndirangu, Muuguzi · Mwanzilishi",
    },

    # What you can do
    "in_offer_label": {"en": "WHAT YOU CAN DO HERE", "sw": "UNACHOWEZA KUFANYA HAPA"},
    "o1_t": {"en": "Is it an emergency?", "sw": "Je, ni dharura?"},
    "o1_d": {
        "en": "Tick the signs you see in an adult, a pregnant woman, a child or a newborn. "
              "You'll know whether to go to hospital now, visit a clinic today, or watch at home.",
        "sw": "Weka alama kwenye dalili unazoziona kwa mtu mzima, mama mjamzito, mtoto au mtoto "
              "mchanga. Utajua kama uende hospitali sasa, kliniki leo, au uangalie nyumbani.",
    },
    "o2_t": {"en": "Keep track of your blood pressure", "sw": "Fuatilia shinikizo lako la damu"},
    "o2_d": {
        "en": "Save your readings and see what they mean: normal, a bit high, or time to see "
              "a health worker.",
        "sw": "Hifadhi vipimo vyako na uone maana yake: kawaida, juu kidogo, au ni wakati wa "
              "kumwona mhudumu wa afya.",
    },
    "o3_t": {"en": "No machine? Still useful", "sw": "Huna mashine? Bado inasaidia"},
    "o3_d": {
        "en": "Check your diabetes risk, count a pulse or a child's breathing, and measure a "
              "child's arm for malnutrition.",
        "sw": "Pima hatari yako ya kisukari, hesabu mapigo ya moyo au pumzi za mtoto, na pima "
              "mkono wa mtoto kuangalia utapiamlo.",
    },
    "o4_t": {"en": "For Community Health Promoters", "sw": "Kwa Wahamasishaji wa Afya ya Jamii (CHP)"},
    "o4_d": {
        "en": "Register households, record readings on home visits, refer people to a facility "
              "and follow them up.",
        "sw": "Sajili kaya, weka vipimo wakati wa kutembelea nyumba, wapeleke watu kituo cha afya "
              "na uwafuatilie.",
    },
    "in_trust": {
        "en": "Free · English and Kiswahili · Your readings are private · Advice based on WHO "
              "guidance · It doesn't diagnose. It helps you know when to see a health worker.",
        "sw": "Bure · Kiingereza na Kiswahili · Vipimo vyako ni siri yako · Ushauri unafuata "
              "miongozo ya WHO · Haitoi utambuzi. Inakusaidia kujua wakati wa kumwona mhudumu wa afya.",
    },
    "in_caption": {
        "en": "For education and self-monitoring support. Not a substitute for professional medical advice.",
        "sw": "Kwa elimu na kusaidia kujifuatilia. Haichukui nafasi ya ushauri wa kitaalamu wa afya.",
    },
})


def _css(c):
    return f"""
<style>
  section[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {{ display: none; }}
  .lp {{ font-family: sans-serif; color: {c['text']}; }}
  .lp h2 {{ font-size: clamp(22px, 3.2vw, 30px); margin: 0 0 6px; color: {c['text']}; }}
  .lp-label {{ font-size: 12px; font-weight: 700; letter-spacing: 2px; color: {c['accent']}; margin-bottom: 8px; }}
  .lp-section {{ max-width: 1100px; margin: 34px auto 0; padding: 0 8px; }}
  .lp-grid {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); }}
  .lp-card {{ background: {c['surface']}; border: 1px solid {c['border']}; border-radius: 14px; padding: 20px; }}
  .lp-card h3 {{ margin: 0 0 6px; font-size: 17px; color: {c['text']}; }}
  .lp-card p {{ margin: 0; font-size: 14.5px; line-height: 1.55; color: {c['muted']}; }}

  /* Hero */
  .lp-hero {{
      text-align: center; padding: 44px 20px 30px; border-radius: 20px;
      background: radial-gradient(circle at 50% 0%, {c['accent']}26 0%, transparent 70%);
  }}
  .lp-heart {{
      width: 60px; height: 60px; margin: 0 auto 6px; border-radius: 50%;
      background: {c['accent']}; color: #fff; font-size: 28px; line-height: 60px;
      animation: lp-pulse 1.6s ease-in-out infinite;
  }}
  .lp-ecg {{ width: 100%; max-width: 620px; height: 60px; margin: 0 auto; display: block; }}
  .lp-ecg path {{
      fill: none; stroke: {c['accent']}; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round;
      
  }}
  .lp-kicker {{ font-size: 13px; letter-spacing: 3px; font-weight: 700; color: {c['accent']}; margin-top: 6px; }}
  .lp-headline {{
      font-size: clamp(30px, 5.5vw, 52px); font-weight: 800; line-height: 1.12; margin: 10px 0 12px;

  }}
  .lp-lead {{
      font-size: 18px; color: {c['muted']}; max-width: 700px; margin: 0 auto; line-height: 1.55;

  }}

  /* Facts */
  .lp-facts {{ background: {c['accent']}; border-radius: 18px; padding: 26px 22px; color: #fff; }}
  .lp-facts h2 {{ color: #fff; }}
  .lp-fact-num {{ font-size: clamp(28px, 4vw, 38px); font-weight: 800; }}
  .lp-fact-text {{ font-size: 14.5px; line-height: 1.45; opacity: .93; }}
  .lp-sources {{ font-size: 12px; opacity: .85; margin-top: 16px; }}

  /* Vision and mission */
  .lp-vm {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }}
  .lp-vm .lp-card {{ border-top: 5px solid {c['accent']}; }}
  .lp-statement {{ font-size: 19px; line-height: 1.5; font-weight: 600; color: {c['text']}; }}

  /* Founder note */
  .lp-note {{
      background: {c['surface']}; border: 1px solid {c['border']}; border-left: 6px solid {c['accent']};
      border-radius: 14px; padding: 24px 26px;
  }}
  .lp-note p {{ font-size: 16px; line-height: 1.7; color: {c['text']}; margin: 10px 0 0; }}
  .lp-sign {{ font-weight: 700; color: {c['accent']}; }}
  .lp-signrow {{ display: flex; align-items: center; gap: 14px; margin-top: 16px; }}
  .lp-photo {{ width: 72px; height: 72px; border-radius: 50%; object-fit: cover;
               border: 3px solid {c['accent']}; flex-shrink: 0; }}

  /* Stories */
  .lp-story {{ display: flex; flex-direction: column; }}
  .lp-story .lp-who {{ font-weight: 700; color: {c['text']}; margin-bottom: 8px; }}
  .lp-story .lp-lesson {{
      margin-top: auto; padding-top: 12px; font-weight: 700; color: {c['accent']}; font-size: 14.5px;
  }}
  .lp-note-small {{ font-size: 12.5px; color: {c['muted']}; margin: 4px 0 14px; font-style: italic; }}

  /* Tip and closing line */
  .lp-tip {{ border-left: 5px solid {c['accent']}; }}
  .lp-cta {{ text-align: center; font-size: clamp(22px, 3vw, 30px); font-weight: 800; margin: 40px 0 14px; }}

  .lp-trust {{ font-size: 13px; color: {c['muted']}; margin-top: 14px; line-height: 1.6; }}
  @keyframes lp-up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes lp-draw {{ 0% {{ stroke-dashoffset: 900; }} 60% {{ stroke-dashoffset: 0; }} 100% {{ stroke-dashoffset: -900; }} }}
  @keyframes lp-pulse {{
      0%, 100% {{ transform: scale(1); box-shadow: 0 0 0 0 {c['accent']}55; }}
      15% {{ transform: scale(1.12); }}
      30% {{ transform: scale(1); box-shadow: 0 0 0 18px {c['accent']}00; }}
  }}
  @media (prefers-reduced-motion: reduce) {{
      .lp *, .lp {{ animation: none !important; opacity: 1 !important; }}
      .lp-ecg path {{ stroke-dashoffset: 0; }}
  }}
</style>"""


def _cards(items):
    return "".join(
        f'<div class="lp-card"><h3>{t(title)}</h3><p>{t(text)}</p></div>'
        for title, text in items
    )


def _founder_photo():
    """The founder's photo as an inline image (assets/founder.jpg), or nothing if missing."""
    path = Path(__file__).parent / "assets" / "founder.jpg"
    if not path.exists():
        return ""
    data = base64.b64encode(path.read_bytes()).decode()
    return f'<img class="lp-photo" src="data:image/jpeg;base64,{data}" alt="Jesse Kigo Ndirangu">'


def _enter_button(label_key, key):
    _, middle, _ = st.columns([1, 1.2, 1])
    with middle:
        if st.button(t(label_key), type="primary", width="stretch", key=key):
            st.session_state.entered = True
            st.rerun()


def render(theme):
    c = theme  # colours
    st.html(_css(c))

    _, picker, _ = st.columns([1, 1, 1])
    with picker:
        i18n.language_picker(key="lang_intro")

    # 1. Hero
    st.html(f"""
<div class="lp"><div class="lp-hero">
  <svg class="lp-ecg" viewBox="0 0 640 60" aria-hidden="true">
    <path d="M0 34 H170 L190 34 L205 14 L220 50 L240 4 L258 56 L272 34 H360
             L375 27 L390 34 H470 L485 34 L500 16 L515 48 L532 8 L548 54 L560 34 H640"/>
  </svg>
  <div class="lp-kicker">{t("in_kicker")}</div>
  <div class="lp-headline">{t("in_headline")}</div>
  <div class="lp-lead">{t("in_lead")}</div>
</div></div>""")
    _enter_button("in_enter", "enter_top")

    # 2. Founder note  3. What you can do  4. Way in
    st.html(f"""
<div class="lp">

  <div class="lp-section"><div class="lp-note">
    <div class="lp-label">{t("in_why_label")}</div>
    <h2>{t("in_why_title")}</h2>
    <p>{t("in_why_body")}</p>
    <div class="lp-signrow">{_founder_photo()}<div class="lp-sign">{t("in_why_sign")}</div></div>
    <div class="lp-note-small" style="margin:14px 0 0">{t("in_sources")}</div>
  </div></div>

  <div class="lp-section">
    <div class="lp-label">{t("in_offer_label")}</div>
    <div class="lp-grid">{_cards([(f"o{i}_t", f"o{i}_d") for i in range(1, 5)])}</div>
    <div class="lp-trust">{t("in_trust")}</div>
  </div>

  <div style="height:22px"></div>
</div>""")
    _enter_button("in_enter_bottom", "enter_bottom")
    _, middle, _ = st.columns([1, 3, 1])
    with middle:
        with st.expander(t("ab_intro_expander")):
            about.render(compact=True)
    st.caption(t("in_caption"))
