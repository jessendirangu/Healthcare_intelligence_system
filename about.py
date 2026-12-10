"""About, FAQ and Contact.

Shown as its own page after sign-in, and as a short expander on the welcome
page so visitors can read it before creating an account.
"""

import streamlit as st

import i18n
from account import CONTACT_EMAIL
from i18n import t

i18n.register({
    "page_about": {"en": "About, FAQ and contact", "sw": "Kuhusu, maswali na mawasiliano"},
    "ab_title": {"en": "About this website", "sw": "Kuhusu tovuti hii"},
    "ab_tab_about": {"en": "About", "sw": "Kuhusu"},
    "ab_tab_faq": {"en": "Questions", "sw": "Maswali"},
    "ab_tab_contact": {"en": "Contact", "sw": "Mawasiliano"},
    "ab_intro_expander": {"en": "About, questions and contact", "sw": "Kuhusu, maswali na mawasiliano"},
    "ab_about": {
        "en": "The Healthcare Intelligence System is a free health website in English and "
              "Kiswahili. It helps people in Kenya notice danger signs, keep track of their blood "
              "pressure, and know when it's time to see a health worker. It also helps Community "
              "Health Promoters (CHPs) follow up the households they serve.\n\n"
              "It was built by Jesse Kigo Ndirangu, a Registered Nurse trained in community health "
              "nursing at Kenya Medical Training College, after meeting many patients who found out "
              "about high blood pressure too late.\n\n"
              "**Status:** a pilot version, being tested with real users. Feedback is very welcome.",
        "sw": "Healthcare Intelligence System ni tovuti ya afya ya bure kwa Kiingereza na Kiswahili. "
              "Inasaidia watu Kenya kutambua dalili za hatari, kufuatilia shinikizo la damu, na kujua "
              "wakati wa kumwona mhudumu wa afya. Pia inawasaidia Wahamasishaji wa Afya ya Jamii (CHP) "
              "kufuatilia kaya wanazohudumia.\n\n"
              "Imetengenezwa na Jesse Kigo Ndirangu, Muuguzi Aliyesajiliwa aliyesomea uuguzi wa afya "
              "ya jamii katika Chuo cha Mafunzo ya Matibabu Kenya (KMTC), baada ya kukutana na wagonjwa "
              "wengi waliogundua shinikizo la juu la damu wakiwa wamechelewa.\n\n"
              "**Hali:** toleo la majaribio, linajaribiwa na watumiaji halisi. Maoni yanakaribishwa sana.",
    },
    "ab_based_on": {"en": "What the advice is based on", "sw": "Ushauri unatokana na nini"},
    "ab_sources": {
        "en": "- **Danger signs in children:** WHO Integrated Management of Childhood Illness (IMCI)\n"
              "- **Blood pressure levels:** International Society of Hypertension (ISH) 2020 guideline\n"
              "- **7-day home check:** European Society of Hypertension home blood pressure "
              "monitoring recommendations (2021)\n"
              "- **Diabetes risk:** the Finnish Diabetes Risk Score (FINDRISC)\n"
              "- **Blood sugar and salt:** World Health Organization (WHO)\n"
              "- **Child arm measurement (MUAC):** WHO cut-offs for malnutrition\n"
              "- **Kenya figures:** Kenya STEPwise Survey 2015",
        "sw": "- **Dalili za hatari kwa watoto:** WHO, Usimamizi Jumuishi wa Magonjwa ya Watoto (IMCI)\n"
              "- **Viwango vya shinikizo la damu:** Mwongozo wa ISH wa mwaka 2020\n"
              "- **Upimaji wa siku 7 nyumbani:** Mapendekezo ya European Society of Hypertension (2021)\n"
              "- **Hatari ya kisukari:** Kipimo cha FINDRISC\n"
              "- **Sukari kwenye damu na chumvi:** Shirika la Afya Duniani (WHO)\n"
              "- **Kupima mkono wa mtoto (MUAC):** Viwango vya WHO vya utapiamlo\n"
              "- **Takwimu za Kenya:** Utafiti wa STEPwise Kenya 2015",
    },
    "ab_contact": {
        "en": "Questions, problems or ideas? Email **{email}**. We usually reply within a few days.\n\n"
              "You can also tap 👍 or 👎 at the bottom of any page to tell us whether it helped "
              "(this is anonymous).\n\n"
              "**This website cannot give emergency help.** In an emergency in Kenya call **999** or "
              "**112** (free), or Kenya Red Cross **1199**.",
        "sw": "Una maswali, matatizo au mawazo? Tuma barua pepe kwa **{email}**. Kwa kawaida tunajibu "
              "ndani ya siku chache.\n\n"
              "Unaweza pia kugusa 👍 au 👎 chini ya ukurasa wowote kutuambia kama umesaidia "
              "(bila kujulikana).\n\n"
              "**Tovuti hii haiwezi kutoa msaada wa dharura.** Wakati wa dharura Kenya piga **999** au "
              "**112** (bure), au Kenya Red Cross **1199**.",
    },
})

FAQ = [
    ("Is it free?", "Is it free?",
     "Yes. Everything on the website is free, and there are no adverts.",
     "Je, ni bure?",
     "Ndiyo. Kila kitu kwenye tovuti ni bure, na hakuna matangazo."),
    ("diagnosis",
     "Does it diagnose me?",
     "No. It gives general guidance and helps you decide when to see a health worker. Only a "
     "health worker can diagnose high blood pressure, diabetes or any other condition.",
     "Je, inanipa utambuzi?",
     "Hapana. Inatoa mwongozo wa jumla na kukusaidia kuamua wakati wa kumwona mhudumu wa afya. "
     "Ni mhudumu wa afya pekee anayeweza kutambua shinikizo la juu la damu, kisukari au ugonjwa mwingine."),
    ("machine",
     "Do I need a blood pressure machine?",
     "No. Danger signs, the diabetes risk check, counting a pulse or a child's breathing, and the "
     "health guides all work without any equipment. A machine is only needed for the blood "
     "pressure tracker.",
     "Je, ninahitaji mashine ya kupima shinikizo la damu?",
     "Hapana. Dalili za hatari, kupima hatari ya kisukari, kuhesabu mapigo au pumzi za mtoto, na "
     "miongozo ya afya vyote vinafanya kazi bila kifaa. Mashine inahitajika tu kwa kifuatilia "
     "shinikizo la damu."),
    ("who_sees",
     "Who can see my health information?",
     "You can. If a CHP records readings for your household on a home visit, that CHP can see "
     "those readings. The administrator can access data only to run and protect the service. "
     "Statistics are only ever shared without names. Details are in My account & privacy.",
     "Nani anaweza kuona taarifa zangu za afya?",
     "Wewe. Kama CHP anaweka vipimo vya kaya yako wakati wa kutembelea nyumbani, CHP huyo anaweza "
     "kuona vipimo hivyo. Msimamizi anaweza kufikia data tu ili kuendesha na kulinda huduma. "
     "Takwimu hushirikiwa bila majina kila mara. Maelezo yako kwenye Akaunti yangu na faragha."),
    ("where",
     "Where is my data stored?",
     "On secure servers in Ireland (European Union), sent over encrypted connections. Your "
     "password is never stored, only a scrambled version of it.",
     "Data yangu inahifadhiwa wapi?",
     "Kwenye seva salama nchini Ireland (Umoja wa Ulaya), ikitumwa kwa njia iliyosimbwa. Nenosiri "
     "lako halihifadhiwi kamwe, ni toleo lililochanganywa tu."),
    ("delete",
     "Can I delete my account?",
     "Yes. Go to My account & privacy, then Delete my account. You can download a copy of your "
     "data first.",
     "Je, ninaweza kufuta akaunti yangu?",
     "Ndiyo. Nenda Akaunti yangu na faragha, kisha Futa akaunti yangu. Unaweza kupakua nakala ya "
     "data yako kwanza."),
    ("emergency",
     "What if the result says go to emergency?",
     "Go now. Don't wait to check again. Call 999 or 112 (free) if you need an ambulance, and take "
     "the referral note if you can.",
     "Je, kama matokeo yanasema nenda dharura?",
     "Nenda sasa. Usisubiri kupima tena. Piga 999 au 112 (bure) kama unahitaji gari la wagonjwa, "
     "na uende na barua ya rufaa kama unaweza."),
    ("offline",
     "Does it work without internet?",
     "You need internet to use the website. A referral note you have downloaded opens on your "
     "phone without internet.",
     "Je, inafanya kazi bila intaneti?",
     "Unahitaji intaneti kutumia tovuti. Barua ya rufaa uliyopakua inafunguka kwenye simu yako "
     "bila intaneti."),
    ("who_made",
     "Who made it?",
     "Jesse Kigo Ndirangu, a Registered Nurse in Kenya. It is an independent project and is not "
     "run by the government or a company.",
     "Nani aliitengeneza?",
     "Jesse Kigo Ndirangu, Muuguzi Aliyesajiliwa Kenya. Ni mradi huru, hauendeshwi na serikali wala kampuni."),
]


def _faq():
    sw = i18n.lang() == "sw"
    for _, q_en, a_en, q_sw, a_sw in FAQ:
        with st.expander(q_sw if sw else q_en):
            st.write(a_sw if sw else a_en)


def render(compact=False):
    """Full page, or (compact=True) the version inside the welcome page's expander."""
    if not compact:
        st.header(t("ab_title"))
    about, faq, contact = st.tabs([t("ab_tab_about"), t("ab_tab_faq"), t("ab_tab_contact")])
    with about:
        st.markdown(t("ab_about"))
        st.markdown(f"**{t('ab_based_on')}**")
        st.markdown(t("ab_sources"))
    with faq:
        _faq()
    with contact:
        st.markdown(t("ab_contact", email=CONTACT_EMAIL))
