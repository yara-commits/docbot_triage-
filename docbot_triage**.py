{\rtf1\ansi\ansicpg1252\cocoartf2865
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 Menlo-Regular;}
{\colortbl;\red255\green255\blue255;\red157\green0\blue210;\red255\green255\blue255;\red45\green45\blue45;
\red32\green108\blue135;\red0\green0\blue109;\red144\green1\blue18;\red101\green76\blue29;\red0\green0\blue0;
\red15\green112\blue1;\red0\green0\blue255;\red19\green118\blue70;\red230\green0\blue6;}
{\*\expandedcolortbl;;\cssrgb\c68627\c0\c85882;\cssrgb\c100000\c100000\c100000;\cssrgb\c23137\c23137\c23137;
\cssrgb\c14902\c49804\c60000;\cssrgb\c0\c6275\c50196;\cssrgb\c63922\c8235\c8235;\cssrgb\c47451\c36863\c14902;\cssrgb\c0\c0\c0;
\cssrgb\c0\c50196\c0;\cssrgb\c0\c0\c100000;\cssrgb\c3529\c52549\c34510;\cssrgb\c93333\c0\c0;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\partightenfactor0

\f0\fs24 \cf2 \cb3 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 streamlit\cf4 \strokec4  \cf2 \strokec2 as\cf4 \strokec4  \cf5 \strokec5 st\cf4 \cb1 \strokec4 \
\cf2 \cb3 \strokec2 from\cf4 \strokec4  \cf5 \strokec5 gtts\cf4 \strokec4  \cf2 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 gTTS\cf4 \cb1 \strokec4 \
\cf2 \cb3 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 base64\cf4 \cb1 \strokec4 \
\cf2 \cb3 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 os\cf4 \cb1 \strokec4 \
\
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 button\cf4 \strokec4 (\cf7 \strokec7 "Reset"\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 for\cf4 \strokec4  \cf6 \strokec6 key\cf4 \strokec4  \cf2 \strokec2 in\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 session_state\cf4 \strokec4 .\cf8 \strokec8 keys\cf4 \strokec4 ():\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 session_state\cf4 \strokec4 [\cf6 \strokec6 key\cf4 \strokec4 ] \strokec9 =\strokec4  \cf7 \strokec7 ""\cf4 \cb1 \strokec4 \
\cb3     \cf5 \strokec5 st\cf4 \strokec4 .experimental_rerun()\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- PAGE SETUP ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf8 \strokec8 set_page_config\cf4 \strokec4 (\cf6 \strokec6 page_title\cf4 \strokec9 =\cf7 \strokec7 "ED Triage Assistant"\cf4 \strokec4 , \cf6 \strokec6 page_icon\cf4 \strokec9 =\cf7 \strokec7 "\uc0\u55356 \u57317 "\cf4 \strokec4 , \cf6 \strokec6 layout\cf4 \strokec9 =\cf7 \strokec7 "centered"\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- WELCOME TEXT ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 welcome_text\cf4 \strokec4  \strokec9 =\strokec4  (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 "Welcome to our ED triage system. "\cf4 \cb1 \strokec4 \
\cb3     \cf7 \strokec7 "Please be calm. Everything will be fine. "\cf4 \cb1 \strokec4 \
\cb3     \cf7 \strokec7 "Our system is here to help assess your symptoms quickly and safely."\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 ## ---------- CREATE / SAVE AUDIO FILE ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 audio_path\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "welcome.mp3"\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf11 \strokec11 not\cf4 \strokec4  \cf5 \strokec5 os\cf4 \strokec4 .\cf6 \strokec6 path\cf4 \strokec4 .\cf8 \strokec8 exists\cf4 \strokec4 (\cf6 \strokec6 audio_path\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 from\cf4 \strokec4  \cf5 \strokec5 gtts\cf4 \strokec4  \cf2 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 gTTS\cf4 \cb1 \strokec4 \
\cb3     \cf6 \strokec6 tts\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 gTTS\cf4 \strokec4 (\cf7 \strokec7 "Welcome to our ED triage system. Please be calm. Everything will be fine Our system is here to help assess your symptoms quickly and safely."\cf4 \cb1 \strokec4 \
\cb3 , \cf6 \strokec6 lang\cf4 \strokec9 =\cf7 \strokec7 "en"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 tts\cf4 \strokec4 .\cf8 \strokec8 save\cf4 \strokec4 (\cf6 \strokec6 audio_path\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- CONVERT AUDIO TO BASE64 ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 base64\cf4 \cb1 \strokec4 \
\cf2 \cb3 \strokec2 with\cf4 \strokec4  \cf8 \strokec8 open\cf4 \strokec4 (\cf6 \strokec6 audio_path\cf4 \strokec4 , \cf7 \strokec7 "rb"\cf4 \strokec4 ) \cf2 \strokec2 as\cf4 \strokec4  \cf6 \strokec6 f\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf6 \strokec6 audio_bytes\cf4 \strokec4  \strokec9 =\strokec4  \cf6 \strokec6 f\cf4 \strokec4 .\cf8 \strokec8 read\cf4 \strokec4 ()\cb1 \
\cb3     \cf6 \strokec6 audio_base64\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 base64\cf4 \strokec4 .\cf8 \strokec8 b64encode\cf4 \strokec4 (\cf6 \strokec6 audio_bytes\cf4 \strokec4 ).\cf8 \strokec8 decode\cf4 \strokec4 ()\cb1 \
\
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- DISPLAY WELCOME MESSAGE WITH FADE-IN ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     <style>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     @keyframes fadeIn \{\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         from \cf11 \strokec11 \{opacity: 0; transform: translateY(-10px);\}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         to \cf11 \strokec11 \{opacity: 1; transform: translateY(0);\}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     \}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     .welcome-box \{\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         animation: fadeIn 2s ease-in-out;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         background-color:#e0f7fa;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         padding:18px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         border-radius:12px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         text-align:center;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-family:Arial, sans-serif;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-size:22px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         color:#00796b;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-weight:700;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         margin-bottom:20px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     \}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     .welcome-sub \{\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-weight:400;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-size:18px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         margin-top:10px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         color:#004d40;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     \}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </style>\cf4 \cb1 \strokec4 \
\
\cf7 \cb3 \strokec7     <div class="welcome-box">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         \uc0\u55356 \u57317  Welcome to Our Emergency Department Triage System\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         <p class="welcome-sub">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         Please be calm. Everything will be fine.<br>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         Our system is here to help assess your symptoms quickly and safely.\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         </p>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </div>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     """\cf4 \strokec4 ,\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- AUTO-PLAY AUDIO ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 audio_html\cf4 \strokec4  \strokec9 =\strokec4  \cf11 \strokec11 f\cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     <audio autoplay>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         <source src="data:audio/mp3;base64,\cf11 \strokec11 \{\cf6 \strokec6 audio_base64\cf11 \strokec11 \}\cf7 \strokec7 " type="audio/mp3">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </audio>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cf6 \strokec6 audio_html\cf4 \strokec4 , \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- FOOTER ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     <div style="\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         position: fixed;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         bottom: 10px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         width: 100%;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         text-align: center;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         color: gray;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-size: 14px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         background-color: #ffffffaa;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         padding: 8px 0;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         backdrop-filter: blur(6px);">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         Thank you for using our AI-powered triage assistant.\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </div>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     """\cf4 \strokec4 ,\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- AUTO-PLAYING AUDIO ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 audio_html\cf4 \strokec4  \strokec9 =\strokec4  \cf11 \strokec11 f\cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     <audio autoplay>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         <source src="data:audio/mp3;base64,\cf11 \strokec11 \{\cf6 \strokec6 audio_base64\cf11 \strokec11 \}\cf7 \strokec7 " type="audio/mp3">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </audio>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cf6 \strokec6 audio_html\cf4 \strokec4 , \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \strokec4 )\cb1 \
\
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------- FOOTER FIXED AT THE VERY BOTTOM ----------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     <div style="\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         position: fixed;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         bottom: 10px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         width: 100%;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         text-align: center;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         color: gray;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         font-size: 14px;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         background-color: #ffffffaa;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         padding: 8px 0;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         backdrop-filter: blur(6px);">\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7         Thank you for using our AI-powered triage assistant.\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     </div>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     """\cf4 \strokec4 ,\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # Reset functionality\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf7 \strokec7 "reset"\cf4 \strokec4  \cf8 \strokec8 not\cf4 \strokec4  \cf11 \strokec11 in\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 session_state\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 session_state\cf4 \strokec4 .reset \strokec9 =\strokec4  \cf11 \strokec11 False\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 button\cf4 \strokec4 (\cf7 \strokec7 "\uc0\u55357 \u56580  Reset Form"\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 session_state\cf4 \strokec4 .\cf8 \strokec8 clear\cf4 \strokec4 ()\cb1 \
\cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf8 \strokec8 rerun\cf4 \strokec4 ()\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # Patient demographics\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 header\cf4 \strokec4 (\cf7 \strokec7 "\uc0\u55357 \u56420  Patient Information"\cf4 \strokec4 )\cb1 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 age\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 number_input\cf4 \strokec4 (\cf7 \strokec7 "Age"\cf4 \strokec4 , \cf6 \strokec6 min_value\cf4 \strokec9 =\cf12 \strokec12 0\cf4 \strokec4 , \cf6 \strokec6 max_value\cf4 \strokec9 =\cf12 \strokec12 120\cf4 \strokec4 , \cf6 \strokec6 step\cf4 \strokec9 =\cf12 \strokec12 1\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 gender\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 radio\cf4 \strokec4 (\cf7 \strokec7 "Gender"\cf4 \strokec4 , [\cf7 \strokec7 "Male"\cf4 \strokec4 , \cf7 \strokec7 "Female"\cf4 \strokec4 ])\cb1 \
\cf6 \cb3 \strokec6 diabetic\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Diabetic"\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 hypertensive\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Hypertensive"\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 smoker\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Smoker"\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 asthma\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Asthma"\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 allergies\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Allergies"\cf4 \strokec4 )\cb1 \
\cf6 \cb3 \strokec6 allergy_details\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 ""\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 allergies\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf6 \strokec6 allergy_details\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 text_input\cf4 \strokec4 (\cf7 \strokec7 "Please specify allergies"\cf4 \strokec4 )\cb1 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 medicine\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 text_input\cf4 \strokec4 (\cf7 \strokec7 "Are you taking any regular medicine?"\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # Main symptom selection\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 header\cf4 \strokec4 (\cf7 \strokec7 "\uc0\u55358 \u56594  Main Symptom"\cf4 \strokec4 )\cb1 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 main_symptom\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 radio\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 "What is your main symptom?"\cf4 \strokec4 ,\cb1 \
\cb3     [\cf7 \strokec7 "Chest Pain"\cf4 \strokec4 , \cf7 \strokec7 "Fever"\cf4 \strokec4 , \cf7 \strokec7 "Abdominal Pain"\cf4 \strokec4 , \cf7 \strokec7 "Women + Bleeding"\cf4 \strokec4 , \cf7 \strokec7 "Accident + Wound"\cf4 \strokec4 ]\cb1 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # Triage decision\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf11 \strokec11 None\cf4 \cb1 \strokec4 \
\cf6 \cb3 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 ""\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------------- FLOWCHARTS ----------------\cf4 \cb1 \strokec4 \
\
\cf10 \cb3 \strokec10 # 1. Chest Pain Flow\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 main_symptom\cf4 \strokec4  \strokec9 ==\strokec4  \cf7 \strokec7 "Chest Pain"\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "Chest Pain Assessment"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 cp_pressure\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Is the chest pain pressure-like?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 cp_breathing\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Does the pain increase with breathing or movement?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 cp_duration\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Lasting more than 20 minutes?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 cp_radiating\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Radiating to arm, neck, or jaw?"\cf4 \strokec4 )\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 cp_pressure\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  Go immediately to **ECG Clinic**."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 cp_breathing\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 cp_duration\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 cp_radiating\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # 2. Fever Flow\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 main_symptom\cf4 \strokec4  \strokec9 ==\strokec4  \cf7 \strokec7 "Fever"\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "Fever Assessment"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 temperature\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 number_input\cf4 \strokec4 (\cf7 \strokec7 "\uc0\u55356 \u57121 \u65039  Body Temperature (\'b0C)"\cf4 \strokec4 , \cf6 \strokec6 min_value\cf4 \strokec9 =\cf12 \strokec12 35.0\cf4 \strokec4 , \cf6 \strokec6 max_value\cf4 \strokec9 =\cf12 \strokec12 42.0\cf4 \strokec4 , \cf6 \strokec6 step\cf4 \strokec9 =\cf12 \strokec12 0.1\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 severe_thirst\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Severe thirst?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 sore_throat\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Sore throat?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 headache\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Headache?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 cough\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Cough?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 muscle_ache\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Muscle ache?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 heat_exposure\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Exposure to heat exhaustion?"\cf4 \strokec4 )\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 temperature\cf4 \strokec4  \strokec9 >=\strokec4  \cf12 \strokec12 39\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 severe_thirst\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 heat_exposure\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # 3. Abdominal Pain Flow\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 main_symptom\cf4 \strokec4  \strokec9 ==\strokec4  \cf7 \strokec7 "Abdominal Pain"\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "Abdominal Pain Assessment"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 severe_pain\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Severe abdominal pain?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 vomiting\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Vomiting?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 blood_stool\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Blood in stool?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 urine_burn\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Burning sensation in urine?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 urine_difficulty\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Difficulty or inability to urinate?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 bad_food\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "History of eating or drinking untrusted food?"\cf4 \strokec4 )\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 severe_pain\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 vomiting\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 blood_stool\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 urine_difficulty\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # 4. Women + Bleeding Flow\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 main_symptom\cf4 \strokec4  \strokec9 ==\strokec4  \cf7 \strokec7 "Women + Bleeding"\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "Women + Bleeding Assessment"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 pregnant\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Are you pregnant?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 heavy_bleeding\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Heavy bleeding?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 dizziness\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Dizziness or fainting?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 severe_pain\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Severe abdominal pain?"\cf4 \strokec4 )\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 pregnant\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 heavy_bleeding\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 dizziness\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 severe_pain\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # 5. Accident + Wound Flow\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 elif\cf4 \strokec4  \cf6 \strokec6 main_symptom\cf4 \strokec4  \strokec9 ==\strokec4  \cf7 \strokec7 "Accident + Wound"\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "Accident + Wound Assessment"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 fracture\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Suspected fracture?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 bleeding\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Active bleeding?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 unconscious\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Unconscious?"\cf4 \strokec4 )\cb1 \
\cb3     \cf6 \strokec6 severe_pain\cf4 \strokec4  \strokec9 =\strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 checkbox\cf4 \strokec4 (\cf7 \strokec7 "Severe pain?"\cf4 \strokec4 )\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 fracture\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 bleeding\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 unconscious\cf4 \strokec4  \cf11 \strokec11 or\cf4 \strokec4  \cf6 \strokec6 severe_pain\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u56628  RED FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57000  Please visit **Block B2**. Your token number is **2907**. There are **2 patients waiting**."\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf6 \strokec6 decision\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u55357 \u57314  GREEN FLAG"\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 advice\cf4 \strokec4  \strokec9 =\strokec4  \cf7 \strokec7 "\uc0\u9989  Do not worry, calm down. You are not in risk. Our triage physician will talk to you, but if you want ED you have to wait long times (hours)."\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf10 \cb3 \strokec10 # ---------------- Show Result ----------------\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf6 \strokec6 decision\cf4 \strokec4 :\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 subheader\cf4 \strokec4 (\cf7 \strokec7 "\uc0\u55357 \u56522  Triage Result"\cf4 \strokec4 )\cb1 \
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf7 \strokec7 "RED"\cf4 \strokec4  \cf11 \strokec11 in\cf4 \strokec4  \cf6 \strokec6 decision\cf4 \strokec4 :\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 error\cf4 \strokec4 (\cf11 \strokec11 f\cf7 \strokec7 "\cf11 \strokec11 \{\cf6 \strokec6 decision\cf11 \strokec11 \}\cf13 \strokec13 \\n\\n\cf11 \strokec11 \{\cf6 \strokec6 advice\cf11 \strokec11 \}\cf7 \strokec7 "\cf4 \strokec4 )\cb1 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 success\cf4 \strokec4 (\cf11 \strokec11 f\cf7 \strokec7 "\cf11 \strokec11 \{\cf6 \strokec6 decision\cf11 \strokec11 \}\cf13 \strokec13 \\n\\n\cf11 \strokec11 \{\cf6 \strokec6 advice\cf11 \strokec11 \}\cf7 \strokec7 "\cf4 \strokec4 )\cb1 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 write\cf4 \strokec4 (\cf7 \strokec7 "---"\cf4 \strokec4 )\cb1 \
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf6 \strokec6 markdown\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 "<p style='text-align:center; color:gray;'>Thank you for using our AI-powered triage assistant.</p>"\cf4 \strokec4 ,\cb1 \
\cb3     \cf6 \strokec6 unsafe_allow_html\cf4 \strokec9 =\cf11 \strokec11 True\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\
}