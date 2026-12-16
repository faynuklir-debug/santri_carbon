import base64
import gzip
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Dashboard Pemantauan Metana (CH₄) & Aksi Hijau Pesantren",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"

LEAFLET_CSS_CDN = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css" />'
LEAFLET_JS_CDN = '<script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js"></script>'


def _escape_script(text: str) -> str:
    return re.sub(r"</script", r"<\/script", text, flags=re.IGNORECASE)


def _escape_style(text: str) -> str:
    return re.sub(r"</style", r"<\/style", text, flags=re.IGNORECASE)


def _read_gz_text(path: Path) -> str:
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return fh.read()


def _check_required_files() -> list[str]:
    required = [
        ASSETS_DIR / "index.html",
        DATA_DIR / "meta.json.gz",
        DATA_DIR / "provinsi.json.gz",
        DATA_DIR / "pesantren.json.gz",
        DATA_DIR / "grids.bin.gz",
    ]
    return [str(p.relative_to(BASE_DIR)) for p in required if not p.is_file()]


@st.cache_resource(show_spinner="Menyiapkan peta interaktif Indonesia...")
def build_html_bundle(html: str) -> str:
    css_local = ASSETS_DIR / "leaflet.min.css"
    js_local = ASSETS_DIR / "leaflet.min.js"
    if css_local.is_file() and js_local.is_file():
        css_block = "<style>" + _escape_style(css_local.read_text(encoding="utf-8")) + "</style>"
        js_block = "<script>" + _escape_script(js_local.read_text(encoding="utf-8")) + "</script>"
    else:
        css_block = LEAFLET_CSS_CDN
        js_block = LEAFLET_JS_CDN

    meta_json = _escape_script(_read_gz_text(DATA_DIR / "meta.json.gz"))
    prov_json = _escape_script(_read_gz_text(DATA_DIR / "provinsi.json.gz"))
    pes_json = _escape_script(_read_gz_text(DATA_DIR / "pesantren.json.gz"))
    with gzip.open(DATA_DIR / "grids.bin.gz", "rb") as fh:
        grids_b64 = base64.b64encode(fh.read()).decode("ascii")

    replacements = {
        "<!--LEAFLET_CSS-->": css_block,
        "<!--LEAFLET_JS-->": js_block,
        '<script src="data/meta.js"></script>': f"<script>window.__SANTRI_META__={meta_json};</script>",
        '<script src="data/provinsi.js"></script>': f"<script>window.__SANTRI_PROV__={prov_json};</script>",
        '<script src="data/pesantren.js"></script>': f"<script>window.__SANTRI_PES__={pes_json};</script>",
        '<script src="data/grids.js"></script>': f'<script>window.__SANTRI_GRIDS_B64__="{grids_b64}";</script>',
    }
    for marker, value in replacements.items():
        if marker not in html:
            raise RuntimeError(f"Penanda tidak ditemukan pada template dashboard: {marker}")
        html = html.replace(marker, value, 1)
    return html


FULLSCREEN_CSS = (
    "<style>"
    "html,body,.stApp,[data-testid='stAppViewContainer'],[data-testid='stMain'],section.main{"
    "height:100vh!important;overflow:hidden!important;margin:0!important;padding:0!important;background:#e3efe5!important;}"
    "[data-testid='stHeader'],[data-testid='stToolbar'],[data-testid='stDecoration'],"
    "[data-testid='stStatusWidget'],#MainMenu,footer{display:none!important;height:0!important;}"
    "[data-testid='stMainBlockContainer'],.block-container{"
    "padding:0!important;margin:0!important;max-width:100%!important;height:100vh!important;}"
    "section.main iframe,[data-testid='stMain'] iframe,[data-testid='stElementContainer'] iframe{"
    "position:fixed!important;inset:0!important;width:100vw!important;height:100vh!important;"
    "border:none!important;display:block!important;background:#e3efe5!important;}"
    "</style>"
)


def main() -> None:
    missing = _check_required_files()
    if missing:
        st.error(
            "File data dashboard belum lengkap. Pastikan seluruh isi folder "
            "`assets/` dan `data/` ikut diekstrak/diunggah bersama `app.py`."
        )
        st.write("File yang belum ditemukan:", missing)
        st.stop()

    try:
        # Include the template content in Streamlit's cache key after a deployment.
        template = (ASSETS_DIR / "index.html").read_text(encoding="utf-8")
        html_doc = build_html_bundle(template)
    except Exception as exc:
        st.error("Gagal memuat data dashboard. Silakan periksa kembali kelengkapan file paket.")
        st.caption(str(exc))
        st.stop()

    st.markdown(FULLSCREEN_CSS, unsafe_allow_html=True)
    components.html(html_doc, height=960, scrolling=True)


if __name__ == "__main__":
    main()
