import streamlit as st
import sqlite3
import pandas as pd
from gtts import gTTS
import base64
import io
import random

# --- 1. DATABASE & CONFIG ---
st.set_page_config(page_title="SHANU TECH LAB", layout="wide")
conn = sqlite3.connect('shanu_mission_pro.db', check_same_thread=False)
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS players (mobile TEXT PRIMARY KEY, name TEXT, score INTEGER)')
conn.commit()

ADMIN_MOBILE = "9978619100"

# --- 2. THE MEGA QUESTION BANK (150 QUESTIONS) ---

# --- CAT 1: Logic & Vision (50 Qs) ---
logic_qs = [
    {"q": "यदि 1=5, 2=25, 3=125, 4=625, तो 5=?", "opts": ["A) 3125", "B) 5", "C) 1", "D) 25"], "ans": "5"},
    {"q": "बाइनरी में 101 + 011 क्या होगा?", "opts": ["A) 112", "B) 1000", "C) 110", "D) 1011"], "ans": "1000"},
    {"q": "लूप 10 बार चलता है। हर बार +5 और -2 होता है। 0 से अंत में क्या मिलेगा?", "opts": ["A) 30", "B) 50", "C) 20", "D) 70"], "ans": "30"},
    {"q": "अगली संख्या क्या है: 2, 9, 28, 65, ?", "opts": ["A) 126", "B) 102", "C) 82", "D) 120"], "ans": "126"},
    {"q": "पायथन में 'शेषफल' (Remainder) के लिए कौन सा चिन्ह है?", "opts": ["A) /", "B) //", "C) %", "D) ^"], "ans": "%"},
    {"q": "यदि 'APPLE' 50 है, तो 'GO' क्या होगा?", "opts": ["A) 20", "B) 22", "C) 15", "D) 7"], "ans": "22"},
    {"q": "3 बिल्ली 3 चूहे 3 मिनट में मारती हैं, तो 100 बिल्ली 100 चूहे कितनी देर में?", "opts": ["A) 100 min", "B) 3 min", "C) 300 min", "D) 1 min"], "ans": "3 min"},
    {"q": "यदि कल रविवार नहीं है, तो परसों क्या नहीं था?", "opts": ["A) Friday", "B) Saturday", "C) Thursday", "D) Monday"], "ans": "Friday"},
    {"q": "कोडिंग में '!' चिन्ह का मतलब क्या है?", "opts": ["A) Important", "B) Not", "C) End", "D) Start"], "ans": "Not"},
    {"q": "2 की पावर 2 की पावर 2 (2^2^2) क्या है?", "opts": ["A) 8", "B) 16", "C) 4", "D) 64"], "ans": "16"},
    {"q": "जो मिनट में एक बार, मोमेंट में दो बार, पर हज़ार साल में कभी नहीं आता?", "opts": ["A) M", "B) T", "C) Time", "D) Year"], "ans": "M"},
    {"q": "1 किलो लोहा और 1 किलो रुई में कौन भारी है?", "opts": ["A) Iron", "B) Cotton", "C) Both Equal", "D) None"], "ans": "Both Equal"},
    {"q": "डॉक्टर ने 3 गोली दी, हर आधे घंटे में एक खानी है। गोलियां कितनी देर चलेंगी?", "opts": ["A) 1.5 Hour", "B) 1 Hour", "C) 30 Min", "D) 2 Hour"], "ans": "1 Hour"},
    {"q": "किसके पास चाबियां (Keys) हैं पर ताला नहीं खोल सकता?", "opts": ["A) Locksmith", "B) Keyboard", "C) Car", "D) Door"], "ans": "Keyboard"},
    {"q": "यदि x=5, y=10, तो x + y * 2 क्या होगा?", "opts": ["A) 30", "B) 25", "C) 20", "D) 15"], "ans": "25"},
    {"q": "एक वृत्त (Circle) में कुल कितने डिग्री होते हैं?", "opts": ["A) 180", "B) 90", "C) 360", "D) 270"], "ans": "360"},
    {"q": "कोने में रहकर पूरी दुनिया कौन घूमता है?", "opts": ["A) Stamp", "B) Coin", "C) Bird", "D) Wind"], "ans": "Stamp"},
    {"q": "यदि 5+3=28 और 9+1=810, तो 7+2=?", "opts": ["A) 59", "B) 95", "C) 14", "D) 9"], "ans": "59"},
    {"q": "कितने महीनों में 28 दिन होते हैं?", "opts": ["A) 1", "B) 6", "C) 12", "D) 0"], "ans": "12"},
    {"q": "किसी भी संख्या को 0 से गुणा करने पर क्या मिलता है?", "opts": ["A) Number", "B) 1", "C) 0", "D) Inf"], "ans": "0"},
    {"q": "1 बाइट (Byte) में कितने बिट्स होते हैं?", "opts": ["A) 4", "B) 8", "C) 16", "D) 1024"], "ans": "8"},
    {"q": "दादा, दो पिता और दो बेटे फिल्म देखने गए। कितनी टिकट चाहिए?", "opts": ["A) 5", "B) 4", "C) 3", "D) 2"], "ans": "3"},
    {"q": "सूखने पर क्या गीला हो जाता है?", "opts": ["A) Ice", "B) Towel", "C) Water", "D) Rain"], "ans": "Towel"},
    {"q": "अलग कौन है: Java, C++, Netflix, Python?", "opts": ["A) Java", "B) C++", "C) Netflix", "D) Python"], "ans": "Netflix"},
    {"q": "144 का वर्गमूल (Square Root) क्या है?", "opts": ["A) 14", "B) 12", "C) 10", "D) 16"], "ans": "12"},
    {"q": "बोतल की गर्दन होती है पर सिर नहीं, क्या है?", "opts": ["A) Snake", "B) Bottle", "C) Shirt", "D) Guitar"], "ans": "Bottle"},
    {"q": "रैम (RAM) का पूरा नाम क्या है?", "opts": ["A) Read", "B) Random", "C) Real", "D) Run"], "ans": "Random"},
    {"q": "कौन तेज़ है: प्रकाश (Light) या ध्वनि (Sound)?", "opts": ["A) Sound", "B) Light", "C) Equal", "D) Plane"], "ans": "Light"},
    {"q": "दुनिया में कुल कितने महाद्वीप (Continents) हैं?", "opts": ["A) 5", "B) 6", "C) 7", "D) 8"], "ans": "7"},
    {"q": "रेस में दूसरे नंबर वाले को पीछे छोड़ा, तो आप किस नंबर पर हो?", "opts": ["A) 1st", "B) 2nd", "C) 3rd", "D) Last"], "ans": "2nd"},
    {"q": "10 की पावर 3 (10^3) क्या है?", "opts": ["A) 100", "B) 1000", "C) 30", "D) 300"], "ans": "1000"},
    {"q": "WWW का पूरा नाम क्या है?", "opts": ["A) World Wide Web", "B) Web World", "C) Wide Web", "D) World Web Wide"], "ans": "World Wide Web"},
    {"q": "हेक्सागन (Hexagon) में कितनी भुजाएं होती हैं?", "opts": ["A) 5", "B) 6", "C) 8", "D) 4"], "ans": "6"},
    {"q": "सबसे छोटी अभाज्य संख्या (Prime Number) कौन सी है?", "opts": ["A) 1", "B) 0", "C) 2", "D) 3"], "ans": "2"},
    {"q": "यदि A=1, B=2, तो CAT का मान क्या है?", "opts": ["A) 20", "B) 24", "C) 22", "D) 25"], "ans": "24"},
    {"q": "कोडिंग में '!=' चिन्ह का क्या मतलब है?", "opts": ["A) Equal", "B) Not Equal", "C) Greater", "D) Less"], "ans": "Not Equal"},
    {"q": "सुई के पास आँख है पर देख नहीं सकती, क्यों?", "opts": ["A) Needle", "B) Potato", "C) Storm", "D) Thread"], "ans": "Needle"},
    {"q": "2 + 2 / 2 का मान क्या होगा?", "opts": ["A) 2", "B) 3", "C) 4", "D) 1"], "ans": "3"},
    {"q": "सॉफ्टवेयर में 'बग' (Bug) का क्या मतलब है?", "opts": ["A) Insect", "B) Error", "C) Feature", "D) Code"], "ans": "Error"},
    {"q": "कल मंगलवार है, तो परसों क्या दिन था?", "opts": ["A) Sunday", "B) Saturday", "C) Monday", "D) Friday"], "ans": "Saturday"},
    {"q": "दाएं हाथ में पकड़ सकते हो पर बाएं में नहीं, क्या है?", "opts": ["A) Pen", "B) Left Elbow", "C) Phone", "D) Key"], "ans": "Left Elbow"},
    {"q": "इंद्रधनुष (Rainbow) में कुल कितने रंग होते हैं?", "opts": ["A) 5", "B) 6", "C) 7", "D) 8"], "ans": "7"},
    {"q": "0 सम (Even) संख्या है या विषम (Odd)?", "opts": ["A) Even", "B) Odd", "C) Both", "D) Neither"], "ans": "Even"},
    {"q": "गूगल (Google) क्या है?", "opts": ["A) Social", "B) Search Engine", "C) Chat", "D) Game"], "ans": "Search Engine"},
    {"q": "कंप्यूटर का दिल और दिमाग किसे कहते हैं?", "opts": ["A) Monitor", "B) Mouse", "C) CPU", "D) RAM"], "ans": "CPU"},
    {"q": "1 MB में कितने KB होते हैं?", "opts": ["A) 1000", "B) 1024", "C) 512", "D) 2048"], "ans": "1024"},
    {"q": "इंसानों की तरह सोचने वाली मशीन को क्या कहते हैं?", "opts": ["A) OS", "B) AI", "C) Calculator", "D) TV"], "ans": "AI"},
    {"q": "यदि x^2 = 100, तो x क्या है?", "opts": ["A) 10", "B) 50", "C) 20", "D) 100"], "ans": "10"},
    {"q": "HTML में 'br' टैग का क्या काम है?", "opts": ["A) Bold", "B) Line Break", "C) Blue Color", "D) Border"], "ans": "Line Break"},
    {"q": "शानू की लैब का असली 'Boss' कौन है?", "opts": ["A) Vicky", "B) Shanu", "C) PC", "D) Net"], "ans": "Shanu"}
]

# --- CAT 2: Metric Topper (50 Qs) ---
metric_qs = [
    {"q": "HCF of smallest prime and composite? (सबसे छोटी अभाज्य और भाज्य का HCF?)", "opts": ["A) 1", "B) 2", "C) 4", "D) 8"], "ans": "2"},
    {"q": "If sin A = 3/4, then cos A is? (यदि sin A = 3/4, तो cos A क्या है?)", "opts": ["A) 4/3", "B) √7/4", "C) 7/4", "D) 1/2"], "ans": "√7/4"},
    {"q": "Non-metal which is liquid? (वह अधातु जो तरल होती है?)", "opts": ["A) Mercury", "B) Bromine", "C) Chlorine", "D) Iodine"], "ans": "Bromine"},
    {"q": "SI unit of Electric Power? (विद्युत शक्ति का SI मात्रक?)", "opts": ["A) Watt", "B) Joule", "C) Ampere", "D) Ohm"], "ans": "Watt"},
    {"q": "Which part of brain controls Blood Pressure? (रक्तचाप का नियंत्रण?)", "opts": ["A) Cerebrum", "B) Medulla", "C) Pons", "D) Midbrain"], "ans": "Medulla"},
    {"q": "Roots if D = 0? (यदि D = 0 हो, तो मूल क्या होंगे?)", "opts": ["A) Equal", "B) Unequal", "C) Imaginary", "D) Zero"], "ans": "Equal"},
    {"q": "Acid in Tomato? (टमाटर में कौन सा अम्ल है?)", "opts": ["A) Citric", "B) Oxalic", "C) Tartaric", "D) Lactic"], "ans": "Oxalic"},
    {"q": "Power of lens with f=50cm? (50cm फोकस दूरी वाले लेंस की क्षमता?)", "opts": ["A) 1D", "B) 2D", "C) 0.5D", "D) 5D"], "ans": "2D"},
    {"q": "Mirror for rear-view in vehicles? (वाहनों में पीछे देखने का दर्पण?)", "opts": ["A) Concave", "B) Convex", "C) Plane", "D) Both"], "ans": "Convex"},
    {"q": "Common difference of AP: 5, 2, -1...? (सार्व अंतर क्या है?)", "opts": ["A) 3", "B) -3", "C) 2", "D) 7"], "ans": "-3"},
    {"q": "Distance of (3,4) from origin? ((3,4) की मूल बिंदु से दूरी?)", "opts": ["A) 3", "B) 4", "C) 5", "D) 7"], "ans": "5"},
    {"q": "Pure gold carats? (शुद्ध सोना कितने कैरेट का?)", "opts": ["A) 22", "B) 24", "C) 18", "D) 20"], "ans": "24"},
    {"q": "Ph of Neutral solution? (उदासीन विलयन का pH?)", "opts": ["A) 0", "B) 7", "C) 14", "D) 1"], "ans": "7"},
    {"q": "Smallest unit of life? (जीवन की सबसे छोटी इकाई?)", "opts": ["A) Tissue", "B) Organ", "C) Cell", "D) DNA"], "ans": "Cell"},
    {"q": "Sum of first 10 natural numbers? (प्रथम 10 प्राकृतिक संख्याओं का योग?)", "opts": ["A) 45", "B) 55", "C) 65", "D) 100"], "ans": "55"},
    {"q": "Gas in Chips packets? (चिप्स के पैकेट में कौन सी गैस?)", "opts": ["A) Oxygen", "B) Nitrogen", "C) Helium", "D) Hydrogen"], "ans": "Nitrogen"},
    {"q": "RI of Diamond? (हीरे का अपवर्तनांक?)", "opts": ["A) 1.5", "B) 1.33", "C) 2.42", "D) 1.0"], "ans": "2.42"},
    {"q": "Elevation angle if Height = Shadow? (यदि ऊँचाई = छाया, तो कोण?)", "opts": ["A) 30°", "B) 45°", "C) 60°", "D) 90°"], "ans": "45°"},
    {"q": "Insulin controls? (इंसुलिन क्या नियंत्रित करता है?)", "opts": ["A) Sugar", "B) BP", "C) Height", "D) Sleep"], "ans": "Sugar"},
    {"q": "Faces in a Cube? (घन में कितने फलक?)", "opts": ["A) 4", "B) 6", "C) 8", "D) 12"], "ans": "6"},
    {"q": "Formula of bleaching powder? (ब्लीचिंग पाउडर का सूत्र?)", "opts": ["A) CaO", "B) CaOCl2", "C) CaCO3", "D) Ca(OH)2"], "ans": "CaOCl2"},
    {"q": "Mirror formula? (दर्पण सूत्र?)", "opts": ["A) 1/v-1/u=1/f", "B) 1/v+1/u=1/f", "C) v+u=f", "D) f=R/2"], "ans": "1/v+1/u=1/f"},
    {"q": "tan 45° value? (tan 45° का मान?)", "opts": ["A) 0", "B) 1", "C) 1/√3", "D) √3"], "ans": "1"},
    {"q": "Light year unit of? (प्रकाश वर्ष मात्रक है?)", "opts": ["A) Time", "B) Distance", "C) Speed", "D) Mass"], "ans": "Distance"},
    {"q": "Acid in Ant sting? (चींटी के डंक में अम्ल?)", "opts": ["A) Citric", "B) Methanoic", "C) Acetic", "D) Oxalic"], "ans": "Methanoic"},
    {"q": "Volume of Sphere? (गोले का आयतन?)", "opts": ["A) πr²", "B) 4/3 πr³", "C) 2/3 πr³", "D) 4πr²"], "ans": "4/3 πr³"},
    {"q": "Xylem function? (जाइलम का कार्य?)", "opts": ["A) Food", "B) Water", "C) Oxygen", "D) Growth"], "ans": "Water"},
    {"q": "Element atomic number 11? (क्रमांक 11 वाला तत्व?)", "opts": ["A) Mg", "B) Na", "C) Al", "D) Ne"], "ans": "Na"},
    {"q": "Unit of Resistance? (प्रतिरोध का मात्रक?)", "opts": ["A) Volt", "B) Ohm", "C) Watt", "D) Amp"], "ans": "Ohm"},
    {"q": "Probability of sure event? (निश्चित घटना की प्रायिकता?)", "opts": ["A) 0", "B) 1", "C) 0.5", "D) -1"], "ans": "1"},
    {"q": "Vitamin C chemical name? (विटामिन सी का नाम?)", "opts": ["A) Retinol", "B) Ascorbic", "C) Calciferol", "D) Thiamine"], "ans": "Ascorbic"},
    {"q": "Largest gland? (सबसे बड़ी ग्रंथि?)", "opts": ["A) Pancreas", "B) Liver", "C) Thyroid", "D) Pituitary"], "ans": "Liver"},
    {"q": "Lens for Myopia? (निकट दृष्टि दोष का लेंस?)", "opts": ["A) Convex", "B) Concave", "C) Bi-focal", "D) Plane"], "ans": "Concave"},
    {"q": "Product of zeroes x²-5x+6? (गुणनफल क्या है?)", "opts": ["A) 5", "B) -5", "C) 6", "D) -6"], "ans": "6"},
    {"q": "Hardest substance? (सबसे कठोर पदार्थ?)", "opts": ["A) Iron", "B) Diamond", "C) Steel", "D) Gold"], "ans": "Diamond"},
    {"q": "Atomic mass Carbon? (कार्बन द्रव्यमान?)", "opts": ["A) 6", "B) 12", "C) 14", "D) 10"], "ans": "12"},
    {"q": "Device for Current? (धारा मापने का यंत्र?)", "opts": ["A) Voltmeter", "B) Ammeter", "C) Galvanometer", "D) Meter"], "ans": "Ammeter"},
    {"q": "Sum of triangle angles? (त्रिभुज के कोणों का योग?)", "opts": ["A) 90°", "B) 180°", "C) 360°", "D) 270°"], "ans": "180°"},
    {"q": "Main component CNG? (CNG का मुख्य घटक?)", "opts": ["A) Ethane", "B) Methane", "C) Butane", "D) Propane"], "ans": "Methane"},
    {"q": "Male part flower? (फूल का नर भाग?)", "opts": ["A) Sepal", "B) Petal", "C) Stamen", "D) Pistil"], "ans": "Stamen"},
    {"q": "Area of circle? (वृत्त का क्षेत्रफल?)", "opts": ["A) 2πr", "B) πr²", "C) πd", "D) 4πr²"], "ans": "πr²"},
    {"q": "Father of Genetics? (आनुवंशिकता के जनक?)", "opts": ["A) Darwin", "B) Mendel", "C) Einstein", "D) Newton"], "ans": "Mendel"},
    {"q": "Ph Acid Rain < ? (अम्ल वर्षा pH < ?)", "opts": ["A) 7", "B) 5.6", "C) 2", "D) 8"], "ans": "5.6"},
    {"q": "Red Planet? (लाल ग्रह?)", "opts": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"], "ans": "Mars"},
    {"q": "D of x²-4x+4=0? (D क्या है?)", "opts": ["A) 0", "B) 16", "C) 4", "D) 8"], "ans": "0"},
    {"q": "Ductile metal? (तन्य धातु?)", "opts": ["A) Silver", "B) Gold", "C) Copper", "D) Iron"], "ans": "Gold"},
    {"q": "Pythagoras triangle? (पाइथागोरस त्रिभुज?)", "opts": ["A) Acute", "B) Right", "C) Obtuse", "D) Equal"], "ans": "Right"},
    {"q": "Glucose formula? (ग्लूकोज सूत्र?)", "opts": ["A) C12H22O11", "B) C6H12O6", "C) CH4", "D) CO2"], "ans": "C6H12O6"},
    {"q": "Distance between parallel lines? (समांतर रेखाओं की दूरी?)", "opts": ["A) Increases", "B) Decreases", "C) Constant", "D) Zero"], "ans": "Constant"},
    {"q": "Energy currency? (ऊर्जा मुद्रा?)", "opts": ["A) DNA", "B) ATP", "C) RNA", "D) Sugar"], "ans": "ATP"}
]

# --- CAT 3: Indian Topper (50 Qs Application Based) ---
india_qs = [
    {"q": "Farmer in Punjab soil turning white, why? (मिट्टी सफेद हो रही है, क्यों?)", "opts": ["A) Over-irrigation", "B) Low rain", "C) Pesticide", "D) Wind"], "ans": "Over-irrigation"},
    {"q": "Steel plant Jamshedpur vs Goraul? (स्टील प्लांट जमशेदपुर ही क्यों?)", "opts": ["A) Weather", "B) Raw Materials", "C) Food", "D) Space"], "ans": "Raw Materials"},
    {"q": "Party 200 seats need 272? (200 सीटें हैं 272 चाहिए, इसे क्या कहेंगे?)", "opts": ["A) Majority", "B) Coalition", "C) King", "D) Re-vote"], "ans": "Coalition"},
    {"q": "Why Gandhi choose 'Salt'? (गांधी जी ने नमक ही क्यों चुना?)", "opts": ["A) Cheap", "B) Everyone uses", "C) White", "D) Easy"], "ans": "Everyone uses"},
    {"q": "Star selling shoes sector? (सितारे द्वारा प्रचार?)", "opts": ["A) Primary", "B) Secondary", "C) Tertiary", "D) IT"], "ans": "Tertiary"},
    {"q": "Cold storages in Bihar solve? (कोल्ड स्टोरेज से क्या हल होगा?)", "opts": ["A) Rain", "B) Crop Wastage", "C) Road", "D) Jobs"], "ans": "Crop Wastage"},
    {"q": "US Design China made phone? (US डिजाइन चीन में बना फोन?)", "opts": ["A) Local", "B) Globalization", "C) Fake", "D) Gift"], "ans": "Globalization"},
    {"q": "RTI law reason? (RTI क्यों आया?)", "opts": ["A) Tax", "B) Transparency", "C) Secret", "D) Votes"], "ans": "Transparency"},
    {"q": "Sustainable energy Goraul? (गोरौल के लिए अक्षय ऊर्जा?)", "opts": ["A) Coal", "B) Solar", "C) Diesel", "D) Gas"], "ans": "Solar"},
    {"q": "Price rise Wheat impact Bread? (गेहूं महंगा तो ब्रेड?)", "opts": ["A) Cheap", "B) Costly", "C) Same", "D) Free"], "ans": "Costly"},
    {"q": "Shirt tears in 1 day right? (शर्ट फटी तो अधिकार?)", "opts": ["A) Speech", "B) Redressal", "C) Equality", "D) Life"], "ans": "Redressal"},
    {"q": "River 3 states dispute? (3 राज्यों की नदी विवाद?)", "opts": ["A) Police", "B) Supreme Court", "C) Sarpanch", "D) Bank"], "ans": "Supreme Court"},
    {"q": "Literacy impact GDP? (साक्षरता का GDP पर असर?)", "opts": ["A) Falls", "B) Rises", "C) Zero", "D) Slow"], "ans": "Rises"},
    {"q": "Massacre 13 April 1919? (1919 का नरसंहार?)", "opts": ["A) Meerut", "B) Jallianwala", "C) Chauri", "D) Dandi"], "ans": "Jallianwala"},
    {"q": "Cotton soil? (कपास की मिट्टी?)", "opts": ["A) Red", "B) Black", "C) Sandy", "D) Clay"], "ans": "Black"},
    {"q": "Who wrote 'Hind Swaraj'? ('हिंद स्वराज' लेखक?)", "opts": ["A) Nehru", "B) Gandhi", "C) Bose", "D) Patel"], "ans": "Gandhi"},
    {"q": "Non-Cooperation year? (असहयोग वर्ष?)", "opts": ["A) 1915", "B) 1920", "C) 1930", "D) 1942"], "ans": "1920"},
    {"q": "Highest literacy state? (सर्वाधिक साक्षर राज्य?)", "opts": ["A) Bihar", "B) Kerala", "C) Goa", "D) Sikkim"], "ans": "Kerala"},
    {"q": "Guardian of Constitution? (संविधान रक्षक?)", "opts": ["A) President", "B) Supreme Court", "C) Army", "D) PM"], "ans": "Supreme Court"},
    {"q": "First Steel Plant? (पहला इस्पात संयंत्र?)", "opts": ["A) Bhilai", "B) Jamshedpur", "C) Bokaro", "D) Salem"], "ans": "Jamshedpur"},
    {"q": "Voting age? (वोटिंग आयु?)", "opts": ["A) 21", "B) 18", "C) 25", "D) 15"], "ans": "18"},
    {"q": "Golden Fibre? (सुनहरा रेशा?)", "opts": ["A) Silk", "B) Jute", "C) Cotton", "D) Wool"], "ans": "Jute"},
    {"q": "Simon Commission year? (साइमन कमीशन वर्ष?)", "opts": ["A) 1925", "B) 1928", "C) 1930", "D) 1947"], "ans": "1928"},
    {"q": "Frontier Gandhi? (सीमांत गांधी?)", "opts": ["A) Nehru", "B) Khan Abdul", "C) Patel", "D) Azad"], "ans": "Khan Abdul"},
    {"q": "Longest Dam? (सबसे लंबा बांध?)", "opts": ["A) Tehri", "B) Hirakud", "C) Bhakra", "D) Sardar"], "ans": "Hirakud"},
    {"q": "Indian Economy? (भारतीय अर्थव्यवस्था?)", "opts": ["A) Private", "B) Mixed", "C) Public", "D) Closed"], "ans": "Mixed"},
    {"q": "Drafting Chair? (प्रारूप अध्यक्ष?)", "opts": ["A) Prasad", "B) Ambedkar", "C) Nehru", "D) Patel"], "ans": "Ambedkar"},
    {"q": "Service Sector? (सेवा क्षेत्र?)", "opts": ["A) Primary", "B) Tertiary", "C) Second", "D) Agri"], "ans": "Tertiary"},
    {"q": "Coffee state? (कॉफी राज्य?)", "opts": ["A) Kerala", "B) Karnataka", "C) Assam", "D) WB"], "ans": "Karnataka"},
    {"q": "Salt March start? (नमक यात्रा शुरू?)", "opts": ["A) Dandi", "B) Sabarmati", "C) Surat", "D) Delhi"], "ans": "Sabarmati"},
    {"q": "Lok Sabha seats? (लोकसभा सीटें?)", "opts": ["A) 500", "B) 543", "C) 250", "D) 552"], "ans": "543"},
    {"q": "Forest cover highest? (सर्वाधिक वन?)", "opts": ["A) Bihar", "B) MP", "C) UP", "D) Punjab"], "ans": "MP"},
    {"q": "Swaraj Party? (स्वराज पार्टी?)", "opts": ["A) Gandhi", "B) C.R. Das", "C) Bose", "D) Patel"], "ans": "C.R. Das"},
    {"q": "RBI issues? (RBI क्या जारी करता है?)", "opts": ["A) Coins", "B) Currency", "C) Pass", "D) Card"], "ans": "Currency"},
    {"q": "Oldest refinery? (पुरानी रिफाइनरी?)", "opts": ["A) Digboi", "B) Jamnagar", "C) Haldia", "D) Kochi"], "ans": "Digboi"},
    {"q": "Do or Die? (करो या मरो?)", "opts": ["A) Nehru", "B) Gandhi", "C) Bose", "D) Azad"], "ans": "Gandhi"},
    {"q": "UNESCO HQ? (यूनेस्को मुख्यालय?)", "opts": ["A) NY", "B) Paris", "C) London", "D) Rome"], "ans": "Paris"},
    {"q": "Highest peak in India? (भारत की ऊँची चोटी?)", "opts": ["A) Everest", "B) Kanchenjunga", "C) K2", "D) Lhotse"], "ans": "Kanchenjunga"},
    {"q": "Boundary India-China? (भारत-चीन सीमा?)", "opts": ["A) Radcliffe", "B) McMahon", "C) Durand", "D) LOC"], "ans": "McMahon"},
    {"q": "Consumer Day? (उपभोक्ता दिवस?)", "opts": ["A) 24 Dec", "B) 15 Aug", "C) 26 Jan", "D) 1 May"], "ans": "24 Dec"},
    {"q": "Ghadar Party? (गदर पार्टी?)", "opts": ["A) Bhagat", "B) Lala Hardayal", "C) Bose", "D) Azad"], "ans": "Lala Hardayal"},
    {"q": "Rice Producer? (चावल उत्पादक?)", "opts": ["A) Punjab", "B) West Bengal", "C) Bihar", "D) Kerala"], "ans": "West Bengal"},
    {"q": "Fundamental Rights? (मौलिक अधिकार?)", "opts": ["A) 5", "B) 6", "C) 10", "D) 12"], "ans": "6"},
    {"q": "Political Guru Gandhi? (गांधी गुरु?)", "opts": ["A) Tilak", "B) Gokhale", "C) Patel", "D) Nehru"], "ans": "Gokhale"},
    {"q": "Longest coastline? (लंबी तटरेखा?)", "opts": ["A) Gujarat", "B) TN", "C) Odisha", "D) Goa"], "ans": "Gujarat"},
    {"q": "Modi PM since? (मोदी PM कब से?)", "opts": ["A) 2012", "B) 2014", "C) 2019", "D) 2010"], "ans": "2014"},
    {"q": "First Rail? (पहली रेल?)", "opts": ["A) Mumbai-Thane", "B) Delhi-Agra", "C) Kolkata-H", "D) Pune-M"], "ans": "Mumbai-Thane"},
    {"q": "Slogan Freedom birthright? (स्वतंत्रता जन्मसिद्ध अधिकार?)", "opts": ["A) Bose", "B) Tilak", "C) Gandhi", "D) Nehru"], "ans": "Tilak"},
    {"q": "Silicon Valley India? (सिलिकॉन वैली?)", "opts": ["A) Mumbai", "B) Bangalore", "C) Pune", "D) Delhi"], "ans": "Bangalore"},
    {"q": "Kaziranga State? (काजीरंगा राज्य?)", "opts": ["A) Bihar", "B) Assam", "C) MP", "D) Kerala"], "ans": "Assam"}
]

# --- 3. CORE FUNCTIONS ---

def speak_out(text):
    try:
        tts = gTTS(text=text, lang='hi', slow=False)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        audio_base64 = base64.b64encode(fp.read()).decode()
        st.markdown(f'<audio autoplay="true" src="data:audio/mp3;base64,{audio_base64}">', unsafe_allow_html=True)
    except: pass

def get_kalua_feedback(is_correct):
    if is_correct:
        return random.choice(["गर्दा उड़ा दिए शानू भाई!", "जिओ शेर! एकदम सही!", "गजब! उस्ताद बनोगे तुम!", "दिमाग तो कंप्यूटर से भी तेज़ है!"])
    return random.choice(["गलत हो गया! ध्यान लगाओ।", "अरे भाई! ये तो चूक गए।", "गलत जवाब! फिर से सोचो।", "पॉइंट कट गया!"])

# --- 4. SESSION MANAGEMENT ---
if 'page' not in st.session_state: st.session_state.page = "LOGIN"
if 'q_idx' not in st.session_state: st.session_state.q_idx = 0
if 'feedback' not in st.session_state: st.session_state.feedback = ""

# --- 5. PAGES ---

# --- LOGIN PAGE ---
if st.session_state.page == "LOGIN":
    st.markdown("<h1 style='text-align:center; color:#39FF14;'>⚡ SHANU (KALUA) LOGIN ⚡</h1>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        u_name = st.text_input("एजेंट का नाम:")
        u_mobile = st.text_input("मोबाइल नंबर:", max_chars=10)
        if st.button("मिशन शुरू करें"):
            if u_name and len(u_mobile) == 10:
                c.execute("INSERT OR REPLACE INTO players (mobile, name, score) VALUES (?, ?, 0)", (u_mobile, u_name))
                conn.commit()
                st.session_state.user_name = u_name
                st.session_state.user_mobile = u_mobile
                st.session_state.page = "DASHBOARD"
                st.rerun()

# --- DASHBOARD PAGE ---
elif st.session_state.page == "DASHBOARD":
    st.markdown(f"<h1 style='color:#39FF14;'>⚡ COMMAND CENTER: {st.session_state.user_name}</h1>", unsafe_allow_html=True)
    st.write("---")
    st.subheader("कैटेगरी चुनें (Pick a Mission):")
    
    col1, col2, col3 = st.columns(3)
    if col1.button("🧠 Logic & Vision (50 Qs)"):
        st.session_state.active_questions = logic_qs
        st.session_state.mode = "Logic & Vision"
        st.session_state.page = "QUIZ"; st.session_state.q_idx = 0; st.session_state.feedback = ""; st.rerun()
        
    if col2.button("📚 Metric Topper (50 Qs)"):
        st.session_state.active_questions = metric_qs
        st.session_state.mode = "Metric Topper"
        st.session_state.page = "QUIZ"; st.session_state.q_idx = 0; st.session_state.feedback = ""; st.rerun()
        
    if col3.button("🇮🇳 Indian Topper (50 Qs)"):
        st.session_state.active_questions = india_qs
        st.session_state.mode = "Indian Topper"
        st.session_state.page = "QUIZ"; st.session_state.q_idx = 0; st.session_state.feedback = ""; st.rerun()

# --- QUIZ PAGE (ONE BY ONE) ---
elif st.session_state.page == "QUIZ":
    questions = st.session_state.active_questions
    idx = st.session_state.q_idx

    # डेटाबेस से स्कोर लाना
    c.execute("SELECT score FROM players WHERE mobile=?", (st.session_state.user_mobile,))
    current_score = c.fetchone()[0]

    if idx >= len(questions):
        st.balloons()
        st.markdown(f"<h1 style='text-align:center;'>🎉 मिशन पूरा हुआ! स्कोर: {current_score} / 50</h1>", unsafe_allow_html=True)
        if st.button("DASHBOARD पर लौटें"): st.session_state.page = "DASHBOARD"; st.rerun()
    else:
        q = questions[idx]
        st.markdown(f"<h3 style='color:#39FF14;'>SCORE: {current_score} | Category: {st.session_state.mode}</h3>", unsafe_allow_html=True)
        st.write("---")
        
        if st.session_state.feedback:
            color = "green" if "गर्दा" in st.session_state.feedback or "शेर" in st.session_state.feedback else "red"
            st.markdown(f"<h4 style='color:{color};'>{st.session_state.feedback}</h4>", unsafe_allow_html=True)

        st.markdown(f"<div style='border:2px solid #39FF14; padding:25px; border-radius:15px; background:rgba(57,255,20,0.05);'><h2>Q.{idx+1}: {q['q']}</h2></div>", unsafe_allow_html=True)
        
        # आवाज़ कंट्रोल
        if 'voiced' not in st.session_state:
            speak_out(q['q']); st.session_state.voiced = True

        st.write("")
        # --- वन-बाय-वन बटन ---
        colA, colB = st.columns(2)
        colC, colD = st.columns(2)
        
        # बटन लॉजिक
        def handle_ans(user_opt, correct_ans):
            if correct_ans in user_opt:
                c.execute("UPDATE players SET score=score+1 WHERE mobile=?", (st.session_state.user_mobile,))
                st.session_state.feedback = get_kalua_feedback(True)
            else:
                c.execute("UPDATE players SET score=score-1 WHERE mobile=?", (st.session_state.user_mobile,))
                st.session_state.feedback = get_kalua_feedback(False)
            conn.commit()
            st.session_state.q_idx += 1
            if 'voiced' in st.session_state: del st.session_state.voiced
            st.rerun()

        if colA.button(q['opts'][0]): handle_ans(q['opts'][0], q['ans'])
        if colB.button(q['opts'][1]): handle_ans(q['opts'][1], q['ans'])
        if colC.button(q['opts'][2]): handle_ans(q['opts'][2], q['ans'])
        if colD.button(q['opts'][3]): handle_ans(q['opts'][3], q['ans'])

        st.write("---")
        if st.button("⏭️ SKIP (अगला सवाल)"):
            st.session_state.feedback = "स्किप किया गया।"; st.session_state.q_idx += 1
            if 'voiced' in st.session_state: del st.session_state.voiced
            st.rerun()

# --- CSS FOR NEON LOOK ---
st.markdown("""
<style>
    .stApp { background-color: #000; color: #39FF14; font-family: monospace; }
    .stButton>button { width: 100%; border: 1px solid #39FF14; background: black; color: #39FF14; height: 3.5em; font-weight: bold; border-radius: 10px; }
    .stButton>button:hover { background: #39FF14 !important; color: black !important; box-shadow: 0 0 15px #39FF14; }
    .stTextInput>div>div>input { background-color: #111; color: #39FF14; border: 1px solid #39FF14; }
</style>
""", unsafe_allow_html=True)
