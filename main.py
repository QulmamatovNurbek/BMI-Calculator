import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import scrolledtext, messagebox
import tkinter as tk


# ─────────────────────────────────────────────
#  BMI Hisoblash Mantiq
# ─────────────────────────────────────────────
def get_bmi_info(bmi):
    if bmi < 16:
        return ("O'ta Ozg'inlik", "danger", "#e74c3c",
                "⚠️ HOLAT: O'ta ozg'inlik (Severe Thinness) — BMI < 16\n\n"
                "Sizning vazningiz sog'lik uchun xavfli darajada past. Immunitet "
                "tizimi, suyaklar va ichki organlar jiddiy zarar ko'rishi mumkin.\n\n"
                "🔴 DARHOL SHIFOKORGA MUROJAAT QILING!\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Diyetolog va shifokor bilan birgalikda parhez tuzing\n"
                "  • Kunlik kaloriyani 2500-3000 kcal ga oshiring\n"
                "  • Oqsilli taomlar: go'sht, tuxum, yog'li baliq, yong'oqlar\n"
                "  • Katta porsiyalarda emas, lekin tez-tez (5-6 marta) ovqatlaning\n"
                "  • Qon va gormon tahlillaridan o'ting")
    elif bmi < 17:
        return ("O'rtacha Ozg'inlik", "warning", "#f39c12",
                "⚠️ HOLAT: O'rtacha ozg'inlik (Moderate Thinness) — BMI 16–17\n\n"
                "Tanangiz ozuqa moddalari yetishmasligidan aziyat chekmoqda.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Kundalik oziqlanishni kuchaytiring\n"
                "  • Protein va yog'lar miqdorini oshiring\n"
                "  • Yengil og'irlik mashqlari bilan mushak yig'ing\n"
                "  • Shifokor ko'rigidan o'tish tavsiya etiladi")
    elif bmi < 18.5:
        return ("Yengil Ozg'inlik", "warning", "#f39c12",
                "ℹ️ HOLAT: Yengil ozg'inlik (Mild Thinness) — BMI 17–18.5\n\n"
                "Siz me'yordan biroz past, ammo katta xavf yo'q. Biroz vazn qo'shish kerak.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Ovqatlanishga avvalgi vaqtdan ko'proq e'tibor bering\n"
                "  • Kaloriyali va foydali taomlar iste'mol qiling\n"
                "  • Mashqlar orqali mushak massasini oshiring\n"
                "  • Kuniga 8 stakan suv iching")
    elif bmi < 25:
        return ("Normal Vazn ✅", "success", "#2ecc71",
                "✅ HOLAT: Ideal vazn (Normal) — BMI 18.5–24.9\n\n"
                "Tabriklaymiz! Sizning BMI ko'rsatkichingiz to'liq me'yorda. "
                "Bu uzoq umr, sog'lom yurak va kuchli immunitetning belgisi!\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Shu turmush tarzingizni davom ettiring!\n"
                "  • Haftasiga kamida 150 daqiqa o'rta intensivlikdagi sport\n"
                "  • Ko'p suv va sabzavot, oz shirinlik va fast food\n"
                "  • Muntazam tibbiy ko'rik (yiliga 1 marta)")
    elif bmi < 30:
        return ("Ortiqcha Vazn", "warning", "#f39c12",
                "⚠️ HOLAT: Ortiqcha vazn (Overweight) — BMI 25–29.9\n\n"
                "Siz me'yordan biroz og'irroqsiz. Hozirdan choralar ko'rilmasa, "
                "keyinchalik semizlik va kasalliklarga olib kelishi mumkin.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Kunlik kaloriyani 300-500 kcal ga kamaytiring\n"
                "  • Shirinliklar, oq non va gazli ichimliklarni cheklang\n"
                "  • Kuniga 30+ daqiqa faol harakat (yurish, yugurish)\n"
                "  • Ko'proq sabzavot, meva va limon suvi iching\n"
                "  • Uyquga vaqt ajrating (7-8 soat)")
    elif bmi < 35:
        return ("Semizlik I daraja", "danger", "#e74c3c",
                "🔴 HOLAT: Semizlik 1-daraja (Obesity Class I) — BMI 30–34.9\n\n"
                "Bu bosqichda yurak xastaligi, diabet va qon bosimi xavfi keskin oshadi.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Shifokor va endokrinolog bilan maslahatlashing\n"
                "  • Qat'iy parhez: yog'li, qovurilgan va shirinliklardan voz keching\n"
                "  • Kuniga 45-60 daqiqa o'rta intensivlikdagi sport (yurish, suzish)\n"
                "  • Qand va xolesterol darajasini nazorat qiling\n"
                "  • Ovqat portsilarini ancha kamaytiring")
    elif bmi < 40:
        return ("Semizlik II daraja", "danger", "#e74c3c",
                "🔴 HOLAT: Semizlik 2-daraja (Obesity Class II) — BMI 35–39.9\n\n"
                "Jiddiy tibbiy muammo. Nafas qisishi, bo'g'im og'riqlari va yurak "
                "yetishmovchiligi xavfi yuqori.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • ZUDLIK BILAN shifokor nazoratiga o'ting\n"
                "  • Tibbiy parhez dasturiga qo'shiling\n"
                "  • Og'ir sport turlari taqiqlangan — faqat yurish va suzish\n"
                "  • Kalloriya hisobini olib boring (app orqali)\n"
                "  • Ba'zi holatlarda tibbiy muolaja tavsiya etiladi")
    else:
        return ("O'ta Semizlik III daraja", "danger", "#c0392b",
                "🚨 HOLAT: O'ta semizlik (Extreme Obesity) — BMI ≥ 40\n\n"
                "Bu sog'liq uchun HAYoTIY xavfli holat. Darhol tibbiy yordam oling.\n\n"
                "📋 TAVSIYALAR:\n"
                "  • Darhol shifohonaga murojaat qiling\n"
                "  • Mustaqil og'ir sport taqiqlangan\n"
                "  • Tibbiy kuzatuv ostida ozish dasturi boshlang\n"
                "  • Bariatrik jarrohlik haqida shifokor bilan maslahatlashing\n"
                "  • Har kuni qon bosimini nazorat qiling")


def calculate_bmi(event=None):
    try:
        weight_str = weight_var.get().strip().replace(',', '.')
        height_str = height_var.get().strip().replace(',', '.')

        if not weight_str or not height_str:
            messagebox.showwarning("Ma'lumot yetishmayapti", "Iltimos, vazn va bo'yni kiriting!")
            return

        weight = float(weight_str)
        height = float(height_str)

        if height > 3.0:
            height = height / 100.0

        if weight <= 0 or height <= 0:
            messagebox.showwarning("Xato qiymat", "Vazn va bo'y 0 dan katta bo'lishi shart!")
            return
        if weight > 500 or height > 3.0:
            messagebox.showwarning("Xato qiymat", "Iltimos, to'g'ri qiymatlar kiriting.\nVazn: 1-500 kg | Bo'y: 50-300 sm")
            return

        bmi = round(weight / (height ** 2), 1)
        category, style, color, advice = get_bmi_info(bmi)

        # Natijalarni yangilash
        bmi_value_label.config(text=str(bmi))
        bmi_category_label.config(text=category)

        # Ideal vazn diapazoni
        ideal_min = round(18.5 * (height ** 2), 1)
        ideal_max = round(24.9 * (height ** 2), 1)
        ideal_label.config(text=f"Ideal vazn: {ideal_min} – {ideal_max} kg")

        # Rangni o'zgartirish
        bmi_value_label.config(foreground=color)
        bmi_category_label.config(foreground=color)

        # Meter yangilash
        meter.configure(amountused=min(bmi, 50), subtext=category, bootstyle=style)

        # Tavsiyalar matni
        advice_box.config(state=NORMAL)
        advice_box.delete(1.0, END)
        advice_box.insert(END, advice)
        advice_box.config(state=DISABLED)

        # Natija freymi ko'rsatilsin
        result_card.pack(fill=X, pady=(0, 15))

    except ValueError:
        messagebox.showerror("Xato", "Iltimos, faqat raqam kiriting!\nMasalan: Vazn → 70  |  Bo'y → 175")


# ─────────────────────────────────────────────
#  Asosiy Oyna
# ─────────────────────────────────────────────
app = ttk.Window(themename="cyborg")
app.title("⚕️ Pro BMI Kalkulyator")
app.geometry("900x700")
app.resizable(True, True)
app.eval('tk::PlaceWindow . center')

# Scroll uchun Canvas
canvas = tk.Canvas(app, highlightthickness=0)
scrollbar = ttk.Scrollbar(app, orient=VERTICAL, command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=RIGHT, fill=Y)
canvas.pack(side=LEFT, fill=BOTH, expand=True)

main_container = ttk.Frame(canvas)
canvas_window = canvas.create_window((0, 0), window=main_container, anchor=NW)

def on_frame_configure(e):
    canvas.configure(scrollregion=canvas.bbox("all"))
def on_canvas_configure(e):
    canvas.itemconfig(canvas_window, width=e.width)

main_container.bind("<Configure>", on_frame_configure)
canvas.bind("<Configure>", on_canvas_configure)
canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

# ─── HEADER ───────────────────────────────────
header = ttk.Frame(main_container)
header.pack(fill=X, padx=40, pady=(30, 10))

ttk.Label(header, text="⚕️ PRO BMI KALKULYATOR",
          font=("Segoe UI Black", 30), bootstyle="info").pack()
ttk.Label(header, text="Tana Vazni Indeksini hisoblang va tibbiy maslahat oling",
          font=("Segoe UI", 12, "italic"), bootstyle="secondary").pack(pady=(5, 0))

ttk.Separator(main_container).pack(fill=X, padx=40, pady=15)

# ─── IKKI USTUNLI QUTI ───────────────────────
columns = ttk.Frame(main_container)
columns.pack(fill=BOTH, padx=40, pady=10, expand=True)

# ── CHAP USTUN: Kiritish ──────────────────────
left = ttk.Frame(columns, width=300)
left.pack(side=LEFT, fill=Y, padx=(0, 20))
left.pack_propagate(False)

ttk.Label(left, text="📋 KIRITISH", font=("Segoe UI", 13, "bold"),
          bootstyle="info").pack(anchor=W, pady=(0, 10))

# Jins
ttk.Label(left, text="Jinsingiz:", font=("Segoe UI", 11, "bold")).pack(anchor=W)
gender_var = ttk.StringVar(value="Erkak")
gf = ttk.Frame(left)
gf.pack(fill=X, pady=(5, 15))
ttk.Radiobutton(gf, text="👨 Erkak", value="Erkak", variable=gender_var,
                bootstyle="info-toolbutton").pack(side=LEFT, fill=X, expand=True, padx=(0, 5))
ttk.Radiobutton(gf, text="👩 Ayol", value="Ayol", variable=gender_var,
                bootstyle="info-toolbutton").pack(side=LEFT, fill=X, expand=True)

# Yosh
ttk.Label(left, text="Yoshingiz:", font=("Segoe UI", 11, "bold")).pack(anchor=W)
age_var = ttk.IntVar(value=25)
age_spin = ttk.Spinbox(left, from_=5, to=120, textvariable=age_var,
                       font=("Segoe UI", 13), bootstyle="info")
age_spin.pack(fill=X, pady=(5, 15), ipady=5)

# Bo'y
ttk.Label(left, text="📏 Bo'yingiz (sm yoki m):", font=("Segoe UI", 11, "bold")).pack(anchor=W)
height_var = ttk.StringVar()
height_entry = ttk.Entry(left, textvariable=height_var, font=("Segoe UI", 16),
                         justify=CENTER, bootstyle="info")
height_entry.pack(fill=X, pady=(5, 3), ipady=8)
ttk.Label(left, text="Misol: 175 yoki 1.75", font=("Segoe UI", 9),
          bootstyle="secondary").pack(anchor=W, pady=(0, 15))

# Vazn
ttk.Label(left, text="⚖️ Vazningiz (kg):", font=("Segoe UI", 11, "bold")).pack(anchor=W)
weight_var = ttk.StringVar()
weight_entry = ttk.Entry(left, textvariable=weight_var, font=("Segoe UI", 16),
                         justify=CENTER, bootstyle="info")
weight_entry.pack(fill=X, pady=(5, 3), ipady=8)
ttk.Label(left, text="Misol: 70", font=("Segoe UI", 9),
          bootstyle="secondary").pack(anchor=W, pady=(0, 20))

# ── HISOBLASH TUGMASI ──
calc_btn = ttk.Button(
    left,
    text="🔬  HISOBLASH",
    bootstyle="success",
    command=calculate_bmi,
    width=28
)
calc_btn.pack(fill=X, ipady=14)

# ── O'NG USTUN: Natija ───────────────────────
right = ttk.Frame(columns)
right.pack(side=LEFT, fill=BOTH, expand=True)

ttk.Label(right, text="📊 NATIJA", font=("Segoe UI", 13, "bold"),
          bootstyle="info").pack(anchor=W, pady=(0, 10))

# Natija Karti
result_card = ttk.LabelFrame(right, text=" BMI Ko'rsatkichi ")
# (dastlab yashirin — hisoblashdan keyin ko'rinadi)
result_card.pack(fill=X, pady=(0, 15))

result_inner = ttk.Frame(result_card)
result_inner.pack(fill=X, padx=15, pady=15)

# Meter
meter = ttk.Meter(
    result_inner,
    metersize=170,
    amountused=0,
    metertype="semi",
    subtext="Kutilyapti",
    interactive=False,
    bootstyle="secondary",
    textright="",
    textfont="-size 24 -weight bold",
    subtextfont="-size 10 -weight bold",
    amounttotal=50,
)
meter.pack(side=LEFT)

# Natija matn
rtext = ttk.Frame(result_inner)
rtext.pack(side=LEFT, fill=BOTH, expand=True, padx=(20, 10))

bmi_value_label = ttk.Label(rtext, text="—", font=("Segoe UI Black", 42),
                             bootstyle="secondary")
bmi_value_label.pack(anchor=W)

bmi_category_label = ttk.Label(rtext, text="Natija kutilmoqda", font=("Segoe UI", 16, "bold"),
                                bootstyle="secondary", wraplength=230)
bmi_category_label.pack(anchor=W, pady=(5, 10))

ideal_label = ttk.Label(rtext, text="", font=("Segoe UI", 11), bootstyle="secondary")
ideal_label.pack(anchor=W)

ttk.Label(rtext, text="✅ Me'yor: 18.5 – 24.9", font=("Segoe UI", 10, "bold"),
          bootstyle="success").pack(anchor=W, pady=(8, 0))

# Tibbiy Tavsiyalar
advice_lf = ttk.LabelFrame(right, text=" 🩺 Tibbiy Tavsiyalar va Xulosa ")
advice_lf.pack(fill=BOTH, expand=True)

advice_box = scrolledtext.ScrolledText(
    advice_lf,
    font=("Segoe UI", 12),
    wrap=WORD,
    height=14,
    relief="flat",
    padx=12,
    pady=12,
    bd=0
)
advice_box.pack(fill=BOTH, expand=True, padx=5, pady=5)
advice_box.insert(END,
    "Ma'lumotlaringizni chap tomonga kiriting va\n"
    "«🔬 HISOBLASH» tugmasini bosing.\n\n"
    "Dastur sizning BMI ko'rsatkichingizni hisoblaydi va\n"
    "shaxsiy tibbiy tavsiyalar taqdim etadi."
)
advice_box.config(state=DISABLED)

# ─── PASTKI MA'LUMOT ──────────────────────────
ttk.Separator(main_container).pack(fill=X, padx=40, pady=15)
ttk.Label(main_container,
          text="ℹ️  BMI — Tana Vazni Indeksi | Formulasi: vazn(kg) ÷ bo'y²(m)  |  WHO standartlari asosida",
          font=("Segoe UI", 10), bootstyle="secondary").pack(pady=(0, 20))

# ─── Shortcutlar ─────────────────────────────
height_entry.bind('<Return>', calculate_bmi)
weight_entry.bind('<Return>', calculate_bmi)
weight_entry.focus()

app.mainloop()
