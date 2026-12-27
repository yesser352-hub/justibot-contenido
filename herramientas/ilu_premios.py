"""Ilustración propia de los premios (vector, sin IA ni marcas ajenas): libreta judicial 2027 de tapa dura,
termo azul marino con el logo y bolígrafo metálico grabado. Uso: from ilu_premios import REGALOS"""
from estilo_expediente import LOGO

def REGALOS(w=700):
    L = LOGO
    ridges = "".join(f'<rect x="{489+i*9}" y="34" width="4" height="58" rx="2" fill="#0b1220" opacity=".35"/>' for i in range(10))
    pages = "".join(f'<line x1="{318+i*0}" y1="0" x2="0" y2="0"/>' for i in range(0))
    return (f'<svg width="{w}" viewBox="0 0 700 420" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
    '<defs>'
    '<linearGradient id="cv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f6bf0"/><stop offset=".5" stop-color="#1d4ed8"/><stop offset="1" stop-color="#172f7a"/></linearGradient>'
    '<linearGradient id="spine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0f2259"/><stop offset=".6" stop-color="#1e3a8a"/><stop offset="1" stop-color="#16307a"/></linearGradient>'
    '<linearGradient id="pg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#efe6d0"/><stop offset="1" stop-color="#d9cdb0"/></linearGradient>'
    '<linearGradient id="au" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".35" stop-color="#f5c451"/><stop offset=".6" stop-color="#c98a12"/><stop offset="1" stop-color="#f8d77a"/></linearGradient>'
    '<linearGradient id="nv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#060d1c"/><stop offset=".22" stop-color="#18306b"/><stop offset=".34" stop-color="#5b7fd6"/><stop offset=".42" stop-color="#22408c"/><stop offset=".8" stop-color="#0e1d44"/><stop offset="1" stop-color="#050b18"/></linearGradient>'
    '<linearGradient id="st" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b4452"/><stop offset=".2" stop-color="#9aa4b2"/><stop offset=".33" stop-color="#f4f6f9"/><stop offset=".45" stop-color="#aab3bf"/><stop offset=".8" stop-color="#555f6d"/><stop offset="1" stop-color="#2b323c"/></linearGradient>'
    '<linearGradient id="pn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1430"/><stop offset=".3" stop-color="#2a4796"/><stop offset=".45" stop-color="#8fa9ec"/><stop offset=".6" stop-color="#1d3a85"/><stop offset="1" stop-color="#07102a"/></linearGradient>'
    '<linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b5563"/><stop offset=".45" stop-color="#f8fafc"/><stop offset=".6" stop-color="#9ca3af"/><stop offset="1" stop-color="#374151"/></linearGradient>'
    '<radialGradient id="sd" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#0a1525" stop-opacity=".45"/><stop offset=".6" stop-color="#0a1525" stop-opacity=".15"/><stop offset="1" stop-color="#0a1525" stop-opacity="0"/></radialGradient>'
    '<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>'
    '</defs>'
    # sombras de contacto
    '<ellipse cx="200" cy="392" rx="190" ry="20" fill="url(#sd)"/>'
    '<ellipse cx="545" cy="396" rx="95" ry="16" fill="url(#sd)"/>'
    '<ellipse cx="380" cy="402" rx="140" ry="10" fill="url(#sd)"/>'
    # ---- libreta (tapa dura, con bloque de hojas, elástico y cinta marcadora) ----
    '<g transform="rotate(-6 200 240)">'
    '<path d="M64 108 L330 100 L338 372 L72 382 Z" fill="#0a1525" opacity=".25" filter="url(#soft)"/>'
    # bloque de hojas (canto derecho e inferior)
    '<path d="M318 92 L332 98 L340 370 L326 366 Z" fill="url(#pg)"/>'
    + "".join(f'<line x1="{319+i*1.6}" y1="{93+i*0.7}" x2="{327+i*1.6}" y2="{366+i*0.5}" stroke="#c9bb98" stroke-width=".6"/>' for i in range(8)) +
    '<path d="M62 372 L326 366 L340 370 L76 378 Z" fill="#e4d8bc"/>'
    # cinta marcadora roja
    '<path d="M250 368 L262 368 L268 410 L257 400 L246 410 Z" fill="#dc2626"/>'
    # tapa
    '<rect x="50" y="86" width="272" height="284" rx="10" fill="url(#cv)"/>'
    '<rect x="50" y="86" width="34" height="284" rx="8" fill="url(#spine)"/>'
    '<line x1="84" y1="88" x2="84" y2="368" stroke="#0a1a4a" stroke-width="2" opacity=".6"/>'
    '<rect x="50" y="86" width="272" height="284" rx="10" fill="none" stroke="#0f2259" stroke-width="2"/>'
    # brillo de la tapa
    '<path d="M90 90 L180 90 L120 368 L90 368 Z" fill="#fff" opacity=".07"/>'
    # marco dorado y textos en dorado
    '<rect x="104" y="112" width="188" height="232" rx="6" fill="none" stroke="url(#au)" stroke-width="2.5"/>'
    '<rect x="111" y="119" width="174" height="218" rx="4" fill="none" stroke="url(#au)" stroke-width="1" opacity=".7"/>'
    '<text x="198" y="160" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-weight="500" font-size="13" letter-spacing="3" fill="#f5d27a">LIBRETA</text>'
    '<text x="198" y="180" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-weight="500" font-size="13" letter-spacing="3" fill="#f5d27a">JUDICIAL</text>'
    '<text x="198" y="250" text-anchor="middle" font-family="Inter Display,Inter,sans-serif" font-weight="900" font-size="66" letter-spacing="-2" fill="url(#au)">2027</text>'
    '<line x1="150" y1="272" x2="246" y2="272" stroke="url(#au)" stroke-width="2"/>'
    '<text x="198" y="300" text-anchor="middle" font-family="Inter,sans-serif" font-weight="600" font-size="13" fill="#cfe0ff">Festivos y vacancia</text>'
    # elástico
    '<rect x="296" y="84" width="12" height="288" rx="3" fill="#0a1328"/><rect x="298" y="84" width="3" height="288" fill="#334a85" opacity=".7"/>'
    '</g>'
    # ---- bolígrafo metálico (delante de la libreta) ----
    '<g transform="rotate(-18 380 360) translate(-40 0)">'
    '<rect x="248" y="350" width="270" height="22" rx="11" fill="url(#pn)"/>'
    '<rect x="248" y="350" width="62" height="22" rx="11" fill="url(#ch)"/>'
    '<rect x="306" y="350" width="10" height="22" fill="url(#ch)"/>'
    '<path d="M518 352 L552 361 L518 370 Z" fill="url(#ch)"/><circle cx="552" cy="361" r="2" fill="#1f2937"/>'
    '<rect x="258" y="340" width="92" height="7" rx="3.5" fill="url(#ch)"/><rect x="258" y="340" width="7" height="14" rx="3" fill="url(#ch)"/>'
    '<text x="430" y="366" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-style="italic" font-size="12" letter-spacing="1.5" fill="#dbe6ff" opacity=".85">JustiBot</text>'
    '</g>'
    # ---- termo azul marino con tapa de acero y el logo ----
    '<path d="M482 118 Q482 96 506 92 L586 92 Q610 96 610 118 L616 150 Q624 162 624 180 L624 372 Q624 392 604 392 L488 392 Q468 392 468 372 L468 180 Q468 162 476 150 Z" fill="url(#nv)"/>'
    '<rect x="468" y="360" width="156" height="32" rx="16" fill="url(#st)"/>'
    '<rect x="476" y="86" width="140" height="14" rx="6" fill="url(#st)"/>'
    '<rect x="484" y="22" width="124" height="74" rx="14" fill="url(#st)"/>' + ridges +
    '<rect x="484" y="22" width="124" height="10" rx="5" fill="#fff" opacity=".35"/>'
    '<rect x="494" y="170" width="12" height="180" rx="6" fill="#fff" opacity=".18"/>'
    '<rect x="502" y="176" width="4" height="168" rx="2" fill="#fff" opacity=".25"/>'
    f'<image href="{L}" xlink:href="{L}" x="500" y="220" width="96" height="84" preserveAspectRatio="xMidYMid meet"/>'
    '</svg>')
