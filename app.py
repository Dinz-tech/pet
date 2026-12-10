import base64
import html
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


# ============================================================
# BAGIAN 1 - CLASS INDUK HEWAN (ENCAPSULATION DAN AKTIVITAS)
# ============================================================
class Hewan:
    # Constructor dan atribut privat
    def __init__(self, nama):
        self.__nama = nama.strip()
        self.__lapar = 50
        self.__energi = 50
        self.__bahagia = 50
        self.__kebersihan = 50

    # Helper batas nilai status
    @staticmethod
    def __batasi(nilai):
        return max(0, min(100, nilai))

    # Property untuk akses atribut privat
    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        nama_baru = nilai.strip()
        if not nama_baru:
            raise ValueError("Nama hewan tidak boleh kosong.")
        self.__nama = nama_baru

    @property
    def lapar(self):
        return self.__lapar

    @property
    def energi(self):
        return self.__energi

    @property
    def bahagia(self):
        return self.__bahagia

    @property
    def kebersihan(self):
        return self.__kebersihan

    # Method aktivitas hewan
    def makan(self):
        self.__lapar = self.__batasi(self.__lapar - 20)
        return f"{self.nama} makan dengan lahap. Nyam nyam!"

    def bermain(self):
        if self.__energi < 15:
            return f"{self.nama} terlalu lelah untuk bermain. Ajak tidur dulu, ya."
        self.__bahagia = self.__batasi(self.__bahagia + 20)
        self.__energi = self.__batasi(self.__energi - 15)
        self.__lapar = self.__batasi(self.__lapar + 10)
        return f"{self.nama} senang sekali bermain denganmu!"

    def tidur(self):
        self.__energi = self.__batasi(self.__energi + 30)
        self.__lapar = self.__batasi(self.__lapar + 5)
        return f"{self.nama} beristirahat dengan nyenyak. Zzz..."

    def mandi(self):
        self.__kebersihan = self.__batasi(self.__kebersihan + 20)
        return f"{self.nama} sudah bersih dan segar setelah mandi!"

    # Method suara dasar, dioverride oleh setiap class turunan
    def suara(self):
        return "Hewan mengeluarkan suara."


# ============================================================
# BAGIAN 2 - CLASS TURUNAN (INHERITANCE DAN POLYMORPHISM)
# ============================================================
class Kucing(Hewan):
    def suara(self):
        return "Meong! Mrrp!"


class Anjing(Hewan):
    def suara(self):
        return "Guk guk! Woof!"


class Kelinci(Hewan):
    def suara(self):
        return "Cit cit! Sniff!"


class Burung(Hewan):
    def suara(self):
        return "Cuit cuit! Pii-pii!"


class Ayam(Hewan):
    def suara(self):
        return "Kukuruyuk!"


# ============================================================
# BAGIAN 3 - KONFIGURASI JENIS HEWAN, PALET, DAN SPRITE
# ============================================================
JENIS_HEWAN = {
    "Kucing": Kucing,
    "Anjing": Anjing,
    "Kelinci": Kelinci,
    "Burung": Burung,
    "Ayam": Ayam,
}

PALET = {
    "Kucing": {"K": "#493B54", "C": "#F2A875", "R": "#F5C1BD", "E": "#FFF7DC", "P": "#493B54", "N": "#D8767D"},
    "Anjing": {"K": "#493B54", "C": "#D89A57", "R": "#F2C987", "E": "#FFF7DC", "P": "#493B54", "N": "#D8767D"},
    "Kelinci": {"K": "#493B54", "C": "#F0D8D0", "R": "#E99B9F", "E": "#FFF7DC", "P": "#493B54", "N": "#D8767D", "U": "#493B54"},
    "Burung": {"K": "#493B54", "C": "#83BFA8", "R": "#F1BE72", "E": "#FFF7DC", "P": "#493B54", "N": "#E99066", "W": "#69A98E"},
    "Ayam": {"K": "#493B54", "C": "#FFF9EC", "R": "#DF6E69", "E": "#FFF7DC", "P": "#493B54", "N": "#F1B84B", "W": "#E7E0CE"},
}

SPRITE = {
    "Kucing": [
        "................",
        "...KK......KK...",
        "..KRRK....KRRK..",
        "..KCCKKKKKKCCK..",
        ".KCCCCCCCCCCCCK.",
        ".KCCCCCCCCCCCCK.",
        ".KCEPKCCKPECCCK.",
        ".KCCCCCCCCCCCCK.",
        ".KCCCCCCNCCCCCK.",
        ".KCCCCCKKKCCCCK.",
        "..KKKKKKKKKKKK..",
        "...KCCKKKKCCK...",
        "..KCCK....KCCK..",
        "..KKK......KKK..",
        "................",
        "................",
    ],
    "Anjing": [
        "................",
        "...KK......KK...",
        "..KCCK....KCCK..",
        "..KCCKKKKKKCCK..",
        ".KCCCCCCCCCCCCK.",
        ".KCCCCCCCCCCCCK.",
        "KKCEPKCCKPECCCKK",
        "KCCCCCCCCCCCCCCK",
        "KCCCCCCNNCCCCCCK",
        ".KCCCCCKKKCCCCK.",
        "..KKKKKKKKKKKK..",
        "...KCCKKKKCCK...",
        "..KCCK....KCCK..",
        "..KKK......KKK..",
        "................",
        "................",
    ],
    "Kelinci": [
        "....UU....UU....",
        "....UCU..UCU....",
        "....UCU..UCU....",
        "....URU..URU....",
        "....UUU..UUU....",
        "...KCCCCCCCCK...",
        "..KCCCCCCCCCCK..",
        ".KCCCCCCCCCCCCK.",
        ".KCEPKCCKPECCCK.",
        ".KCCCCCCNCCCCCK.",
        ".KCCCCCKKKCCCCK.",
        "..KCCCCCCCCCCK..",
        "...KKKKKKKKKK...",
        "..KCCK....KCCK..",
        "..KKK......KKK..",
        "................",
    ],
    "Burung": [
        "................",
        "......KK........",
        ".....KCCK.......",
        "....KCCCCK......",
        "...KCCCCCCKKK...",
        "..KCCCCCCCCCRK..",
        ".KWWWWCCCCCCRK..",
        ".KCEPKCCCCCCK...",
        ".KWWWWCCCCCCK...",
        "..KCCCCCCCCK....",
        "...KCCCCCCK.....",
        "....KKRRKK......",
        "......KK........",
        ".....K..K.......",
        "....KK..KK......",
        "................",
    ],
    "Ayam": [
        ".......RR.......",
        "......RRRR......",
        "......KKK.......",
        ".....KCCCK......",
        "....KCCCCCK.....",
        "...KCEPKKNNK....",
        "..KCCCCCCCK.....",
        ".KCCCCCCCCCCK...",
        "..KWWWWCCCCCCK..",
        ".KCCCCCCCCCCK...",
        "..KCCCCCCCK.....",
        "...KKKKKKKKK....",
        "....KCCKKCCK....",
        "...KK....KK.....",
        "................",
        "................",
    ],
}


# ============================================================
# BAGIAN 4 - METHOD RENDER SPRITE PIXEL ART
# ============================================================
def gambar_pixel(jenis, ekspresi="normal", ukuran=224):
    """Render karakter dari kotak SVG agar pixel tetap tajam di semua ukuran."""
    ukuran_kotak = 12
    sprite = SPRITE[jenis]
    warna = PALET[jenis]
    kelompok = {huruf: [] for huruf in warna}
    for y, baris in enumerate(sprite):
        for x, huruf in enumerate(baris):
            if huruf in warna:
                kelompok[huruf].append(
                    f'<rect x="{x * ukuran_kotak}" y="{y * ukuran_kotak}" '
                    f'width="{ukuran_kotak}" height="{ukuran_kotak}" fill="{warna[huruf]}"/>'
                )
    bagian = "".join(
        f'<g class="pixel-part part-{huruf}">{"".join(kotak)}</g>'
        for huruf, kotak in kelompok.items()
        if kotak
    )
    kelas = jenis.lower()
    kelas_preview = " preview" if ukuran <= 120 else ""
    viewbox_width = 216 if jenis in ("Kucing", "Anjing") else 192
    ekor = ""
    if jenis in ("Kucing", "Anjing"):
        ekor = (
            f'<g class="pixel-part part-tail" fill="{warna["C"]}">'
            '<rect x="168" y="120" width="12" height="12"/>'
            '<rect x="180" y="108" width="12" height="12"/>'
            '<rect x="192" y="108" width="12" height="12"/>'
            '<rect x="204" y="120" width="12" height="12"/>'
            "</g>"
        )
    return (
        f'<div class="pet-stage {kelas}{kelas_preview} {ekspresi}">'
        f'<svg class="pet-sprite" viewBox="0 0 {viewbox_width} 192" width="{ukuran}" '
        f'height="{ukuran}" role="img" aria-label="Pixel art {jenis}" '
        f'shape-rendering="crispEdges">{ekor}{bagian}</svg></div>'
    )


# ============================================================
# BAGIAN 5 - KONFIGURASI STREAMLIT DAN CSS TAMPILAN
# ============================================================
st.set_page_config(page_title="Virtual Pet Simulator", page_icon="P", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Nunito:wght@400;600;700;800;900&display=swap');
    :root { --ink:#493b54; --muted:#81758a; --cream:#fffaf0; --pink:#f5dce0; --mint:#dcefe5; --lilac:#e8e1f3; }
    .stApp { background: radial-gradient(ellipse at 10% 10%, #fff8e9 0, transparent 38%), radial-gradient(ellipse at 90% 20%, #f5e6ef 0, transparent 35%), #f8f3eb; color:var(--ink); }
    [data-testid="stHeader"] { background:transparent; }
    .block-container { max-width:1100px; padding-top:2rem; padding-bottom:3rem; }
    html, body, [class*="css"] { font-family:'Nunito',sans-serif; color:var(--ink); }
    h1,h2,h3,p { color:var(--ink); }
    .eyebrow { font:500 .75rem 'DM Mono',monospace; text-transform:uppercase; letter-spacing:.15em; color:#947d94; }
    .hero-title { font-weight:900; letter-spacing:-.045em; font-size:clamp(2rem,4vw,3rem); margin:.15rem 0; color:var(--ink); }
    .subtle { color:var(--muted); font-size:1rem; }
    .panel { background:rgba(255,250,240,.86); border:2px solid #fff; border-radius:24px; padding:1.35rem; box-shadow:0 10px 28px rgba(73,59,84,.07); }
    .pet-stage { display:flex; align-items:center; justify-content:center; width:100%; min-height:250px; border-radius:22px; background:radial-gradient(circle,#fff 0%,#fbf2df 68%,#f8e6e2 100%); overflow:hidden; }
    .pet-stage.preview { min-height:112px; border-radius:12px; background:transparent; }
    .pet-sprite { image-rendering:pixelated; image-rendering:crisp-edges; filter:drop-shadow(0 8px 0 rgba(73,59,84,.08)); animation:floaty 1.5s steps(2,end) infinite; }
    .pixel-part { transform-box:fill-box; transform-origin:center; }
    .kucing .part-E, .kucing .part-P { animation:catBlink 4s steps(1,end) infinite; }
    .kucing .part-tail, .anjing .part-tail { transform-origin:10% 50%; animation:tailWag .45s steps(2,end) infinite; }
    .kelinci .part-U, .kelinci .part-R { animation:earWiggle .8s steps(2,end) infinite; }
    .kelinci .pet-sprite { animation:bunnyHop 1.1s steps(2,end) infinite; }
    .burung .part-W { animation:birdFlap .7s steps(2,end) infinite; }
    .ayam .part-W { animation:chickenWing .65s steps(2,end) infinite; }
    .ayam .part-E, .ayam .part-P { animation:catBlink 4s steps(1,end) infinite; }
    .ayam .part-R, .ayam .part-N { animation:chickenNod 1.7s steps(2,end) infinite; }
    .ayam .pet-sprite { animation:chickenFloat 1.6s steps(2,end) infinite; }
    .mengantuk .pet-sprite { animation:doze 2.2s steps(2,end) infinite; }
    .bahagia .pet-sprite { animation:happyHop .55s steps(2,end) infinite; }
    @keyframes floaty { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-5px)} }
    @keyframes catBlink { 0%,92%,100%{opacity:1} 94%,97%{opacity:.68} }
    @keyframes tailWag { 0%,100%{transform:rotate(-8deg)} 50%{transform:rotate(12deg)} }
    @keyframes earWiggle { 0%,100%{transform:rotate(0)} 50%{transform:rotate(3deg)} }
    @keyframes birdFlap { 0%,100%{transform:rotate(0)} 50%{transform:rotate(-12deg)} }
    @keyframes chickenWing { 0%,100%{transform:rotate(0)} 50%{transform:rotate(-18deg)} }
    @keyframes chickenNod { 0%,100%{transform:rotate(0)} 50%{transform:rotate(3deg)} }
    @keyframes chickenFloat { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-3px)} }
    @keyframes bunnyHop { 0%,100%{transform:translateY(2px)} 50%{transform:translateY(-9px)} }
    @keyframes doze { 0%,100%{transform:translateY(3px) rotate(0)} 50%{transform:translateY(5px) rotate(-2deg)} }
    @keyframes happyHop { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-11px)} }
    .pet-name { font-size:1.6rem; font-weight:900; text-align:center; margin:.8rem 0 .1rem; }
    .pet-kind { text-align:center; color:var(--muted); font:500 .78rem 'DM Mono',monospace; letter-spacing:.08em; text-transform:uppercase; }
    .speech { background:#fff; border:2px solid #f1e7db; border-radius:16px; padding:.75rem 1rem; text-align:center; margin-top:.8rem; color:#64596d; font-weight:700; }
    .section-label { font:500 .78rem 'DM Mono',monospace; letter-spacing:.12em; text-transform:uppercase; color:#947d94; margin:.2rem 0 1rem; }
    .stat-card { background:#fff; border:2px solid #f2e9df; border-radius:16px; padding:.85rem 1rem; margin-bottom:.65rem; }
    .stat-head { display:flex; justify-content:space-between; align-items:center; font-weight:800; font-size:.92rem; }
    .stat-value { font:500 .78rem 'DM Mono',monospace; color:#897d90; }
    .track { height:11px; background:#f0edf0; border-radius:99px; overflow:hidden; margin-top:.6rem; }
    .fill { height:100%; border-radius:99px; transition:width .35s ease; }
    .level-card { background:#eee8f5; border-radius:16px; padding:.9rem 1rem; margin-top:.75rem; }
    .history-line { border-bottom:1px dashed #e6dce5; padding:.5rem 0; color:#6f6475; font-size:.9rem; }
    div.stButton > button { border-radius:14px; border:2px solid #eee3da; background:#fffaf4; color:#493b54; font-weight:900; transition:transform .15s, box-shadow .15s, background .15s; min-height:3rem; }
    div.stButton > button:hover { transform:translateY(-3px); box-shadow:0 6px 0 #e7d8cb; border-color:#e7cbd4; background:#fff; color:#493b54; }
    div.stButton > button:focus { color:#493b54; border-color:#cba8ba; }
    div[data-testid="stAlert"] { border-radius:14px; }
    div[data-testid="stProgress"] > div { background:#eee8f1; }
    .stSelectbox label,.stTextInput label { font-weight:800; color:var(--ink); }
    @media(max-width:700px){ .block-container{padding-left:1rem;padding-right:1rem;} .pet-stage{min-height:210px;} }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# BAGIAN 6 - KONFIGURASI AUDIO DAN KOMPONEN SENTUH
# ============================================================
PROJECT_DIR = Path(__file__).resolve().parent
SOUND_DIR = PROJECT_DIR / "assets" / "sounds"
SOUND_CONFIG = {
    "Kucing": ("kucing.mp3",),
    "Anjing": ("anjing.mp3",),
    "Kelinci": ("kelinci.mp3",),
    "Burung": ("burung.mp3",),
    "Ayam": ("ayam.mp3",),
}
pet_interaction_component = components.declare_component(
    "virtual_pet_interaction",
    path=str(PROJECT_DIR / "components" / "pet_interaction"),
)


# Method untuk memuat audio lokal berdasarkan jenis hewan
def muat_audio(jenis):
    """Load configured local clips as data URIs for browser playback."""
    audio_files = []
    for nama_file in SOUND_CONFIG[jenis]:
        path_audio = SOUND_DIR / nama_file
        if not path_audio.is_file():
            continue
        jenis_mime = mimetypes.guess_type(path_audio.name)[0]
        if path_audio.suffix.lower() not in {".mp3", ".wav"} or not jenis_mime:
            st.error(f"Format audio {nama_file} tidak didukung. Gunakan MP3 atau WAV.")
            continue
        data_audio = base64.b64encode(path_audio.read_bytes()).decode("ascii")
        audio_files.append(f"data:{jenis_mime};base64,{data_audio}")
    return audio_files


# ============================================================
# BAGIAN 7 - METHOD PEMBANTU STATE, STATUS, DAN RIWAYAT
# ============================================================
def tambah_riwayat(teks):
    riwayat = st.session_state.riwayat
    riwayat.insert(0, teks)
    del riwayat[8:]


def lakukan_aktivitas(nama_aksi):
    pet = st.session_state.pet
    energi_sebelumnya = pet.energi
    hasil = getattr(pet, nama_aksi)()
    berhasil = not (nama_aksi == "bermain" and energi_sebelumnya < 15)
    st.session_state.pesan = hasil
    st.session_state.aktivitas = nama_aksi
    if berhasil:
        st.session_state.xp += 10
    tambah_riwayat(f"{nama_aksi.capitalize()} - {hasil}")


def tampilkan_status(label, nilai, warna):
    aman_label = html.escape(label)
    st.markdown(
        f'<div class="stat-card"><div class="stat-head"><span>{aman_label}</span>'
        f'<span class="stat-value">{nilai}%</span></div><div class="track">'
        f'<div class="fill" style="width:{nilai}%;background:{warna}"></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )


def buat_pet_baru():
    for kunci in (
        "pet",
        "jenis_pet",
        "pesan",
        "aktivitas",
        "xp",
        "riwayat",
        "last_touch_event",
        "audio_notice",
    ):
        st.session_state.pop(kunci, None)


# ============================================================
# BAGIAN 8 - HEADER DAN HALAMAN PEMILIHAN HEWAN
# ============================================================
st.markdown('<div class="eyebrow">Pocket-sized friendship · Est. 1998</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Virtual Pet Simulator</div>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtle">Teman kecilmu menunggu. Rawat, ajak bermain, dan tumbuh bersama.</p>',
    unsafe_allow_html=True,
)


# ============================================================
# BAGIAN 9 - DASHBOARD HEWAN
# ============================================================
if "pet" not in st.session_state:
    st.markdown('<div class="section-label">Mulai petualanganmu</div>', unsafe_allow_html=True)
    kolom_form, kolom_preview = st.columns([1, 1.35], gap="large")
    with kolom_form:
        jenis = st.selectbox("Pilih temanmu", list(JENIS_HEWAN.keys()), key="jenis_pilihan")
        nama = st.text_input("Beri nama", placeholder="Misalnya: Mochi", max_chars=24, key="nama_pilihan")
        mulai = st.button("Mulai Petualangan", use_container_width=True, type="primary")
        if mulai:
            if not nama.strip():
                st.warning("Isi nama hewan terlebih dahulu sebelum memulai.")
            else:
                st.session_state.pet = JENIS_HEWAN[jenis](nama)
                st.session_state.jenis_pet = jenis
                st.session_state.pesan = f"{nama.strip()} siap menjadi teman petualanganmu!"
                st.session_state.aktivitas = "mulai"
                st.session_state.xp = 0
                st.session_state.riwayat = ["Petualangan baru dimulai."]
                st.rerun()
    with kolom_preview:
        st.markdown('<div class="section-label">Pilih karakter favoritmu</div>', unsafe_allow_html=True)
        kolom_preview_hewan = st.columns(5)
        for kolom, nama_jenis in zip(kolom_preview_hewan, JENIS_HEWAN):
            with kolom:
                st.markdown(
                    f'<div style="background:#fff;border:2px solid #f2e9df;border-radius:18px;'
                    f'padding:.35rem;text-align:center">{gambar_pixel(nama_jenis, ukuran=92)}'
                    f'<div style="font-weight:900;font-size:.8rem;margin:.15rem">{nama_jenis}</div></div>',
                    unsafe_allow_html=True,
                )
else:
    # Header dashboard dan tombol petualangan baru
    pet = st.session_state.pet
    jenis = st.session_state.get("jenis_pet")
    if jenis not in JENIS_HEWAN:
        jenis = next(
            (nama_jenis for nama_jenis, kelas in JENIS_HEWAN.items() if type(pet).__name__ == kelas.__name__),
            None,
        )
        if jenis is None:
            raise TypeError(f"Jenis hewan {type(pet).__name__} tidak terdaftar.")
        st.session_state.jenis_pet = jenis
    ekspresi = "mengantuk" if pet.energi <= 20 else "bahagia" if pet.bahagia >= 80 else "normal"

    kolom_judul, kolom_reset = st.columns([4, 1.25], vertical_alignment="center")
    with kolom_judul:
        st.markdown(
            f'<div class="section-label">Teman petualangan · {html.escape(jenis)}</div>'
            f'<div class="hero-title" style="font-size:2rem">{html.escape(pet.nama)}</div>',
            unsafe_allow_html=True,
        )
    with kolom_reset:
        if st.button("Petualangan baru", use_container_width=True):
            buat_pet_baru()
            st.rerun()

    # Karakter pixel art interaktif dan suara khas
    kolom_karakter, kolom_info = st.columns([.9, 1.1], gap="large")
    with kolom_karakter:
        hasil_sentuhan = pet_interaction_component(
            kind=jenis,
            pet_name=pet.nama,
            sprite_html=gambar_pixel(jenis, ekspresi=ekspresi),
            audio_files=muat_audio(jenis),
            default=None,
            key="pet_touch_interaction",
        )
        if (
            isinstance(hasil_sentuhan, dict)
            and hasil_sentuhan.get("event_id")
            and hasil_sentuhan["event_id"] != st.session_state.get("last_touch_event")
        ):
            st.session_state.last_touch_event = hasil_sentuhan["event_id"]
            st.session_state.pesan = f"{pet.nama} senang kamu menyentuhnya!"
            st.session_state.audio_notice = (
                None
                if hasil_sentuhan.get("audio_available")
                else f"Audio {jenis.lower()} belum tersedia. Tambahkan file "
                f"{', '.join(SOUND_CONFIG[jenis])} ke folder assets/sounds."
            )
            tambah_riwayat(f"Sentuhan - {st.session_state.pesan}")
        st.markdown(f'<div class="pet-name">{html.escape(pet.nama)}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="pet-kind">{jenis} · Level {st.session_state.xp // 100 + 1}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="speech">{html.escape(pet.suara())}</div>', unsafe_allow_html=True)

    # Indikator status dan progres XP
    with kolom_info:
        st.markdown('<div class="section-label">Kondisi temanmu</div>', unsafe_allow_html=True)
        tampilkan_status("Lapar", pet.lapar, "#ef9a79")
        tampilkan_status("Energi", pet.energi, "#8bbbd1")
        tampilkan_status("Bahagia", pet.bahagia, "#e5aa66")
        tampilkan_status("Kebersihan", pet.kebersihan, "#8dc5a6")
        xp_terkumpul = st.session_state.xp % 100
        st.markdown(
            f'<div class="level-card"><div class="stat-head"><span>Level {st.session_state.xp // 100 + 1}</span>'
            f'<span class="stat-value">{xp_terkumpul}/100 XP</span></div><div class="track">'
            f'<div class="fill" style="width:{xp_terkumpul}%;background:#a18bc2"></div></div></div>',
            unsafe_allow_html=True,
        )

    # Tombol method aktivitas
    st.markdown('<div class="section-label" style="margin-top:1.5rem">Apa yang ingin kamu lakukan?</div>', unsafe_allow_html=True)
    kolom_aksi = st.columns(4)
    for kolom, nama_aksi, label in zip(
        kolom_aksi,
        ("makan", "bermain", "tidur", "mandi"),
        ("Makan", "Bermain", "Tidur", "Mandi"),
    ):
        with kolom:
            if st.button(label, use_container_width=True, key=f"aksi_{nama_aksi}"):
                lakukan_aktivitas(nama_aksi)
                st.rerun()

    # Pesan, peringatan kesejahteraan, riwayat, dan ganti nama
    st.info(st.session_state.pesan)
    if st.session_state.get("audio_notice"):
        st.warning(st.session_state.audio_notice)

    peringatan = []
    if pet.lapar >= 80:
        peringatan.append(("warning", "Temanmu sangat lapar! Ayo beri makan."))
    if pet.energi <= 20:
        peringatan.append(("warning", "Temanmu kelelahan. Waktunya beristirahat."))
    if pet.bahagia >= 80:
        peringatan.append(("success", "Temanmu sangat bahagia! Teruskan perhatianmu."))
    if pet.kebersihan <= 20:
        peringatan.append(("warning", "Temanmu perlu mandi agar kembali segar."))
    if not peringatan:
        peringatan.append(("success", "Temanmu dalam kondisi baik. Terima kasih sudah merawatnya!"))
    st.markdown('<div class="section-label" style="margin-top:1.25rem">Kabar kesejahteraan</div>', unsafe_allow_html=True)
    for jenis_pesan, teks in peringatan:
        getattr(st, jenis_pesan)(teks)

    with st.expander("Riwayat aktivitas"):
        for aktivitas in st.session_state.riwayat:
            st.markdown(f'<div class="history-line">{html.escape(aktivitas)}</div>', unsafe_allow_html=True)

    with st.expander("Ganti nama teman"):
        with st.form("form_ganti_nama"):
            nama_baru = st.text_input("Nama baru", value=pet.nama, max_chars=24)
            simpan_nama = st.form_submit_button("Simpan nama")
            if simpan_nama:
                if nama_baru.strip():
                    pet.nama = nama_baru
                    st.session_state.pesan = f"Nama temanmu sekarang {pet.nama}!"
                    tambah_riwayat(f"Nama diganti menjadi {pet.nama}.")
                    st.rerun()
                else:
                    st.warning("Nama hewan tidak boleh kosong.")
