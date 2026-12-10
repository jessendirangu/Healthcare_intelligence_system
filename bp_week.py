"""7-day home blood pressure check.

Follows the standard home blood pressure monitoring (HBPM) schedule used by
the ESH, ISH 2020 and other guidelines:
- measure for 7 days (at least 4), morning and evening, 2 readings each time
- ignore the readings from the first day
- average everything else (ideally at least 12 readings)

Home averages are read differently from clinic readings:
- below 130/80: normal home blood pressure
- 130-134 / 80-84: borderline
- 135/85 or above: home hypertension, to be confirmed by a health worker
(Sources: ESH 2021 position paper on HBPM; ISH 2020 guideline.)

The check is worked out from the readings already saved in the tracker, so
there is nothing extra to store: a person just records readings as usual.
"""

from datetime import timedelta

import streamlit as st

import i18n
import referral
import share
from i18n import t

MIN_DAYS = 4          # days with readings, including the first (ignored) day
MIN_READINGS = 12     # readings left after ignoring the first day
HOME_HIGH = (135, 85)
HOME_NORMAL = (130, 80)

i18n.register({
    "wk_title": {"en": "7-day home blood pressure check", "sw": "Upimaji wa siku 7 wa shinikizo la damu nyumbani"},
    "wk_intro": {
        "en": "One reading can be high just because you were rushing, worried or had tea. "
              "Health workers trust a week of home readings much more. For 7 days, measure "
              "twice in the morning and twice in the evening, and save each reading below.",
        "sw": "Kipimo kimoja kinaweza kuwa juu kwa sababu tu ulikuwa na haraka, wasiwasi au "
              "ulikunywa chai. Wahudumu wa afya huamini zaidi vipimo vya wiki moja nyumbani. "
              "Kwa siku 7, pima mara mbili asubuhi na mara mbili jioni, na uhifadhi kila kipimo hapa chini.",
    },
    "wk_morning": {"en": "Morning", "sw": "Asubuhi"},
    "wk_evening": {"en": "Evening", "sw": "Jioni"},
    "wk_progress": {
        "en": "{days} of 7 days · {n} readings so far",
        "sw": "Siku {days} kati ya 7 · vipimo {n} hadi sasa",
    },
    "wk_keep_going": {
        "en": "Keep going. You'll get a result after at least 4 days and 12 readings "
              "(the first day doesn't count, because people are often nervous on day one).",
        "sw": "Endelea. Utapata matokeo baada ya angalau siku 4 na vipimo 12 "
              "(siku ya kwanza haihesabiwi, kwa sababu watu mara nyingi huwa na wasiwasi siku ya kwanza).",
    },
    "wk_result": {"en": "Your home average", "sw": "Wastani wako wa nyumbani"},
    "wk_based_on": {
        "en": "Based on {n} readings over {days} days (first day not counted).",
        "sw": "Kutokana na vipimo {n} kwa siku {days} (siku ya kwanza haihesabiwi).",
    },
    "wk_normal": {
        "en": "**Normal home blood pressure.** Well done. Keep up healthy habits and check "
              "again every few months, or once a year if you're under 40.",
        "sw": "**Shinikizo la damu la nyumbani ni la kawaida.** Hongera. Endelea na tabia "
              "za afya na upime tena baada ya miezi michache, au mara moja kwa mwaka kama una umri chini ya miaka 40.",
    },
    "wk_border": {
        "en": "**Borderline.** Not high yet, but close. Cut down on salt, stay active, and "
              "repeat the 7-day check in 3 months.",
        "sw": "**Karibu na juu.** Bado si juu, lakini karibu. Punguza chumvi, fanya mazoezi, "
              "na urudie upimaji wa siku 7 baada ya miezi 3.",
    },
    "wk_high": {
        "en": "**This suggests high blood pressure.** It isn't a diagnosis yet. Please see "
              "a health worker within the next month to confirm it, and take your referral "
              "note with you.",
        "sw": "**Hii inaonyesha shinikizo la juu la damu.** Bado si utambuzi. Tafadhali "
              "mwone mhudumu wa afya ndani ya mwezi mmoja ili kuthibitisha, na uende na "
              "barua yako ya rufaa.",
    },
    "wk_very_high": {
        "en": "**Your home average is very high.** Please see a health worker within the "
              "next week, and take your referral note with you.",
        "sw": "**Wastani wako wa nyumbani uko juu sana.** Tafadhali mwone mhudumu wa afya "
              "ndani ya wiki hii, na uende na barua yako ya rufaa.",
    },
    "wk_urgent": {
        "en": "If any reading is 180/110 or higher, or you have chest pain, a severe "
              "headache, weakness on one side, confusion or trouble speaking, get care today.",
        "sw": "Kama kipimo chochote ni 180/110 au zaidi, au una maumivu ya kifua, kichwa "
              "kuuma sana, udhaifu upande mmoja, kuchanganyikiwa au shida ya kuongea, pata huduma leo.",
    },
    "wk_how": {"en": "How to do the 7-day check", "sw": "Jinsi ya kufanya upimaji wa siku 7"},
    "wk_how_body": {
        "en": "- **Morning:** within an hour of waking, after the toilet, before breakfast, "
              "tea or medicine.\n"
              "- **Evening:** before supper or before bed.\n"
              "- Sit quietly for 5 minutes, then take **2 readings, 1 minute apart**. Save both.\n"
              "- Use the same arm and the same machine every time.\n"
              "- If you take blood pressure medicine, keep taking it as prescribed.",
        "sw": "- **Asubuhi:** ndani ya saa moja baada ya kuamka, baada ya choo, kabla ya "
              "kifungua kinywa, chai au dawa.\n"
              "- **Jioni:** kabla ya chakula cha jioni au kabla ya kulala.\n"
              "- Kaa kimya dakika 5, kisha pima **mara 2, dakika 1 kati yake**. Hifadhi vyote viwili.\n"
              "- Tumia mkono ule ule na mashine ile ile kila mara.\n"
              "- Kama unatumia dawa ya shinikizo la damu, endelea kuimeza kama ulivyoandikiwa.",
    },
    "wk_reason_high": {
        "en": "7-day home blood pressure average of {sys}/{dia} mmHg (home threshold for "
              "high blood pressure: 135/85). Please confirm and advise.",
        "sw": "Wastani wa siku 7 wa shinikizo la damu nyumbani ni {sys}/{dia} mmHg (kiwango "
              "cha nyumbani cha shinikizo la juu: 135/85). Tafadhali thibitisha na ushauri.",
    },
    "wk_reason_review": {
        "en": "Home blood pressure readings for review.",
        "sw": "Vipimo vya shinikizo la damu vya nyumbani kwa ajili ya kukaguliwa.",
    },
})


def compute(df):
    """Work out the 7-day check from saved readings (a tracker data frame)."""
    now = i18n.local_now()
    first_day = (now - timedelta(days=6)).date()
    bp = df.dropna(subset=["systolic", "diastolic"]) if not df.empty else df
    week = bp[bp["taken_at"].dt.date >= first_day] if not bp.empty else bp

    days = []
    for i in range(7):
        day = first_day + timedelta(days=i)
        rows = week[week["taken_at"].dt.date == day] if not week.empty else week
        hours = rows["taken_at"].dt.hour if not rows.empty else []
        days.append({
            "date": day,
            "morning": int(sum(1 for h in hours if h < 12)),
            "evening": int(sum(1 for h in hours if h >= 12)),
        })

    result = {"days": days, "n": len(week), "days_done": sum(1 for d in days if d["morning"] or d["evening"])}
    if week.empty:
        result["status"] = "empty"
        return result

    start = week["taken_at"].dt.date.min()
    used = week[week["taken_at"].dt.date > start]
    result["used"] = len(used)
    if result["days_done"] < MIN_DAYS or len(used) < MIN_READINGS:
        result["status"] = "in_progress"
        return result

    sys_avg, dia_avg = round(used["systolic"].mean()), round(used["diastolic"].mean())
    if sys_avg >= 160 or dia_avg >= 100:
        level = "very_high"
    elif sys_avg >= HOME_HIGH[0] or dia_avg >= HOME_HIGH[1]:
        level = "high"
    elif sys_avg >= HOME_NORMAL[0] or dia_avg >= HOME_NORMAL[1]:
        level = "border"
    else:
        level = "normal"
    result.update(status="done", sys=sys_avg, dia=dia_avg, level=level,
                  days_used=used["taken_at"].dt.date.nunique())
    return result


def _strip(days):
    """Seven small day boxes with morning/evening dots."""
    cells = []
    for d in days:
        dot = lambda n: ("●" * min(n, 2)) if n else "○"
        cells.append(f"""<div style="flex:1;min-width:0;text-align:center;border:1px solid #DCE5E2;
            border-radius:10px;padding:6px 2px;background:#fff;font-family:sans-serif">
            <div style="font-size:11px;color:#5B6B68">{d['date']:%d/%m}</div>
            <div style="font-size:13px;color:#2F7D6D;letter-spacing:1px" title="{t('wk_morning')}">☀ {dot(d['morning'])}</div>
            <div style="font-size:13px;color:#2F7D6D;letter-spacing:1px" title="{t('wk_evening')}">☾ {dot(d['evening'])}</div>
            </div>""")
    return f'<div style="display:flex;gap:6px;margin:6px 0 4px">{"".join(cells)}</div>'


def render(df, owner_name):
    st.subheader(t("wk_title"))
    st.write(t("wk_intro"))
    with st.expander(t("wk_how")):
        st.markdown(t("wk_how_body"))

    week = compute(df)
    st.html(_strip(week["days"]))
    st.caption(t("wk_progress", days=week["days_done"], n=week["n"]))

    if week["status"] != "done":
        st.info(t("wk_keep_going"))
        reason = t("wk_reason_review")
    else:
        st.metric(t("wk_result"), f"{week['sys']}/{week['dia']} mmHg")
        st.caption(t("wk_based_on", n=week["used"], days=week["days_used"]))
        box = {"normal": st.success, "border": st.info, "high": st.warning, "very_high": st.error}
        box[week["level"]](t("wk_" + week["level"]))
        reason = (t("wk_reason_high", sys=week["sys"], dia=week["dia"])
                  if week["level"] in ("high", "very_high") else t("wk_reason_review"))
    st.caption(t("wk_urgent"))

    share.whatsapp_button(t("sh_week", url=share.APP_URL))
    if not df.empty:
        referral.download_button(
            "bp", owner_name, reason, readings=df,
            average=(week["sys"], week["dia"], week["used"]) if week["status"] == "done" else None,
            key="ref_bp",
        )
