from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler
import json
import os
import random
from datetime import datetime

# ================== CONFIG ==================
TOKEN = "8744993400:AAHG-oiAMgOpV2ixjrsD7QPzNW2TfBgD4gY"
ADMIN_ID = 8170952537
QR_IMAGE = "https://kommodo.ai/i/qF4FLWL7wK3SjLsyNmH1"

# Plans
PLANS = {
    "1": {"days": "1", "price": "120", "name": "1 Day Plan"},
    "7": {"days": "7", "price": "220", "name": "7 Days Plan"},
    "15": {"days": "15", "price": "350", "name": "15 Days Plan 🔥"},
    "30": {"days": "30", "price": "700", "name": "30 Days Plan"}
}

# ================== AI SYSTEM ==================
class AIAssistant:
    def __init__(self):
        self.intents = {
            "price": ["price", "rate", "cost", "kitne ka", "how much", "charges", "fees"],
            "buy": ["buy", "purchase", "lena hai", "chahiye", "want", "get key", "how to get"],
            "plans": ["plan", "package", "subscription", "which plan", "best plan"],
            "payment": ["payment", "pay", "upi", "qr", "scan", "send money", "paytm", "google pay", "gpay", "phonepe"],
            "delivery": ["delivery", "kab milega", "time", "instant", "fast", "how long", "wait"],
            "support": ["support", "help", "problem", "issue", "not working", "error", "complaint"],
            "refund": ["refund", "return", "money back", "cancel", "replacement"],
            "discount": ["discount", "offer", "deal", "sale", "cheap", "best price", "save"],
            "validity": ["valid", "how long", "days", "expiry", "work for", "kitne din"],
            "working": ["working", "works", "tested", "guarantee", "sure", "trust"],
            "admin": ["admin", "owner", "contact admin", "talk to admin"],
            "key": ["key", "code", "license", "activation", "redeem"],
        }
        
        self.responses = {
            "price": "💰 *Price List:*\n\n• 1 Day - ₹120\n• 7 Days - ₹220\n• 15 Days - ₹350 (⭐ Best Value)\n• 30 Days - ₹700\n\n*Which plan would you like?*",
            
            "buy": "🛍️ *To buy a key:*\n\n1️⃣ Click 'Buy Key' button below\n2️⃣ Select your plan\n3️⃣ Scan QR & make payment\n4️⃣ Send screenshot\n5️⃣ Get key instantly!\n\n*Ready to buy? Click the button!*",
            
            "plans": "📦 *Available Plans:*\n\n✅ 1 Day - ₹120 (Try it out!)\n✅ 7 Days - ₹220 (Most Popular)\n✅ 15 Days - ₹350 (Best Value 🔥)\n✅ 30 Days - ₹700 (Long term)\n\n*Click 'Buy Key' to purchase!*",
            
            "payment": "💳 *Payment Methods:*\n\n• UPI (Google Pay, PhonePe, Paytm)\n• Bank Transfer\n• Cryptocurrency\n\n📲 *Steps:*\n1. Select your plan\n2. Scan QR code\n3. Make payment\n4. Send screenshot\n\n*UPI ID:* `yourupi@bank`",
            
            "delivery": "⚡ *Instant Delivery!*\n\n⏰ After payment confirmation:\n• 2-5 minutes for delivery\n• Automatic key generation\n• 24/7 support available\n\n*100% working keys guaranteed!*",
            
            "support": "👨‍💻 *Need Support?*\n\n• DM @AdminSupport\n• Response within 5 minutes\n• 24/7 customer service\n\n*For urgent issues, contact admin directly!*",
            
            "refund": "❌ *Refund Policy:*\n\n⚠️ No refunds after key delivery\n✅ Free replacement if key doesn't work\n✅ 24-hour support for issues\n\n*Contact admin for replacement!*",
            
            "discount": "🎉 *Special Offers:*\n\n• 15 Days Plan: Save ₹120!\n• 30 Days Plan: Save ₹180!\n• Bulk orders: Contact for discount\n\n*Best deal: 15 Days at just ₹350!*",
            
            "validity": "📅 *Validity:*\n\n• Starts from key activation\n• Exact days as purchased\n• No hidden conditions\n• Works 24/7 during validity\n\n*Buy now and activate anytime!*",
            
            "working": "✅ *100% Working Guarantee*\n\n• All keys tested before delivery\n• Instant activation\n• No ban issues\n• Free replacement if any problem\n\n*Trusted by 1000+ customers!*",
            
            "admin": "👤 *Contact Admin:*\n\nFor support/query:\n• Telegram: @AdminSupport\n• Response: Within 5 minutes\n\n*Please mention your order ID if any!*",
            
            "key": "🔑 *About Keys:*\n\n• Unique activation code\n• Works immediately\n• One device per key\n• Cannot be shared\n\n*Buy your key today!*",
            
            "default": "🤖 *AI Assistant:*\n\nI can help you with:\n💰 Prices & Plans\n📦 How to buy\n💳 Payment methods\n⚡ Delivery time\n🔄 Refund policy\n\n*Just type your question or click below!*"
        }
    
    def get_response(self, message):
        message_lower = message.lower()
        
        # Check all intents
        for intent, keywords in self.intents.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return self.responses.get(intent, self.responses["default"])
        
        # Check for plan-specific questions
        if any(day in message_lower for day in ['1 day', 'one day', '1d']):
            return "📆 *1 Day Plan - ₹120*\n\nPerfect for trying out! Get full access for 24 hours. Click 'Buy Key' to purchase!"
        
        if any(day in message_lower for day in ['7 day', 'seven day', '7d', 'week']):
            return "📆 *7 Days Plan - ₹220*\n\nMost popular plan! Great value for weekly usage. Click 'Buy Key' to purchase!"
        
        if any(day in message_lower for day in ['15 day', 'fifteen day', '15d']):
            return "📆 *15 Days Plan - ₹350* 🔥\n\n⭐ BEST VALUE! Save ₹120 compared to daily rate. Click 'Buy Key' to purchase!"
        
        if any(day in message_lower for day in ['30 day', 'thirty day', '30d', 'month']):
            return "📆 *30 Days Plan - ₹700*\n\nLong term plan! Best for regular users. Click 'Buy Key' to purchase!"
        
        # Check for greetings
        if any(word in message_lower for word in ['hi', 'hello', 'hey', 'namaste']):
            return "👋 *Hello!* Welcome to our store!\n\nType your question or click 'Buy Key' to get started!"
        
        return self.responses["default"]

ai = AIAssistant()

# Data files
DATA_FILE = "data.json"
KEYS_FILE = "keys.json"
PENDING_FILE = "pending.json"
SALES_FILE = "sales.json"

def load_json(file):
    if os.path.exists(file):
        with open(file, 'r') as f:
            return json.load(f)
    return {} if file == DATA_FILE else {"keys": []} if file == KEYS_FILE else []

def save_json(file, data):
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)

# ================== START ==================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    
    # Register user
    data = load_json(DATA_FILE)
    if str(user.id) not in data:
        data[str(user.id)] = {
            "name": user.first_name,
            "username": user.username,
            "joined": str(datetime.now()),
            "spent": 0,
            "purchases": 0
        }
        save_json(DATA_FILE, data)
    
    keyboard = [
        [InlineKeyboardButton("💰 Buy Key", callback_data="buy")],
        [InlineKeyboardButton("📦 My Keys", callback_data="mykeys")],
        [InlineKeyboardButton("👤 Account", callback_data="account")],
        [InlineKeyboardButton("❓ Help", callback_data="help")]
    ]
    
    welcome = f"🤖 *Welcome {user.first_name}!*\n\nI'm your AI Sales Assistant. I can help you buy premium keys instantly!\n\n✨ *Features:*\n• ⚡ Instant Delivery\n• 🔒 100% Working Keys\n• 💰 Best Prices\n• 🎁 Free Replacement\n\n*Type your question or click below!*"
    
    await update.message.reply_text(welcome, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

# ================== AI CHAT ==================
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    response = ai.get_response(user_message)
    
    keyboard = [[InlineKeyboardButton("💰 Buy Now", callback_data="buy")]]
    await update.message.reply_text(response, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

# ================== BUY SYSTEM ==================
async def buy_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    keyboard = []
    for key, plan in PLANS.items():
        keyboard.append([InlineKeyboardButton(plan['name'], callback_data=f"plan_{key}")])
    
    keyboard.append([InlineKeyboardButton("🔙 Back", callback_data="main")])
    
    await query.edit_message_text(
        "📦 *Select Your Plan*\n\nChoose the plan that suits you best:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def select_plan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    plan_id = query.data.split('_')[1]
    plan = PLANS[plan_id]
    context.user_data['plan_id'] = plan_id
    context.user_data['plan_days'] = plan['days']
    context.user_data['amount'] = plan['price']
    
    # Generate unique transaction ID
    txn_id = f"TXN{random.randint(10000, 99999)}{random.randint(100, 999)}"
    context.user_data['txn_id'] = txn_id
    
    keyboard = [
        [InlineKeyboardButton("✅ I Have Paid", callback_data="paid")],
        [InlineKeyboardButton("🔙 Back", callback_data="buy")]
    ]
    
    payment_msg = f"💳 *Payment Details*\n\n📦 Plan: {plan['name']}\n💰 Amount: ₹{plan['price']}\n🆔 Txn ID: `{txn_id}`\n\n📲 *Scan QR to Pay:*"
    
    await query.edit_message_text(payment_msg, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))
    
    # Send QR code
    await context.bot.send_photo(
        chat_id=query.message.chat_id,
        photo=QR_IMAGE,
        caption=f"🔑 *Complete Payment*\n\nUPI ID: `yourupi@bank`\nAmount: ₹{plan['price']}\nTxn ID: `{txn_id}`\n\n*After payment, click 'I Have Paid'*",
        parse_mode='Markdown'
    )

async def payment_done(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    await query.edit_message_text(
        "📸 *Send Payment Screenshot*\n\nPlease send the screenshot of your payment.\n\n*Note:* Screenshot should show:\n✅ Transaction ID\n✅ Amount\n✅ Payment status",
        parse_mode='Markdown'
    )
    return 1

async def handle_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.photo:
        await update.message.reply_text("❌ Please send a valid screenshot image!")
        return 1
    
    user = update.message.from_user
    plan_id = context.user_data.get('plan_id', '1')
    plan_days = context.user_data.get('plan_days', '1')
    amount = context.user_data.get('amount', '120')
    txn_id = context.user_data.get('txn_id', 'Unknown')
    
    # Save pending payment
    pending = load_json(PENDING_FILE)
    payment_id = len(pending)
    pending.append({
        "payment_id": payment_id,
        "user_id": user.id,
        "name": user.first_name,
        "username": user.username,
        "plan_id": plan_id,
        "plan_days": plan_days,
        "amount": amount,
        "txn_id": txn_id,
        "photo_id": update.message.photo[-1].file_id,
        "time": str(datetime.now()),
        "status": "pending"
    })
    save_json(PENDING_FILE, pending)
    
    # Notify admin
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Approve", callback_data=f"approve_{payment_id}")],
        [InlineKeyboardButton("❌ Reject", callback_data=f"reject_{payment_id}")]
    ])
    
    await context.bot.send_photo(
        chat_id=ADMIN_ID,
        photo=update.message.photo[-1].file_id,
        caption=f"💸 *New Payment Request*\n\n👤 User: {user.first_name}\n🆔 ID: `{user.id}`\n📦 Plan: {plan_days} Days\n💰 Amount: ₹{amount}\n🆔 Txn: `{txn_id}`\n⏰ Time: {datetime.now().strftime('%H:%M:%S')}",
        parse_mode='Markdown',
        reply_markup=keyboard
    )
    
    await update.message.reply_text(
        "✅ *Payment Screenshot Sent!*\n\n⏳ Admin will verify and send your key within 2-5 minutes.\n\n📌 Keep this chat open to receive your key!",
        parse_mode='Markdown'
    )
    return ConversationHandler.END

# ================== MY KEYS ==================
async def my_keys(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    sales = load_json(SALES_FILE)
    user_id = query.from_user.id
    user_keys = sales.get(str(user_id), [])
    
    if not user_keys:
        await query.edit_message_text(
            "📦 *My Keys*\n\nYou haven't purchased any keys yet!\n\nClick 'Buy Key' to get your first key! 🚀",
            parse_mode='Markdown'
        )
        return
    
    keys_text = "*Your Active Keys:*\n\n"
    for i, key_data in enumerate(user_keys, 1):
        keys_text += f"{i}. 🔑 `{key_data['key']}`\n   📅 Plan: {key_data['days']} Days\n   📆 Purchased: {key_data['date']}\n\n"
    
    await query.edit_message_text(keys_text, parse_mode='Markdown')

# ================== ACCOUNT ==================
async def account(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = str(query.from_user.id)
    data = load_json(DATA_FILE)
    user_data = data.get(user_id, {})
    sales = load_json(SALES_FILE)
    user_keys = sales.get(int(user_id), [])
    
    account_text = f"👤 *Your Account*\n\n"
    account_text += f"📛 Name: {user_data.get('name', 'Unknown')}\n"
    account_text += f"🔰 Joined: {user_data.get('joined', 'Unknown')[:10]}\n"
    account_text += f"💰 Total Spent: ₹{user_data.get('spent', 0)}\n"
    account_text += f"🔑 Keys Purchased: {len(user_keys)}\n"
    account_text += f"⭐ Status: Active\n\n"
    account_text += f"Need help? Contact @AdminSupport"
    
    await query.edit_message_text(account_text, parse_mode='Markdown')

# ================== HELP ==================
async def help_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    help_text = """❓ *Help Center*

📌 *How to Buy?*
1. Click 'Buy Key' button
2. Select your plan
3. Scan QR & pay
4. Send screenshot
5. Get key instantly

⏰ *Delivery Time:* 2-5 minutes
💳 *Payment:* UPI/Bank Transfer
🔄 *Refund:* No refunds, free replacement
👨‍💻 *Support:* @AdminSupport

*Just type your question!* 🤖"""
    
    await query.edit_message_text(help_text, parse_mode='Markdown')

async def main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("💰 Buy Key", callback_data="buy")],
        [InlineKeyboardButton("📦 My Keys", callback_data="mykeys")],
        [InlineKeyboardButton("👤 Account", callback_data="account")],
        [InlineKeyboardButton("❓ Help", callback_data="help")]
    ]
    
    await query.edit_message_text(
        "🏠 *Main Menu*\n\nSelect an option below:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ================== ADMIN PANEL ==================
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Unauthorized!")
        return
    
    keyboard = [
        [InlineKeyboardButton("➕ Add Key", callback_data="admin_addkey")],
        [InlineKeyboardButton("📊 Statistics", callback_data="admin_stats")],
        [InlineKeyboardButton("⏳ Pending Payments", callback_data="admin_pending")],
        [InlineKeyboardButton("👥 Users List", callback_data="admin_users")],
        [InlineKeyboardButton("💵 Sales Report", callback_data="admin_sales")],
        [InlineKeyboardButton("📨 Broadcast", callback_data="admin_broadcast")]
    ]
    
    await update.message.reply_text(
        "👑 *Admin Panel*\n\nWelcome Admin! Select an option:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def admin_add_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    await query.edit_message_text(
        "➕ *Add New Key*\n\nSend the key in this format:\n`/addkey YOUR_KEY_HERE`\n\nExample: `/addkey ABCD-EFGH-IJKL`",
        parse_mode='Markdown'
    )

async def add_key_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return
    
    if not context.args:
        await update.message.reply_text("❌ Usage: `/addkey YOUR_KEY`", parse_mode='Markdown')
        return
    
    key = " ".join(context.args)
    keys = load_json(KEYS_FILE)
    keys["keys"].append(key)
    save_json(KEYS_FILE, keys)
    
    await update.message.reply_text(f"✅ Key added successfully!\n\n🔑 Key: `{key}`\n📊 Total keys: {len(keys['keys'])}", parse_mode='Markdown')

async def admin_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = load_json(DATA_FILE)
    keys = load_json(KEYS_FILE)
    pending = load_json(PENDING_FILE)
    sales = load_json(SALES_FILE)
    
    total_users = len(data)
    total_keys = len(keys.get("keys", []))
    total_pending = len(pending)
    total_sales = sum(len(sales.get(str(uid), [])) for uid in data.keys())
    total_revenue = sum(user_data.get('spent', 0) for user_data in data.values())
    
    stats_text = f"📊 *Bot Statistics*\n\n"
    stats_text += f"👥 Total Users: {total_users}\n"
    stats_text += f"💰 Total Revenue: ₹{total_revenue}\n"
    stats_text += f"🔑 Total Sales: {total_sales}\n"
    stats_text += f"📦 Keys Available: {total_keys}\n"
    stats_text += f"⏳ Pending Orders: {total_pending}\n"
    stats_text += f"⭐ Active Users: {len([u for u in data.values() if u.get('spent', 0) > 0])}\n\n"
    stats_text += f"*Last Updated:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    await query.edit_message_text(stats_text, parse_mode='Markdown')

async def admin_pending(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    pending = load_json(PENDING_FILE)
    
    if not pending:
        await query.edit_message_text("✅ No pending payments!", parse_mode='Markdown')
        return
    
    text = f"⏳ *Pending Payments:* {len(pending)}\n\n"
    for i, p in enumerate(pending[:10], 1):
        text += f"{i}. 👤 {p['name']}\n   📦 {p['plan_days']} Days - ₹{p['amount']}\n   🆔 {p['txn_id']}\n\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back to Admin Panel", callback_data="admin_back")]]
    await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

async def admin_users(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = load_json(DATA_FILE)
    
    text = f"👥 *Users List:* {len(data)} total\n\n"
    for i, (uid, user) in enumerate(list(data.items())[:20], 1):
        text += f"{i}. {user['name']}\n   🆔 `{uid}`\n   💰 ₹{user.get('spent', 0)}\n\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]]
    await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

async def admin_sales(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = load_json(DATA_FILE)
    sales = load_json(SALES_FILE)
    
    text = f"💵 *Sales Report*\n\n"
    text += f"📊 Total Revenue: ₹{sum(u.get('spent', 0) for u in data.values())}\n"
    text += f"🔑 Total Keys Sold: {sum(len(sales.get(str(uid), [])) for uid in data.keys())}\n\n"
    text += f"*Plan-wise Sales:*\n"
    
    plan_sales = {"1": 0, "7": 0, "15": 0, "30": 0}
    for uid in data.keys():
        for key_data in sales.get(str(uid), []):
            plan_sales[key_data['plan_id']] += 1
    
    text += f"📆 1 Day: {plan_sales['1']} keys\n"
    text += f"📆 7 Days: {plan_sales['7']} keys\n"
    text += f"📆 15 Days: {plan_sales['15']} keys\n"
    text += f"📆 30 Days: {plan_sales['30']} keys\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]]
    await query.edit_message_text(text, parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

async def admin_broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['broadcast'] = True
    await query.edit_message_text(
        "📨 *Broadcast Message*\n\nSend me the message you want to broadcast to all users.\n\n*Note:* Send /cancel to cancel.",
        parse_mode='Markdown'
    )
    return 1

async def handle_broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return ConversationHandler.END
    
    message = update.message.text
    data = load_json(DATA_FILE)
    
    success = 0
    failed = 0
    
    await update.message.reply_text("📤 Broadcasting message...")
    
    for user_id in data.keys():
        try:
            await context.bot.send_message(
                chat_id=int(user_id),
                text=f"📢 *Announcement*\n\n{message}",
                parse_mode='Markdown'
            )
            success += 1
        except:
            failed += 1
    
    await update.message.reply_text(f"✅ Broadcast complete!\n\n✅ Sent: {success}\n❌ Failed: {failed}")
    return ConversationHandler.END

# ================== APPROVE/REJECT ==================
async def approve_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    payment_id = int(query.data.split('_')[1])
    pending = load_json(PENDING_FILE)
    
    if payment_id >= len(pending):
        await query.edit_message_text("❌ Payment request not found!")
        return
    
    payment = pending[payment_id]
    
    # Get key
    keys = load_json(KEYS_FILE)
    if not keys["keys"]:
        await query.edit_message_text("❌ No keys available!\n\nUse /addkey to add keys.", parse_mode='Markdown')
        return
    
    key = keys["keys"].pop(0)
    save_json(KEYS_FILE, keys)
    
    # Save to user's keys
    sales = load_json(SALES_FILE)
    user_id_str = str(payment["user_id"])
    if user_id_str not in sales:
        sales[user_id_str] = []
    
    sales[user_id_str].append({
        "key": key,
        "plan_id": payment["plan_id"],
        "days": payment["plan_days"],
        "amount": payment["amount"],
        "date": str(datetime.now()),
        "txn_id": payment["txn_id"]
    })
    save_json(SALES_FILE, sales)
    
    # Update user stats
    data = load_json(DATA_FILE)
    if user_id_str in data:
        data[user_id_str]["spent"] = data[user_id_str].get("spent", 0) + int(payment["amount"])
        data[user_id_str]["purchases"] = data[user_id_str].get("purchases", 0) + 1
        save_json(DATA_FILE, data)
    
    # Send key to user
    await context.bot.send_message(
        chat_id=payment["user_id"],
        text=f"✅ *Payment Approved!*\n\n🔑 *Your Key:* `{key}`\n📦 Plan: {payment['plan_days']} Days\n💰 Amount: ₹{payment['amount']}\n⏰ Valid for {payment['plan_days']} days\n\n📌 *Instructions:*\n1. Copy the key\n2. Use immediately\n3. Contact for support\n\n🎉 Enjoy your purchase!",
        parse_mode='Markdown'
    )
    
    # Remove from pending
    pending.pop(payment_id)
    save_json(PENDING_FILE, pending)
    
    await query.edit_message_text(f"✅ Payment approved! Key sent to {payment['name']}.\n\n🔑 Key: `{key}`", parse_mode='Markdown')

async def reject_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    payment_id = int(query.data.split('_')[1])
    pending = load_json(PENDING_FILE)
    
    if payment_id >= len(pending):
        await query.edit_message_text("❌ Payment request not found!")
        return
    
    payment = pending[payment_id]
    
    await context.bot.send_message(
        chat_id=payment["user_id"],
        text="❌ *Payment Rejected*\n\nYour payment could not be verified.\n\nPossible reasons:\n• Invalid screenshot\n• Wrong amount\n• Transaction failed\n\nPlease contact @AdminSupport for assistance.",
        parse_mode='Markdown'
    )
    
    pending.pop(payment_id)
    save_json(PENDING_FILE, pending)
    
    await query.edit_message_text(f"✅ Payment rejected for {payment['name']}")

async def admin_back(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("➕ Add Key", callback_data="admin_addkey")],
        [InlineKeyboardButton("📊 Statistics", callback_data="admin_stats")],
        [InlineKeyboardButton("⏳ Pending Payments", callback_data="admin_pending")],
        [InlineKeyboardButton("👥 Users List", callback_data="admin_users")],
        [InlineKeyboardButton("💵 Sales Report", callback_data="admin_sales")],
        [InlineKeyboardButton("📨 Broadcast", callback_data="admin_broadcast")]
    ]
    
    await query.edit_message_text(
        "👑 *Admin Panel*\n\nWelcome Admin! Select an option:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ================== MAIN ==================
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Conversation handlers
    conv_payment = ConversationHandler(
        entry_points=[CallbackQueryHandler(payment_done, pattern="paid")],
        states={1: [MessageHandler(filters.PHOTO, handle_screenshot)]},
        fallbacks=[CommandHandler("cancel", lambda u,c: ConversationHandler.END)]
    )
    
    conv_broadcast = ConversationHandler(
        entry_points=[CallbackQueryHandler(admin_broadcast, pattern="admin_broadcast")],
        states={1: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_broadcast)]},
        fallbacks=[CommandHandler("cancel", lambda u,c: ConversationHandler.END)]
    )
    
    # Command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("addkey", add_key_command))
    
    # Callback handlers
    app.add_handler(CallbackQueryHandler(buy_menu, pattern="buy"))
    app.add_handler(CallbackQueryHandler(select_plan, pattern="plan_"))
    app.add_handler(CallbackQueryHandler(my_keys, pattern="mykeys"))
    app.add_handler(CallbackQueryHandler(account, pattern="account"))
    app.add_handler(CallbackQueryHandler(help_menu, pattern="help"))
    app.add_handler(CallbackQueryHandler(main_menu, pattern="main"))
    
    # Admin callbacks
    app.add_handler(CallbackQueryHandler(admin_add_key, pattern="admin_addkey"))
    app.add_handler(CallbackQueryHandler(admin_stats, pattern="admin_stats"))
    app.add_handler(CallbackQueryHandler(admin_pending, pattern="admin_pending"))
    app.add_handler(CallbackQueryHandler(admin_users, pattern="admin_users"))
    app.add_handler(CallbackQueryHandler(admin_sales, pattern="admin_sales"))
    app.add_handler(CallbackQueryHandler(admin_back, pattern="admin_back"))
    
    # Payment callbacks
    app.add_handler(CallbackQueryHandler(approve_payment, pattern="approve_"))
    app.add_handler(CallbackQueryHandler(reject_payment, pattern="reject_"))
    
    # Conversation handlers
    app.add_handler(conv_payment)
    app.add_handler(conv_broadcast)
    
    # Message handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    
    print("🤖 AI Bot is running perfectly!")
    app.run_polling()

if __name__ == "__main__":
    main()