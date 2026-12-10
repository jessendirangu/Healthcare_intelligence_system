"""'Share on WhatsApp' buttons.

They open WhatsApp (app or web) with a short message already typed; the person
chooses who to send it to. Nothing is sent automatically and no health data
leaves the site unless the person decides to share it.
"""

from urllib.parse import quote

import streamlit as st

import i18n
from i18n import t

APP_URL = "https://jesse-healthcare.streamlit.app"

i18n.register({
    "sh_button": {"en": "Share on WhatsApp", "sw": "Shiriki kwa WhatsApp"},
    "sh_app": {
        "en": "Free health tool in English and Kiswahili, made by a Kenyan nurse: check danger "
              "signs, track your blood pressure and know when to see a health worker. {url}",
        "sw": "Zana ya afya ya bure kwa Kiingereza na Kiswahili, imetengenezwa na muuguzi Mkenya: "
              "angalia dalili za hatari, fuatilia shinikizo la damu na ujue wakati wa kumwona "
              "mhudumu wa afya. {url}",
    },
    "sh_guide": {
        "en": "Read about {name} (causes, symptoms, treatment and prevention) in English and "
              "Kiswahili, free: {url}",
        "sw": "Soma kuhusu {name} (visababishi, dalili, matibabu na kinga) kwa Kiingereza na "
              "Kiswahili, bure: {url}",
    },
    "sh_danger": {
        "en": "Danger signs check: {result}. Check the danger signs for adults, pregnant women "
              "and children here, free: {url}",
        "sw": "Ukaguzi wa dalili za hatari: {result}. Angalia dalili za hatari kwa watu wazima, "
              "wajawazito na watoto hapa, bure: {url}",
    },
    "sh_week": {
        "en": "I'm checking my blood pressure at home for 7 days with this free tool. You can "
              "too: {url}",
        "sw": "Ninapima shinikizo langu la damu nyumbani kwa siku 7 kwa zana hii ya bure. Nawe "
              "unaweza: {url}",
    },
})


def whatsapp_button(message, key=None, sidebar=False):
    link = f"https://wa.me/?text={quote(message)}"
    where = st.sidebar if sidebar else st
    where.link_button(t("sh_button"), link, icon=":material/share:", width="stretch" if sidebar else "content")


def app_message():
    return t("sh_app", url=APP_URL)
