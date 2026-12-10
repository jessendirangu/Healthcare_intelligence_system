"""Referral note: a one-page summary a person can show at a clinic.

It is a small, self-contained web page (HTML file). It opens on any phone or
computer without the internet, can be shown on screen at the clinic, and has a
Print button. Nothing is stored: the note is made on the spot and downloaded.

Two kinds:
- "bp": from the tracker, with home readings and the 7-day average
- "danger": from the danger-signs check, with the signs that were ticked
"""

import html
from datetime import timedelta

import pandas as pd
import streamlit as st

import i18n
import logo
from i18n import t

i18n.register({
    "rf_button": {"en": "Download referral note", "sw": "Pakua barua ya rufaa"},
    "rf_help": {
        "en": "A one-page summary to show a health worker. Open it on your phone at the "
              "clinic, or print it.",
        "sw": "Muhtasari wa ukurasa mmoja wa kumwonyesha mhudumu wa afya. Ufungue kwenye "
              "simu yako ukiwa kliniki, au uuchapishe.",
    },
    "rf_title": {"en": "Referral note", "sw": "Barua ya rufaa"},
    "rf_kind_bp": {"en": "Home blood pressure", "sw": "Shinikizo la damu nyumbani"},
    "rf_kind_danger": {"en": "Danger signs check", "sw": "Ukaguzi wa dalili za hatari"},
    "rf_person": {"en": "Person", "sw": "Mhusika"},
    "rf_name": {"en": "Name", "sw": "Jina"},
    "rf_age": {"en": "Age", "sw": "Umri"},
    "rf_phone": {"en": "Phone", "sw": "Simu"},
    "rf_date": {"en": "Date", "sw": "Tarehe"},
    "rf_reason": {"en": "Reason for referral", "sw": "Sababu ya rufaa"},
    "rf_urgency": {"en": "Urgency", "sw": "Uharaka"},
    "rf_readings": {"en": "Home readings (last 14 days)", "sw": "Vipimo vya nyumbani (siku 14 zilizopita)"},
    "rf_when": {"en": "Date and time", "sw": "Tarehe na saa"},
    "rf_bp": {"en": "Blood pressure", "sw": "Shinikizo la damu"},
    "rf_pulse": {"en": "Pulse", "sw": "Mapigo"},
    "rf_sugar": {"en": "Sugar (mmol/L)", "sw": "Sukari (mmol/L)"},
    "rf_average": {
        "en": "7-day home average: {sys}/{dia} mmHg ({n} readings, first day not counted)",
        "sw": "Wastani wa siku 7 nyumbani: {sys}/{dia} mmHg (vipimo {n}, siku ya kwanza haihesabiwi)",
    },
    "rf_signs": {"en": "Signs seen", "sw": "Dalili zilizoonekana"},
    "rf_for_hw": {"en": "For the health worker", "sw": "Kwa mhudumu wa afya"},
    "rf_findings": {"en": "Findings", "sw": "Matokeo"},
    "rf_action": {"en": "Action taken", "sw": "Hatua zilizochukuliwa"},
    "rf_sign": {"en": "Name, facility and signature", "sw": "Jina, kituo na sahihi"},
    "rf_print": {"en": "Print", "sw": "Chapisha"},
    "rf_note": {
        "en": "These readings were taken at home and entered into a self-monitoring tool. "
              "They have not been checked by a clinician. This note is not a diagnosis.",
        "sw": "Vipimo hivi vilichukuliwa nyumbani na kuwekwa kwenye zana ya kujifuatilia. "
              "Havijakaguliwa na mtaalamu wa afya. Barua hii si utambuzi.",
    },
    "rf_tap_edit": {"en": "(tap to edit)", "sw": "(gusa kubadilisha)"},
})


def _readings_table(df):
    if df is None or df.empty:
        return ""
    since = i18n.local_now() - timedelta(days=14)
    recent = df[df["taken_at"] >= since].sort_values("taken_at", ascending=False).head(30)
    if recent.empty:
        return ""
    rows = []
    for r in recent.itertuples():
        bp = f"{int(r.systolic)}/{int(r.diastolic)}" if pd.notna(r.systolic) and pd.notna(r.diastolic) else ""
        pulse = str(int(r.pulse)) if pd.notna(r.pulse) else ""
        sugar = f"{r.glucose_mmol:g}" if pd.notna(r.glucose_mmol) else ""
        rows.append(f"<tr><td>{i18n.short_datetime(r.taken_at)}</td><td>{bp}</td>"
                    f"<td>{pulse}</td><td>{sugar}</td></tr>")
    return f"""<h3>{t('rf_readings')}</h3>
      <table><tr><th>{t('rf_when')}</th><th>{t('rf_bp')}</th><th>{t('rf_pulse')}</th>
      <th>{t('rf_sugar')}</th></tr>{''.join(rows)}</table>"""


def build_html(kind, name, reason, readings=None, average=None, signs=(), urgency=None):
    """The referral note as a complete HTML page (a string)."""
    esc = html.escape
    today = i18n.long_date(i18n.local_now())
    avg = (f"<p class='avg'>{t('rf_average', sys=average[0], dia=average[1], n=average[2])}</p>"
           if average else "")
    signs_html = (f"<h3>{t('rf_signs')}</h3><ul>" + "".join(f"<li>{esc(s)}</li>" for s in signs) + "</ul>"
                  if signs else "")
    urgent = f"<p class='urgent'><b>{t('rf_urgency')}:</b> {esc(urgency)}</p>" if urgency else ""
    return f"""<!DOCTYPE html>
<html lang="{i18n.lang()}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t('rf_title')} · Healthcare Intelligence System</title>
<style>
  body {{ font-family: Arial, Helvetica, sans-serif; color: #1F2D2B; max-width: 720px;
         margin: 0 auto; padding: 20px; line-height: 1.45; }}
  header {{ display: flex; align-items: center; gap: 12px; border-bottom: 3px solid #2F7D6D;
           padding-bottom: 12px; }}
  header .name {{ font-weight: 700; font-size: 17px; }}
  header .sub {{ color: #5B6B68; font-size: 13px; }}
  h1 {{ font-size: 22px; margin: 18px 0 2px; }}
  h3 {{ font-size: 15px; margin: 18px 0 6px; color: #2F7D6D; text-transform: uppercase;
       letter-spacing: .04em; }}
  .kind {{ color: #5B6B68; margin: 0 0 8px; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px 18px; }}
  .field {{ border-bottom: 1px solid #C9D6D2; padding: 4px 0; min-height: 22px; }}
  .field span {{ color: #5B6B68; font-size: 12px; display: block; }}
  [contenteditable] {{ outline: none; }}
  .reason {{ background: #F1F7F5; border-left: 4px solid #2F7D6D; padding: 10px 12px; }}
  .urgent {{ background: #FDF1EF; border-left: 4px solid #C0392B; padding: 10px 12px; }}
  .avg {{ font-weight: 700; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
  th, td {{ text-align: left; padding: 5px 6px; border-bottom: 1px solid #E3EAE8; }}
  th {{ background: #F1F7F5; }}
  .line {{ border-bottom: 1px solid #9FB3AE; height: 30px; }}
  .note {{ font-size: 12px; color: #5B6B68; margin-top: 22px; }}
  button {{ background: #2F7D6D; color: #fff; border: 0; border-radius: 8px; padding: 10px 18px;
           font-size: 15px; margin-top: 16px; cursor: pointer; }}
  @media print {{ button, .edit {{ display: none; }} body {{ padding: 0; }} }}
</style></head><body>
<header>{logo.mark(42)}<div><div class="name">Healthcare Intelligence System</div>
  <div class="sub">{today}</div></div></header>

<h1>{t('rf_title')}</h1>
<p class="kind">{t('rf_kind_' + kind)}</p>

<h3>{t('rf_person')}</h3>
<div class="grid">
  <div class="field"><span>{t('rf_name')} <i class="edit">{t('rf_tap_edit')}</i></span>
    <div contenteditable="true">{esc(name or '')}</div></div>
  <div class="field"><span>{t('rf_date')}</span>{today}</div>
  <div class="field"><span>{t('rf_age')} <i class="edit">{t('rf_tap_edit')}</i></span>
    <div contenteditable="true"></div></div>
  <div class="field"><span>{t('rf_phone')} <i class="edit">{t('rf_tap_edit')}</i></span>
    <div contenteditable="true"></div></div>
</div>

<h3>{t('rf_reason')}</h3>
<div class="reason">{esc(reason)}</div>
{urgent}
{signs_html}
{avg}
{_readings_table(readings)}

<h3>{t('rf_for_hw')}</h3>
<div class="field"><span>{t('rf_findings')}</span><div class="line"></div><div class="line"></div></div>
<div class="field"><span>{t('rf_action')}</span><div class="line"></div><div class="line"></div></div>
<div class="field"><span>{t('rf_sign')}</span><div class="line"></div></div>

<p class="note">{t('rf_note')}</p>
<button onclick="window.print()">{t('rf_print')}</button>
</body></html>"""


def download_button(kind, name, reason, readings=None, average=None, signs=(), urgency=None, key=None):
    """A button that downloads the referral note."""
    page = build_html(kind, name, reason, readings, average, signs, urgency)
    stamp = i18n.local_now().strftime("%Y-%m-%d")
    st.download_button(
        t("rf_button"), page.encode("utf-8"), file_name=f"referral_note_{stamp}.html",
        mime="text/html", icon=":material/description:", key=key, on_click="ignore",
        help=t("rf_help"),
    )
