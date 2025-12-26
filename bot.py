import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")

WELCOME = (
    "Welcome to KUET BME 2k23 Vault\n"
    "Your survival kit for the semester.\n"
    "Choose your zone 👇\n\n"
    "Choose an option:"
)

KUET_URL = "https://www.kuet.ac.bd"

SEM_ORDER = ["1-1","1-2","2-1","2-2","3-1","3-2","4-1","4-2"]

# ---------------------------
# Drive links (ONLY 1-2 detailed as you asked)
# Put Google Drive folder links here.
# ---------------------------
DRIVE = {
    "1-2": {
        "BME CT Questions": {
            "BME-22": "https://drive.google.com/drive/folders/1cPb1tK3mrYXNNhyejgYii7Vd24AOtrEL?usp=drive_link",
            "BME-23": "https://drive.google.com/drive/folders/1Gq4RFjLbmRj5sh1Q7OrH_mZCbuygCD8N?usp=drive_link",
        },
        "Books": {
            "BME-1201": "https://drive.google.com/drive/folders/1tUeSnkf9lEMKYYz4qqHxAhr6AHvX5Y8q?usp=drive_link",
            "CSE-1215": "https://drive.google.com/drive/folders/1c64cnB3xW_UkZWD5fkMgo2KAruQlwIpp?usp=drive_link",
            "EEE-1215": "https://drive.google.com/drive/folders/1rVLLHlS9jDCPLb0NReiLbsdI-UF3s2pN?usp=drive_link",
            "Hum-1215": "https://drive.google.com/drive/folders/1FHnqES6d9dEwEXNAqfTq1IqeAat5tMJ1?usp=drive_link",
            "Math-1215": "https://drive.google.com/drive/folders/1KbPa7W6_mkTjaPuPnFZ-MUPHywaRWjfg?usp=drive_link",
        },
        "Lab Quiz": {
            "BME": "https://drive.google.com/drive/folders/1Pgt5V-uSqNN_3TXQEEXA2nJrev6_VQFW?usp=drive_link",
            "CSE": "https://drive.google.com/drive/folders/1Hd6QwKAQyqG0tKnVmkUfAtyG_nED3RDo?usp=drive_link",
            "EEE": "https://drive.google.com/drive/folders/1HqR6cZoBhFDcHDvihTJ74TgK29AMlFHf?usp=drive_link",
            "Hum": "https://drive.google.com/drive/folders/1hTRbGvXQv70Imk-_cyZ2yUgJGsruuuZo?usp=drive_link",
        },
        "Lab Report": {
            "BME-1202": "https://drive.google.com/drive/folders/1e-PD5cUBRGOzyE8c-XmyDskq5QU4k-Hd?usp=drive_link",
            "CSE-1216": "https://drive.google.com/drive/folders/1PazKuHi27pYLNzndV_hYUMEXdzsg6_kG?usp=drive_link",
            "EEE-1216": "https://drive.google.com/drive/folders/1OJLs6TabxO6eQqFU-u3-6tLNJxxy3ZZN?usp=drive_link",
            "Hum-1216": "https://drive.google.com/drive/folders/1IKe8cLTsqNURqLcNFiHhfjxsLNQI7Gyy?usp=drive_link",
        },
        "Lecture Sheet": {
            "BME (JFR Miss)": "https://drive.google.com/drive/folders/1sU2XnPJvsCsAr7cOebIShm3tc6nB2GWI?usp=drive_link",
            "BME (Anika Miss)": "https://drive.google.com/drive/folders/11Cp4qLQtcE0ltkeee4uXB8SEwmESnaT2?usp=drive_link",
            "CSE (TA Miss)": "https://drive.google.com/drive/folders/1MpP-N4tDOHBf0Z4BAJzvUp8Ey6Iymzcu?usp=drive_link",
            "CSE (MH Sir)": "https://drive.google.com/drive/folders/1-D2CLH_soc3gGRqb9Y8JgXuiIxBsWXJn?usp=drive_link",
            "EEE (MS Sir)": "https://drive.google.com/drive/folders/19ZtRWSgq1mXP2wKuGDtwFDCEEvdoqy9O?usp=drive_link",
            "EEE (JPP Sir)": "https://drive.google.com/drive/folders/1qEvisJERX3xfWetghqYU76aH1PJNT27I?usp=drive_link",
            "Hum (SH Sir)": "https://drive.google.com/drive/folders/110o1YuycjsDD778fpPNWlOhOyg-5a5Vo?usp=drive_link",
            "Hum (SS Miss)": "https://drive.google.com/drive/folders/19z6yvtMUrlcGoUEz4T5iILWIiPKXLW64?usp=drive_link",
            "Math (BMI Sir)": "https://drive.google.com/drive/folders/1wZpkHXA5Z0o8h0YuiJJ3ROg1fNqOP-94?usp=drive_link",
            "Math (DH Sir)": "https://drive.google.com/drive/folders/1eI36i_P_31ivSVl3tPZMr44-514hAchG?usp=drive_link",
        },
        "Previous Year Question": {
            "2015": "https://drive.google.com/file/d/10dQA2HBqrOpa9fHz63-ee3YzR-3mS3Zg/view?usp=drive_link",
            "2016": "https://drive.google.com/file/d/10bPLW_sxkAUlw_Dd6Q6GgnFdvaJz1Icw/view?usp=drive_link",
            "2017": "https://drive.google.com/file/d/10PCUgyD0wUpCHB-PQ48GsKMTSSPYKi7B/view?usp=drive_link",
            "2018": "https://drive.google.com/file/d/10P1JaJwFbPTPhnFTVIJwjVqV-yReGV9z/view?usp=drive_link",
            "2019": "https://drive.google.com/file/d/10nhRuQaAz5VUNy4y6XdqyHgm05G5tyxr/view?usp=drive_link",
            "2020": "https://drive.google.com/file/d/10hzvyXRS1u20Gx3nBH6cNxMVE49DNXt2/view?usp=drive_link",
            "2021": "https://drive.google.com/file/d/10_gG17D466uTa1Sj9cAXw55aQ03nqcsY/view?usp=drive_link",
            "2022": "https://drive.google.com/file/d/10oOggHZ-MXTcqYoGItQITlnQe-fqSFVk/view?usp=drive_link",
            "2023": "https://drive.google.com/file/d/10dUn81fLTL1bOkiG4zXCq3OptTcKx10G/view?usp=drive_link",
        },
    }
}

# ---------------------------
# For other semesters, keep old simple structure (Course/Lab)
# You can fill later if you want.
# ---------------------------
NOTES = {s: {"course": {}, "lab": {}} for s in SEM_ORDER if s != "1-2"}

def kb(rows): 
    return InlineKeyboardMarkup(rows)

def main_menu():
    return kb([
        [InlineKeyboardButton("Academic", callback_data="MAIN_ACAD"),
         InlineKeyboardButton("Administrative", callback_data="MAIN_ADMIN")]
    ])

def semesters_menu():
    rows = []
    for i in range(0, len(SEM_ORDER), 3):
        rows.append([InlineKeyboardButton(s, callback_data=f"SEM_{s}") for s in SEM_ORDER[i:i+3]])
    rows.append([InlineKeyboardButton("⬅ Back", callback_data="BACK_HOME")])
    return kb(rows)

def sem_action_menu(sem):
    # 1-2 has custom categories instead of Course/Lab
    if sem == "1-2":
        return categories_menu_12()
    return kb([
        [InlineKeyboardButton("Course", callback_data=f"TYPE_{sem}_course"),
         InlineKeyboardButton("Lab", callback_data=f"TYPE_{sem}_lab")],
        [InlineKeyboardButton("⬅ Back", callback_data="BACK_SEMS")]
    ])

def categories_menu_12():
    cats = list(DRIVE["1-2"].keys())
    rows = []
    for i in range(0, len(cats), 2):
        chunk = cats[i:i+2]
        rows.append([InlineKeyboardButton(c, callback_data=f"CAT_1-2_{c}") for c in chunk])
    rows.append([InlineKeyboardButton("⬅ Back", callback_data="BACK_SEMS")])
    return kb(rows)

def items_menu_12(cat):
    items = list(DRIVE["1-2"][cat].keys())
    rows = []
    for i in range(0, len(items), 2):
        chunk = items[i:i+2]
        rows.append([InlineKeyboardButton(x, callback_data=f"ITEM_1-2_{cat}_{x}") for x in chunk])
    rows.append([InlineKeyboardButton("⬅ Back", callback_data="SEM_1-2")])
    return kb(rows)

def subjects_menu(sem, note_type):
    subjects = list(NOTES[sem][note_type].keys())
    if not subjects:
        return kb([[InlineKeyboardButton("⬅ Back", callback_data=f"BACK_SEM_{sem}")]])

    rows = []
    for i in range(0, len(subjects), 2):
        chunk = subjects[i:i+2]
        rows.append([InlineKeyboardButton(x, callback_data=f"SUB_{sem}_{note_type}_{x}") for x in chunk])
    rows.append([InlineKeyboardButton("⬅ Back", callback_data=f"BACK_SEM_{sem}")])
    return kb(rows)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME, reply_markup=main_menu())

async def on_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data

    if data == "BACK_HOME":
        await q.edit_message_text(WELCOME, reply_markup=main_menu())
        return

    if data == "MAIN_ACAD":
        await q.edit_message_text("Select Semester:", reply_markup=semesters_menu())
        return

    if data == "BACK_SEMS":
        await q.edit_message_text("Select Semester:", reply_markup=semesters_menu())
        return

    if data == "MAIN_ADMIN":
        await q.edit_message_text(
            "Administrative:",
            reply_markup=kb([
                [InlineKeyboardButton("Open KUET Website", url=KUET_URL)],
                [InlineKeyboardButton("⬅ Back", callback_data="BACK_HOME")]
            ])
        )
        return

    if data.startswith("SEM_"):
        sem = data.split("_", 1)[1]
        if sem == "1-2":
            await q.edit_message_text("1-2 Resources: Choose a category", reply_markup=categories_menu_12())
        else:
            await q.edit_message_text(f"Semester {sem} selected. Choose:", reply_markup=sem_action_menu(sem))
        return

    # 1-2 category click
    if data.startswith("CAT_1-2_"):
        cat = data.split("_", 2)[2]
        await q.edit_message_text(f"1-2 → {cat}: Select", reply_markup=items_menu_12(cat))
        return

    # 1-2 item click -> send link
    if data.startswith("ITEM_1-2_"):
        _, _, cat, item = data.split("_", 3)
        link = DRIVE["1-2"][cat].get(item)
        if not link or link == "PASTE_LINK":
            await q.message.reply_text("Link not added yet. Admin needs to paste the Drive folder link.")
            return
        await q.message.reply_text(f"📌 {cat} → {item}\n🔗 {link}")
        return

    # Other semesters back button
    if data.startswith("BACK_SEM_"):
        sem = data.split("_", 2)[2]
        await q.edit_message_text(f"Semester {sem} selected. Choose:", reply_markup=sem_action_menu(sem))
        return

    # Other semesters type select
    if data.startswith("TYPE_"):
        _, sem, note_type = data.split("_", 2)
        await q.edit_message_text(
            f"Tap from the list ({sem} • {note_type.upper()}):",
            reply_markup=subjects_menu(sem, note_type)
        )
        return

    # Other semesters subject click
    if data.startswith("SUB_"):
        _, sem, note_type, subject = data.split("_", 3)
        link = NOTES.get(sem, {}).get(note_type, {}).get(subject)
        if not link:
            await q.message.reply_text("Link not found. Admin needs to add it.")
            return
        await q.message.reply_text(f"📌 {subject}\n🔗 {link}")
        return

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_click))
    app.run_polling()

if __name__ == "__main__":
    main()
