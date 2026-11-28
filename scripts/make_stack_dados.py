"""Gera assets/stack-dados.svg no mesmo grid do skillicons.dev (tiles 256, passo 300).
Fontes (MIT): tandpfun/skill-icons (PostgreSQL-Dark) e devicons/devicon 2.18.0 (oracle, microsoftsqlserver).
Uso: python3 make_stack_dados.py <skill-icons/icons> <devicon/icons> <saida.svg>
"""
import re, sys

si, dv, out = sys.argv[1:4]

def inner(svg):
    return re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", svg, flags=re.S)

pg = inner(open(f"{si}/PostgreSQL-Dark.svg", encoding="utf-8").read())

ora = inner(open(f"{dv}/oracle/oracle-original.svg", encoding="utf-8").read())
# wordmark ocupa x 0.9..127.1, y 55.8..72.2 no viewBox 128 -> largura 208 no tile
s_o = 208 / 126.2
tx_o = 24 - 0.9 * s_o
ty_o = 128 - 64.0 * s_o

ms = inner(open(f"{dv}/microsoftsqlserver/microsoftsqlserver-original.svg", encoding="utf-8").read())
ms = re.sub(r'id="([^"]+)"', r'id="ms-\1"', ms)
ms = re.sub(r'url\(#([^)]+)\)', r'url(#ms-\1)', ms)
ms = re.sub(r'href="#([^"]+)"', r'href="#ms-\1"', ms)
# conteúdo x 5.5..122.5, y 0..128 -> altura 168 centrada
s_m = 168 / 128
tx_m = 128 - 64.0 * s_m
ty_m = 128 - 64.0 * s_m

TILE = '<rect width="256" height="256" fill="#242938" rx="60"/>'
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
    'width="856" height="256" viewBox="0 0 856 256" fill="none" role="img" '
    'aria-label="PostgreSQL, Oracle e SQL Server">'
    f'<g>{pg}</g>'
    f'<g transform="translate(300 0)">{TILE}<g transform="translate({tx_o:.2f} {ty_o:.2f}) scale({s_o:.4f})">{ora}</g></g>'
    f'<g transform="translate(600 0)">{TILE}<g transform="translate({tx_m:.2f} {ty_m:.2f}) scale({s_m:.4f})">{ms}</g></g>'
    '</svg>\n'
)
open(out, "w", encoding="utf-8").write(svg)
print(out, len(svg), "bytes")
