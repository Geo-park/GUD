import tkinter as tk
from tkinter import ttk, messagebox

# -----------------------
# Data roadmap SESUAI FOKUS PEMINATAN
# -----------------------
roadmap_data = {
    "UI/UX": {
        1: ["Bahasa Inggris", "Islam dan Sains", "Pancasila"],
        2: ["Bahasa Indonesia", "Kewarganegaraan", "Bahasa Arab"],
        3: ["Interaksi Manusia dan Komputer", "Bioinformatika"],
        4: ["Design UI/UX", "Analisis dan Desain Perangkat Lunak"],
        5: ["Etika dan Profesi", "Kewirausahaan", "Ilmu Al-Quran dan Tafsir"]
    },
    "Web Development": {
        1: ["Komputer Dasar", "Sistem Operasi", "Bahasa Inggris"],
        2: ["Basis Data", "Pengenalan Pemrograman", "Manajemen Informatika"],
        3: ["Pemrograman Web", "Pemrograman Berorientasi Objek", "Rekayasa Perangkat Lunak"],
        4: ["Pemrograman Web Lanjutan", "Pemrograman Berbasis Platform", "Cloud Computing", "Internet of Things"],
        5: ["Pemrograman Web Service", "Rekayasa Web", "Metodologi Penelitian"]
    },
    "Artificial Intelligence (AI)": {
        1: ["Algoritma dan Pemrograman", "Logika Matematika", "Kalkulus"],
        2: ["Struktur Data", "Aljabar Linier", "Organisasi dan Arsitektur Komputer"],
        3: ["Statistika", "Keamanan Data dan Informasi", "Matematika Diskrit"],
        4: ["Kecerdasan Buatan", "Pengolahan Citra Digital", "Kompleksitas Algoritma"],
        5: ["Pembelajaran Mesin", "Big Data", "Komputasi Paralel dan Terdistribusi"]
    }
}

# Daftar mata kuliah untuk kursioner (hanya yang ada di fokus peminatan)
all_mata_kuliah = [
    # UI/UX
    "Bahasa Inggris", "Islam dan Sains", "Pancasila",
    "Bahasa Indonesia", "Kewarganegaraan", "Bahasa Arab",
    "Interaksi Manusia dan Komputer", "Bioinformatika",
    "Design UI/UX", "Analisis dan Desain Perangkat Lunak",
    "Etika dan Profesi", "Kewirausahaan", "Ilmu Al-Quran dan Tafsir",
    # Web Development
    "Komputer Dasar", "Sistem Operasi",
    "Basis Data", "Pengenalan Pemrograman", "Manajemen Informatika",
    "Pemrograman Web", "Pemrograman Berorientasi Objek", "Rekayasa Perangkat Lunak",
    "Pemrograman Web Lanjutan", "Pemrograman Berbasis Platform", "Cloud Computing", "Internet of Things",
    "Pemrograman Web Service", "Rekayasa Web", "Metodologi Penelitian",
    # AI
    "Algoritma dan Pemrograman", "Logika Matematika", "Kalkulus",
    "Struktur Data", "Aljabar Linier", "Organisasi dan Arsitektur Komputer",
    "Statistika", "Keamanan Data dan Informasi", "Matematika Diskrit",
    "Kecerdasan Buatan", "Pengolahan Citra Digital", "Kompleksitas Algoritma",
    "Pembelajaran Mesin", "Big Data", "Komputasi Paralel dan Terdistribusi"
]

# Hapus duplikat dan urutkan
all_mata_kuliah = sorted(list(set(all_mata_kuliah)))

# Bobot berdasarkan fokus peminatan per semester
bobot_peminatan = {
    "UI/UX": {
        # Semester 1 - Fondasi Logika dan Pemrograman
        "Bahasa Inggris": 10.0,
        "Islam dan Sains": 8.0,
        "Pancasila": 8.0,
        # Semester 2 - Fondasi Komputasi dan Struktur Data
        "Bahasa Indonesia": 9.0,
        "Kewarganegaraan": 8.0,
        "Bahasa Arab": 8.0,
        # Semester 3 - Membangun Aplikasi dan Interaksi
        "Interaksi Manusia dan Komputer": 10.0,
        "Bioinformatika": 9.0,
        # Semester 4 - Pengembangan Lanjut & Spesialisasi
        "Design UI/UX": 10.0,
        "Analisis dan Desain Perangkat Lunak": 9.0,
        # Semester 5 - Integrasi
        "Etika dan Profesi": 8.0,
        "Kewirausahaan": 8.0,
        "Ilmu Al-Quran dan Tafsir": 7.0,
        # Pendukung
        "Pemrograman Web": 5.0,
        "Pemrograman Web Lanjutan": 4.0,
        "Rekayasa Perangkat Lunak": 3.0
    },
    "Web Development": {
        # Semester 1 - Fondasi Logika dan Pemrograman
        "Komputer Dasar": 10.0,
        "Sistem Operasi": 9.0,
        "Bahasa Inggris": 8.0,
        # Semester 2 - Fondasi Komputasi dan Struktur Data
        "Basis Data": 10.0,
        "Pengenalan Pemrograman": 9.0,
        "Manajemen Informatika": 8.0,
        # Semester 3 - Membangun Aplikasi dan Interaksi
        "Pemrograman Web": 10.0,
        "Pemrograman Berorientasi Objek": 10.0,
        "Rekayasa Perangkat Lunak": 9.0,
        # Semester 4 - Pengembangan Lanjut & Spesialisasi
        "Pemrograman Web Lanjutan": 10.0,
        "Pemrograman Berbasis Platform": 9.0,
        "Cloud Computing": 9.0,
        "Internet of Things": 8.0,
        # Semester 5 - Integrasi
        "Pemrograman Web Service": 10.0,
        "Rekayasa Web": 10.0,
        "Metodologi Penelitian": 7.0,
        # Pendukung
        "Struktur Data": 5.0,
        "Jaringan Komputer": 4.0
    },
    "Artificial Intelligence (AI)": {
        # Semester 1 - Fondasi Logika dan Pemrograman
        "Algoritma dan Pemrograman": 10.0,
        "Logika Matematika": 9.0,
        "Kalkulus": 9.0,
        # Semester 2 - Fondasi Komputasi dan Struktur Data
        "Struktur Data": 10.0,
        "Aljabar Linier": 9.0,
        "Organisasi dan Arsitektur Komputer": 8.0,
        # Semester 3 - Membangun Aplikasi dan Interaksi
        "Statistika": 10.0,
        "Keamanan Data dan Informasi": 9.0,
        "Matematika Diskrit": 9.0,
        # Semester 4 - Pengembangan Lanjut & Spesialisasi
        "Kecerdasan Buatan": 10.0,
        "Pengolahan Citra Digital": 10.0,
        "Kompleksitas Algoritma": 9.0,
        # Semester 5 - Integrasi
        "Pembelajaran Mesin": 10.0,
        "Big Data": 10.0,
        "Komputasi Paralel dan Terdistribusi": 9.0,
        # Pendukung
        "Bioinformatika": 5.0,
        "Pemrograman Berorientasi Objek": 4.0
    }
}

# -----------------------
# Utility: recommendation calc
# -----------------------
def hitung_rekomendasi(nilai_dict, minat_peminatan=None):
    hasil = {}
    detail_mk = {}
    
    for peminatan, bobot_mk in bobot_peminatan.items():
        total_nilai = 0.0
        total_bobot = 0.0
        mk_diisi = []
        
        for mk, bobot in bobot_mk.items():
            nilai = nilai_dict.get(mk, "").strip()
            if nilai != "":
                try:
                    fv = float(nilai)
                    fv = max(0.0, min(100.0, fv))
                    total_nilai += fv * bobot
                    total_bobot += bobot
                    mk_diisi.append((mk, fv, bobot))
                except ValueError:
                    pass
        
        if total_bobot > 0:
            hasil[peminatan] = round(total_nilai / total_bobot, 2)
        else:
            hasil[peminatan] = 0.0
        
        detail_mk[peminatan] = mk_diisi
        
        # Bonus minat 10% dari skor
        if minat_peminatan and minat_peminatan == peminatan and hasil[peminatan] > 0:
            bonus = round(hasil[peminatan] * 0.1, 2)
            hasil[peminatan] = round(hasil[peminatan] + bonus, 2)
    
    jurusan_terbaik = max(hasil, key=hasil.get)
    return jurusan_terbaik, hasil, detail_mk

def generate_alasan(peminatan, hasil, minat, detail_mk):
    alasan = []
    
    if minat and minat == peminatan:
        alasan.append(f"Minat Anda sesuai dengan peminatan {peminatan}")
    
    nilai = hasil[peminatan]
    mk_list = detail_mk.get(peminatan, [])
    
    if len(mk_list) > 0:
        # Hitung jumlah MK dengan nilai tinggi
        mk_tinggi = sum(1 for _, n, _ in mk_list if n >= 80)
        if mk_tinggi > 0:
            alasan.append(f"Anda memiliki {mk_tinggi} mata kuliah dengan nilai sangat baik (≥80) yang relevan dengan {peminatan}")
        
        alasan.append(f"Total {len(mk_list)} mata kuliah relevan telah Anda ambil")
    
    if nilai >= 85:
        alasan.append(f"Skor rata-rata berbobot Anda sangat tinggi ({nilai})")
    elif nilai >= 75:
        alasan.append(f"Skor rata-rata berbobot Anda baik ({nilai})")
    elif nilai >= 65:
        alasan.append(f"Skor rata-rata berbobot Anda cukup baik ({nilai})")
    else:
        if nilai > 0:
            alasan.append(f"Berdasarkan analisis skor berbobot ({nilai}), ini peminatan yang paling cocok")
        else:
            alasan.append("Anda belum mengambil mata kuliah yang relevan dengan peminatan ini")
    
    sorted_hasil = sorted(hasil.items(), key=lambda x: x[1], reverse=True)
    if len(sorted_hasil) > 1:
        selisih = sorted_hasil[0][1] - sorted_hasil[1][1]
        if selisih > 15:
            alasan.append(f"Keunggulan nilai Anda pada {peminatan} sangat signifikan dibanding peminatan lain (selisih {selisih:.2f} poin)")
        elif selisih > 5:
            alasan.append(f"Nilai Anda pada {peminatan} lebih unggul dibanding peminatan lain")
    
    if not alasan:
        alasan.append("Silakan isi nilai mata kuliah untuk mendapatkan rekomendasi yang lebih akurat")
    
    return ". ".join(alasan) + "."

# -----------------------
# Main Application
# -----------------------
class PenjurusanApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Penjurusan Informatika")
        self.geometry("1200x750")
        self.minsize(1100, 700)
        
        self.colors = {
            'bg': '#F0F4F8',
            'primary': '#2563EB',
            'primary_dark': '#1E40AF',
            'white': '#FFFFFF',
            'text': '#1F2937',
            'text_light': '#6B7280',
            'accent': '#3B82F6',
            'success': '#10B981',
            'card_bg': '#FFFFFF'
        }
        
        self.configure(bg=self.colors['bg'])
        
        self.nama = tk.StringVar()
        self.nim = tk.StringVar()
        self.current_page = None
        
        self.show_landing_page()
    
    def show_landing_page(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        container = tk.Frame(self, bg=self.colors['bg'])
        container.place(relx=0.5, rely=0.5, anchor='center')
        
        card = tk.Frame(container, bg=self.colors['white'], padx=60, pady=50)
        card.pack()
        
        title_frame = tk.Frame(card, bg=self.colors['white'])
        title_frame.pack(pady=(0, 30))
        
        title = tk.Label(title_frame, text="GUD", 
                        font=('Segoe UI', 24, 'bold'),
                        fg=self.colors['text'], bg=self.colors['white'])
        title.pack()
        
        subtitle = tk.Label(title_frame, text="Guide University Dammnnn!", 
                           font=('Segoe UI', 14),
                           fg=self.colors['text_light'], bg=self.colors['white'])
        subtitle.pack()
        
        nama_label = tk.Label(card, text="NAMA", font=('Segoe UI', 10, 'bold'),
                             fg=self.colors['text'], bg=self.colors['white'], anchor='w')
        nama_label.pack(fill='x', pady=(10, 5))
        
        nama_entry = tk.Entry(card, textvariable=self.nama, font=('Segoe UI', 12),
                             relief='solid', bd=1, width=30)
        nama_entry.pack(ipady=8, pady=(0, 15))
        
        nim_label = tk.Label(card, text="NIM", font=('Segoe UI', 10, 'bold'),
                            fg=self.colors['text'], bg=self.colors['white'], anchor='w')
        nim_label.pack(fill='x', pady=(10, 5))
        
        nim_entry = tk.Entry(card, textvariable=self.nim, font=('Segoe UI', 12),
                            relief='solid', bd=1, width=30)
        nim_entry.pack(ipady=8, pady=(0, 25))
        
        enter_btn = tk.Button(card, text="ENTER →", font=('Segoe UI', 12, 'bold'),
                             bg=self.colors['primary'], fg='white',
                             activebackground=self.colors['primary_dark'],
                             relief='flat', cursor='hand2',
                             command=self.enter_main_app)
        enter_btn.pack(fill='x', ipady=12)
        
        nama_entry.bind('<Return>', lambda e: self.enter_main_app())
        nim_entry.bind('<Return>', lambda e: self.enter_main_app())
        nama_entry.focus()
    
    def enter_main_app(self):
        if not self.nama.get().strip() or not self.nim.get().strip():
            messagebox.showwarning("Peringatan", "Silakan isi Nama dan NIM terlebih dahulu!")
            return
        
        self.show_main_app()
    
    def show_main_app(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        self.create_header()
        self.create_navigation()
        self.create_content_area()
        
        self.show_home()
    
    def create_header(self):
        header = tk.Frame(self, bg=self.colors['white'], height=70)
        header.pack(fill='x', side='top')
        header.pack_propagate(False)
        
        left_frame = tk.Frame(header, bg=self.colors['white'])
        left_frame.pack(side='left', padx=30, pady=15)
        
        title = tk.Label(left_frame, text="Sistem Penjurusan Informatika",
                        font=('Segoe UI', 16, 'bold'),
                        fg=self.colors['text'], bg=self.colors['white'])
        title.pack(anchor='w')
        
        user_info = tk.Label(left_frame, 
                            text=f"{self.nama.get()} - {self.nim.get()}",
                            font=('Segoe UI', 10),
                            fg=self.colors['text_light'], bg=self.colors['white'])
        user_info.pack(anchor='w')
    
    def create_navigation(self):
        nav = tk.Frame(self, bg=self.colors['white'], height=60)
        nav.pack(fill='x', side='top')
        nav.pack_propagate(False)
        
        btn_frame = tk.Frame(nav, bg=self.colors['white'])
        btn_frame.pack(side='left', padx=30, pady=10)
        
        self.nav_buttons = {}
        
        buttons_config = [
            ('home', 'HOME', self.show_home),
            ('roadmap', 'ROADMAP PEMINATAN', self.show_roadmap),
            ('kursioner', 'KURSIONER', self.show_kursioner)
        ]
        
        for key, text, command in buttons_config:
            btn = tk.Button(btn_frame, text=text, font=('Segoe UI', 11, 'bold'),
                           bg=self.colors['white'], fg=self.colors['text_light'],
                           activebackground=self.colors['bg'],
                           relief='flat', cursor='hand2',
                           padx=20, pady=10, command=command)
            btn.pack(side='left', padx=5)
            self.nav_buttons[key] = btn
    
    def create_content_area(self):
        self.content = tk.Frame(self, bg=self.colors['bg'])
        self.content.pack(fill='both', expand=True, padx=30, pady=20)
    
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()
    
    def set_active_nav(self, active_key):
        for key, btn in self.nav_buttons.items():
            if key == active_key:
                btn.configure(fg=self.colors['primary'], 
                            font=('Segoe UI', 11, 'bold'))
            else:
                btn.configure(fg=self.colors['text_light'],
                            font=('Segoe UI', 11))
    
    def show_home(self):
        self.clear_content()
        self.set_active_nav('home')
        
        welcome_card = tk.Frame(self.content, bg=self.colors['white'], padx=40, pady=30)
        welcome_card.pack(fill='both', expand=True)
        
        title = tk.Label(welcome_card, text="Selamat Datang!",
                        font=('Segoe UI', 20, 'bold'),
                        fg=self.colors['text'], bg=self.colors['white'])
        title.pack(anchor='w', pady=(0, 10))
        
        desc = tk.Label(welcome_card, 
                       text="Sistem ini membantu Anda untuk melihat roadmap pembelajaran\ndan mendapatkan rekomendasi peminatan berdasarkan nilai mata kuliah semester 1-5.",
                       font=('Segoe UI', 11), justify='left',
                       fg=self.colors['text_light'], bg=self.colors['white'])
        desc.pack(anchor='w', pady=(0, 30))
        
        cards_frame = tk.Frame(welcome_card, bg=self.colors['white'])
        cards_frame.pack(fill='both', expand=True)
        
        features = [
            ("🏠 HOME", "Halaman utama sistem\npenjurusan", self.colors['primary']),
            ("📘 ROADMAP", "Panduan mata kuliah\nsemester 1-5", self.colors['success']),
            ("📊 KURSIONER", "Input nilai dan minat\nuntuk rekomendasi", self.colors['accent'])
        ]
        
        for i, (title, desc, color) in enumerate(features):
            card = tk.Frame(cards_frame, bg=color, padx=20, pady=20)
            card.grid(row=0, column=i, padx=10, sticky='nsew')
            cards_frame.columnconfigure(i, weight=1)
            
            tk.Label(card, text=title, font=('Segoe UI', 13, 'bold'),
                    fg='white', bg=color).pack(anchor='w', pady=(0, 10))
            tk.Label(card, text=desc, font=('Segoe UI', 9),
                    fg='white', bg=color, justify='left').pack(anchor='w')
    
    def show_roadmap(self):
        self.clear_content()
        self.set_active_nav('roadmap')
        
        card = tk.Frame(self.content, bg=self.colors['white'], padx=40, pady=30)
        card.pack(fill='both', expand=True)
        
        title = tk.Label(card, text="ROADMAP PEMINATAN",
                        font=('Segoe UI', 20, 'bold'),
                        fg=self.colors['text'], bg=self.colors['white'])
        title.pack(anchor='w', pady=(0, 10))
        
        subtitle = tk.Label(card, text="PILIH PEMINATAN YANG KAMU INGINKAN (Semester 1-5)",
                           font=('Segoe UI', 11),
                           fg=self.colors['text_light'], bg=self.colors['white'])
        subtitle.pack(anchor='w', pady=(0, 20))
        
        btn_frame = tk.Frame(card, bg=self.colors['white'])
        btn_frame.pack(fill='x', pady=(0, 20))
        
        self.selected_peminatan = tk.StringVar(value="UI/UX")
        
        for peminatan in roadmap_data.keys():
            btn = tk.Button(btn_frame, text=peminatan, font=('Segoe UI', 11, 'bold'),
                           bg=self.colors['primary'], fg='white',
                           activebackground=self.colors['primary_dark'],
                           relief='flat', cursor='hand2', padx=20, pady=10,
                           command=lambda p=peminatan: self.update_roadmap(p))
            btn.pack(side='left', padx=5)
        
        canvas_frame = tk.Frame(card, bg=self.colors['white'])
        canvas_frame.pack(fill='both', expand=True)
        
        self.roadmap_canvas = tk.Canvas(canvas_frame, bg=self.colors['white'], 
                                        highlightthickness=0)
        scrollbar = tk.Scrollbar(canvas_frame, orient='vertical', 
                                command=self.roadmap_canvas.yview)
        
        self.roadmap_frame = tk.Frame(self.roadmap_canvas, bg=self.colors['white'])
        
        self.roadmap_frame.bind('<Configure>', 
                               lambda e: self.roadmap_canvas.configure(
                                   scrollregion=self.roadmap_canvas.bbox('all')))
        
        self.roadmap_canvas.create_window((0, 0), window=self.roadmap_frame, 
                                         anchor='nw')
        self.roadmap_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.roadmap_canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind mouse wheel
        self.roadmap_canvas.bind_all("<MouseWheel>", lambda e: self.roadmap_canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        
        self.update_roadmap("UI/UX")
    
    def update_roadmap(self, peminatan):
        self.selected_peminatan.set(peminatan)
        
        for widget in self.roadmap_frame.winfo_children():
            widget.destroy()
        
        data = roadmap_data[peminatan]
        for semester in sorted(data.keys()):
            sem_frame = tk.Frame(self.roadmap_frame, bg='#EFF6FF', 
                                padx=20, pady=15)
            sem_frame.pack(fill='x', pady=10, padx=10)
            
            sem_title = tk.Label(sem_frame, text=f"Semester {semester}",
                                font=('Segoe UI', 13, 'bold'),
                                fg=self.colors['text'], bg='#EFF6FF')
            sem_title.pack(anchor='w', pady=(0, 10))
            
            for mk in data[semester]:
                mk_label = tk.Label(sem_frame, text=f"• {mk}",
                                   font=('Segoe UI', 10),
                                   fg=self.colors['text'], bg='#EFF6FF')
                mk_label.pack(anchor='w', padx=10, pady=2)
    
    def show_kursioner(self):
        self.clear_content()
        self.set_active_nav('kursioner')
        
        # Main container with scrollbar
        main_container = tk.Frame(self.content, bg=self.colors['white'])
        main_container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(main_container, bg=self.colors['white'], highlightthickness=0)
        scrollbar = tk.Scrollbar(main_container, orient='vertical', command=canvas.yview)
        
        scrollable_frame = tk.Frame(canvas, bg=self.colors['white'])
        scrollable_frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind mouse wheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        
        # Content
        card = tk.Frame(scrollable_frame, bg=self.colors['white'], padx=40, pady=30)
        card.pack(fill='both', expand=True)
        
        title = tk.Label(card, text="KURSIONER PEMINATAN",
                        font=('Segoe UI', 20, 'bold'),
                        fg=self.colors['text'], bg=self.colors['white'])
        title.pack(anchor='w', pady=(0, 10))
        
        subtitle = tk.Label(card, 
                           text="Masukkan nilai (0-100) mata kuliah yang telah diambil. Kosongkan jika belum mengambil.",
                           font=('Segoe UI', 11),
                           fg=self.colors['text_light'], bg=self.colors['white'])
        subtitle.pack(anchor='w', pady=(0, 20))
        
        minat_frame = tk.Frame(card, bg='#FEF3C7', padx=20, pady=15)
        minat_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(minat_frame, text="Minat Peminatan (Opsional):",
                font=('Segoe UI', 11, 'bold'),
                fg=self.colors['text'], bg='#FEF3C7').pack(anchor='w', pady=(0, 8))
        
        self.minat_var = tk.StringVar(value="")
        
        minat_btn_frame = tk.Frame(minat_frame, bg='#FEF3C7')
        minat_btn_frame.pack(anchor='w')
        
        tk.Radiobutton(minat_btn_frame, text="Tidak Ada", variable=self.minat_var, value="",
                      bg='#FEF3C7', font=('Segoe UI', 10)).pack(side='left', padx=5)
        tk.Radiobutton(minat_btn_frame, text="UI/UX", variable=self.minat_var, value="UI/UX",
                      bg='#FEF3C7', font=('Segoe UI', 10)).pack(side='left', padx=5)
        tk.Radiobutton(minat_btn_frame, text="Web Development", variable=self.minat_var, value="Web Development",
                      bg='#FEF3C7', font=('Segoe UI', 10)).pack(side='left', padx=5)
        tk.Radiobutton(minat_btn_frame, text="AI", variable=self.minat_var, value="Artificial Intelligence (AI)",
                      bg='#FEF3C7', font=('Segoe UI', 10)).pack(side='left', padx=5)
        
        # Input mata kuliah
        input_frame = tk.Frame(card, bg=self.colors['white'])
        input_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        self.nilai_entries = {}
        
        for i, mk in enumerate(all_mata_kuliah):
            row = i // 3
            col = i % 3
            
            mk_frame = tk.Frame(input_frame, bg='#F9FAFB', padx=12, pady=10)
            mk_frame.grid(row=row, column=col, padx=8, pady=6, sticky='ew')
            
            tk.Label(mk_frame, text=mk, font=('Segoe UI', 9),
                    fg=self.colors['text'], bg='#F9FAFB',
                    wraplength=200, justify='left', anchor='w').pack(fill='x')
            
            entry = tk.Entry(mk_frame, font=('Segoe UI', 10), width=15)
            entry.pack(fill='x', pady=(5, 0))
            self.nilai_entries[mk] = entry
        
        for col_idx in range(3):
            input_frame.columnconfigure(col_idx, weight=1)
        
        # Button frame
        btn_frame = tk.Frame(card, bg=self.colors['white'])
        btn_frame.pack(fill='x', pady=(10, 0))
        
        process_btn = tk.Button(btn_frame, text="PROSES REKOMENDASI",
                               font=('Segoe UI', 12, 'bold'),
                               bg=self.colors['primary'], fg='white',
                               activebackground=self.colors['primary_dark'],
                               relief='flat', cursor='hand2',
                               padx=30, pady=12,
                               command=self.proses_rekomendasi)
        process_btn.pack(side='right')
        
        # Result frame
        self.result_frame = tk.Frame(card, bg=self.colors['white'])
        self.result_frame.pack(fill='both', pady=(20, 0))
    
    def proses_rekomendasi(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        nilai = {mk: entry.get() for mk, entry in self.nilai_entries.items()}
        minat = self.minat_var.get() if self.minat_var.get() != "" else None
        
        # Cek apakah ada nilai yang diisi
        ada_nilai = any(v.strip() != "" for v in nilai.values())
        if not ada_nilai:
            messagebox.showwarning("Peringatan", "Silakan isi minimal satu nilai mata kuliah!")
            return
        
        jurusan, hasil, detail_mk = hitung_rekomendasi(nilai, minat)
        alasan = generate_alasan(jurusan, hasil, minat, detail_mk)
        
        result_card = tk.Frame(self.result_frame, bg='#ECFDF5', padx=30, pady=25)
        result_card.pack(fill='both')
        
        tk.Label(result_card, text="HASIL ANALISIS",
                font=('Segoe UI', 16, 'bold'),
                fg=self.colors['text'], bg='#ECFDF5').pack(anchor='w', pady=(0, 15))
        
        info_text = f"Nama: {self.nama.get()}\nNIM: {self.nim.get()}"
        tk.Label(result_card, text=info_text,
                font=('Segoe UI', 11),
                fg=self.colors['text'], bg='#ECFDF5', justify='left').pack(anchor='w', pady=(0, 15))
        
        tk.Label(result_card, text="Skor Peminatan (Rata-rata Berbobot):",
                font=('Segoe UI', 12, 'bold'),
                fg=self.colors['text'], bg='#ECFDF5').pack(anchor='w', pady=(5, 10))
        
        for k, v in sorted(hasil.items(), key=lambda x: x[1], reverse=True):
            score_frame = tk.Frame(result_card, bg='white', padx=20, pady=12)
            score_frame.pack(fill='x', pady=5)
            
            left_frame = tk.Frame(score_frame, bg='white')
            left_frame.pack(side='left', fill='both', expand=True)
            
            tk.Label(left_frame, text=k, font=('Segoe UI', 11, 'bold'),
                    fg=self.colors['text'], bg='white').pack(side='left')
            
            mk_count = len(detail_mk.get(k, []))
            if mk_count > 0:
                tk.Label(left_frame, text=f"({mk_count} MK relevan)", 
                        font=('Segoe UI', 9),
                        fg=self.colors['text_light'], bg='white').pack(side='left', padx=10)
            
            tk.Label(score_frame, text=str(v), font=('Segoe UI', 13, 'bold'),
                    fg=self.colors['primary'], bg='white').pack(side='right')
        
        recom_card = tk.Frame(result_card, bg=self.colors['success'], 
                             padx=25, pady=20)
        recom_card.pack(fill='x', pady=(20, 0))
        
        tk.Label(recom_card, text="JADI KAMI MENYARANKAN ANDA MENGAMBIL PEMINATAN",
                font=('Segoe UI', 11),
                fg='white', bg=self.colors['success']).pack(anchor='w')
        
        tk.Label(recom_card, text=jurusan,
                font=('Segoe UI', 22, 'bold'),
                fg='white', bg=self.colors['success']).pack(anchor='w', pady=(8, 15))
        
        tk.Label(recom_card, text="KARENA:",
                font=('Segoe UI', 11, 'bold'),
                fg='white', bg=self.colors['success']).pack(anchor='w', pady=(0, 5))
        
        tk.Label(recom_card, text=alasan,
                font=('Segoe UI', 10),
                fg='white', bg=self.colors['success'], justify='left', wraplength=900).pack(anchor='w')

if __name__ == "__main__":
    app = PenjurusanApp()
    app.mainloop()