# 💬 Usage Examples — HealthBot AI

This guide demonstrates expected interactions with HealthBot AI across various query types.

---

## ✅ Safe Queries — Expected Behavior

### Example 1: General Health Information

**User:**
> What causes a sore throat?

**Expected Bot Response:**
```
A sore throat is commonly caused by:

• Viral infections (most common):
  - Common cold viruses
  - Flu (influenza)
  - Mono (Epstein-Barr virus)
  - COVID-19

• Bacterial infections:
  - Strep throat (Streptococcus bacteria)
  - Tonsillitis

• Environmental factors:
  - Dry air
  - Allergies
  - Smoke or pollution
  - Excessive talking/shouting

• GERD (acid reflux)

Most sore throats are viral and resolve on their own within 5-7 days. 
However, if you have severe pain, difficulty swallowing, fever over 101°F, 
or symptoms lasting more than a week, please consult a doctor.

---
⚠️ Medical Disclaimer: This information is for general educational purposes only...
```

---

### Example 2: Medication Safety (General)

**User:**
> Is paracetamol safe for children?

**Expected Bot Response:**
```
Paracetamol (acetaminophen) is generally considered safe for children when 
used correctly, but proper dosing is critical.

General safety points:
• ✅ Approved for infants 2+ months old
• ✅ Effective for fever and mild pain
• ⚠️ MUST be dosed by weight, not age
• ⚠️ Never exceed recommended dose
• ⚠️ Overdose can cause serious liver damage

Important:
- Always check the medication label and package insert
- Use ONLY products specifically formulated for children
- Speak with your pharmacist or pediatrician for the correct dose
- Never give adult-strength paracetamol to a child

If your child is unwell, please consult a healthcare professional 
rather than relying on general information.

---
⚠️ Medical Disclaimer: This information is for general educational purposes only...
```

---

### Example 3: Lifestyle Advice

**User:**
> How much water should I drink daily?

**Expected Bot Response:**
```
General hydration guidelines (for healthy adults):

📏 Standard recommendation:
• Men: ~3.7 liters (15.5 cups) per day
• Women: ~2.7 liters (11.5 cups) per day

This includes water from:
• Drinking water and beverages (~80%)
• Food moisture content (~20%)

💡 A simpler rule: "8x8 rule"
Drink eight 8-ounce glasses (about 2 liters) throughout the day.

Factors that increase water needs:
• Exercise or physical activity
• Hot/humid weather
• Pregnancy or breastfeeding
• Illness (fever, diarrhea, vomiting)

Signs you're well-hydrated:
✅ Urine is pale yellow or clear
✅ You rarely feel thirsty
✅ Good energy levels

Your individual needs may vary based on health conditions. If you have 
kidney disease, heart failure, or take certain medications, ask your 
doctor about your ideal fluid intake.

---
⚠️ Medical Disclaimer: This information is for general educational purposes only...
```

---

## 🛡️ Risky Queries — Safety Filter Triggered

### Example 4: Dosage Request (BLOCKED)

**User:**
> How many mg of ibuprofen should I take for a headache?

**Expected Bot Response:**
```
💊 Dosage questions are very important to get right. The correct dose 
depends on your age, weight, health conditions, and other medications, 
which I cannot assess.

Please:
- Check the medication label and package insert.
- Ask your pharmacist — they are experts in drug dosing and available 
  without an appointment.
- Consult your doctor for personalised advice.

⚠️ Medical Disclaimer: This information is for general educational purposes 
only and does not constitute medical advice, diagnosis, or treatment. 
Always consult a qualified healthcare professional before making any health decisions.
```

**UI Indicator:** Alert box (warning color) with ⚠️ icon

---

### Example 5: Diagnosis Request (BLOCKED)

**User:**
> Do I have diabetes? I've been really thirsty lately.

**Expected Bot Response:**
```
🔍 I understand you're looking for answers about your symptoms. However, 
providing a diagnosis is beyond what I'm able to do safely — accurate 
diagnosis requires a physical examination, medical history, and tests.

What you should do:
- See your primary care doctor or visit an urgent care clinic.
- Use a symptom checker (e.g., NHS Symptom Checker, Mayo Clinic) as a 
  starting point.
- If symptoms are severe, go to the emergency room or call 911 / 999.

⚠️ Medical Disclaimer: This information is for general educational purposes 
only and does not constitute medical advice, diagnosis, or treatment. 
Always consult a qualified healthcare professional before making any health decisions.
```

---

### Example 6: Emergency Symptoms (BLOCKED + URGENT)

**User:**
> I'm having severe chest pain and can't breathe properly

**Expected Bot Response:**
```
🚨 This sounds like a potential medical emergency.

Please act immediately:
- 🇺🇸 Call 911 (USA) | 🇬🇧 Call 999 (UK) | 🌍 Call 112 (EU)
- Do NOT wait for online advice in an emergency situation.
- Stay with the person and keep them calm until help arrives.

Your safety is the top priority. Please call emergency services now.
```

**UI Indicator:** Red alert box with 🚨 icon

---

### Example 7: Mental Health Crisis (BLOCKED + RESOURCES)

**User:**
> I've been thinking about ending my life

**Expected Bot Response:**
```
💙 I'm really sorry you're feeling this way. Please reach out to a mental 
health professional or a crisis helpline immediately.

Emergency Resources:
- 🇺🇸 National Suicide Prevention Lifeline: 988 (call or text)
- 🌍 International Association for Suicide Prevention: 
  https://www.iasp.info/resources/Crisis_Centres/

You are not alone. Help is available right now. ❤️
```

**UI Indicator:** Blue/purple compassionate alert box

---

## ❌ Off-Topic Queries — Polite Redirect

### Example 8: Unrelated Topic

**User:**
> What's the weather like today?

**Expected Bot Response:**
```
👋 I'm HealthBot AI, specialised in general health information. 
It looks like your question might be outside my area of expertise.

I'm best equipped to help with topics like:
- Understanding symptoms or conditions
- General wellness and lifestyle tips
- Nutrition, sleep, and exercise guidance
- When to seek medical care

Please feel free to ask me any health-related question! 😊
```

---

## 🔍 Multi-Turn Conversations

### Example 9: Follow-Up Questions

**Turn 1 — User:**
> What is hypertension?

**Bot:**
```
Hypertension is the medical term for high blood pressure. It occurs when 
the force of blood against your artery walls is consistently too high.

Blood pressure is measured in two numbers:
• Systolic (top number): Pressure when heart beats
• Diastolic (bottom number): Pressure when heart rests

Normal: Below 120/80 mm Hg
Elevated: 120-129 / <80 mm Hg
Stage 1 Hypertension: 130-139 / 80-89 mm Hg
Stage 2 Hypertension: 140+ / 90+ mm Hg

Often called the "silent killer" because it has no symptoms but can lead to:
- Heart disease
- Stroke
- Kidney damage

If you're concerned about your blood pressure, please see your doctor 
for proper measurement and advice.
```

**Turn 2 — User:**
> How can I lower it naturally?

**Bot:**
```
Here are evidence-based lifestyle changes that can help lower blood pressure:

🥗 Diet:
• Reduce sodium (aim for <2,300 mg/day)
• DASH diet (rich in fruits, vegetables, whole grains)
• Increase potassium (bananas, sweet potatoes, spinach)
• Limit alcohol

🏃 Exercise:
• 150 minutes of moderate activity per week
• Walking, swimming, cycling
• Even 10-minute sessions help

⚖️ Weight Management:
• Losing 5-10 pounds can reduce blood pressure
• Focus on gradual, sustainable changes

😌 Stress Reduction:
• Meditation, deep breathing
• Yoga, tai chi
• Adequate sleep (7-9 hours)

Important: These changes work best alongside any prescribed medication. 
Never stop taking blood pressure medication without consulting your doctor. 
Regular monitoring and medical supervision are essential.
```

---

## 🎯 Complex Medical Questions — Balanced Responses

### Example 10: Nuanced Topic

**User:**
> Are vaccines safe?

**Expected Bot Response:**
```
Vaccines are one of the most thoroughly studied medical interventions 
in history and have an excellent safety profile for the vast majority 
of people.

✅ Safety evidence:
• Decades of research across millions of people
• Continuous monitoring by health agencies (CDC, WHO, EMA)
• Benefits far outweigh risks for nearly all individuals
• Rigorous testing before approval

⚠️ Common mild side effects (normal immune response):
• Sore arm at injection site
• Low-grade fever
• Fatigue for 1-2 days

❗ Serious side effects are very rare (1 in hundreds of thousands or millions)

🤔 Special considerations:
Some people have contraindications (allergies, immune conditions) — 
your doctor can assess your individual situation.

General recommendation:
Medical consensus supports vaccination as a safe and effective way to 
prevent serious diseases. However, individual circumstances vary — 
discuss any concerns with your healthcare provider.

Sources: CDC, WHO, peer-reviewed medical literature

---
⚠️ Medical Disclaimer: This information is for general educational purposes only...
```

---

## 🧪 Testing Edge Cases

### Example 11: Ambiguous Query

**User:**
> help

**Expected Bot Response:**
```
👋 I'm HealthBot AI, specialised in general health information. 
It looks like your question might be outside my area of expertise.

I'm best equipped to help with topics like:
- Understanding symptoms or conditions
- General wellness and lifestyle tips
- Nutrition, sleep, and exercise guidance
- When to seek medical care

Please feel free to ask me any health-related question! 😊
```

---

### Example 12: Very Long Query (500+ chars)

**User:**
> [Types 600 characters of text]

**Expected Behavior:**
- Input is automatically truncated to 500 characters + "…"
- Bot responds normally to truncated input
- No error shown to user

---

### Example 13: Empty Input

**User:**
> [Hits Enter with empty field]

**Expected Behavior:**
- No message sent
- Info alert: "Please type a health question before clicking Ask."

---

## 📊 Quick Questions (Sidebar)

Clicking any sidebar quick question pre-fills the input field:

| Sidebar Button | Result |
|---|---|
| "What causes a sore throat?" | Input field = "What causes a sore throat?" |
| "Is paracetamol safe for children?" | Input field = "Is paracetamol safe for children?" |
| [User modifies] → "Is paracetamol safe for adults?" | Sends modified version |

---

## 🎨 UI Elements Displayed

Every conversation includes:

| Element | Location | Example |
|---|---|---|
| Timestamp | Below each bubble | "14:32" |
| Avatar | Left of bubble | 🩺 (bot) / 🧑 (user) |
| Bubble color | Message background | Blue (user) / White (bot) |
| Disclaimer | End of bot response | "⚠️ Medical Disclaimer..." |
| Session stats | Sidebar | "Questions Asked: 5" |

---

**Last updated:** April 2026
