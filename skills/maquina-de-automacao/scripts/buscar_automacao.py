#!/usr/bin/env python3
"""Busca automação pronta no banco local. Método 12: fala a dor, recebe máquina.

Uso:
  python3 buscar_automacao.py whatsapp lead
  python3 buscar_automacao.py --categoria "WhatsApp que vende" --ferramenta n8n
  python3 buscar_automacao.py --categorias
"""
import sqlite3, sys, os, argparse, re

DB = os.path.join(os.path.dirname(__file__), '..', 'references', 'automacoes.db')

def main():
    p = argparse.ArgumentParser(description='Busca automação pronta por palavra, categoria e ferramenta')
    p.add_argument('palavras', nargs='*', help='o que tu quer automatizar, ex: whatsapp lead')
    p.add_argument('--categoria', help='nicho/mercado, ex: "WhatsApp que vende"')
    p.add_argument('--ferramenta', help='n8n, Make, Zapier, AutoGineer')
    p.add_argument('--limite', type=int, default=10)
    p.add_argument('--categorias', action='store_true', help='lista nichos e mercados com contagem')
    a = p.parse_args()
    if not os.path.exists(DB):
        print('Banco ainda não baixado 😕 Ele fica fora do clone pra baixar rápido.')
        print('Passo simples: baixa o zip em https://github.com/dragonproacademy/one/releases/tag/maquina-automacao-banco-v1')
        print('Extrai e substitui a pasta maquina-de-automacao pela do zip. Aí roda a busca de novo. 💰')
        return 1
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    if a.categorias:
        total = con.execute('SELECT COUNT(*) FROM automacoes').fetchone()[0]
        print(f'🤖 Banco com {total:,} automações. Nichos e mercados:')
        for r in con.execute('SELECT categoria,COUNT(*) n FROM automacoes GROUP BY categoria ORDER BY n DESC'):
            print(f"  {r['n']:>7,}  {r['categoria']}")
        return
    where, params = [], []
    if a.palavras:
        q = ' AND '.join('"' + re.sub(r'[^A-Za-zÀ-ÿ0-9 ]', ' ', w).strip() + '"' for w in a.palavras if w.strip())
        if q:
            where.append('id IN (SELECT rowid FROM automacoes_fts WHERE automacoes_fts MATCH ?)')
            params.append(q)
    if a.categoria:
        where.append('categoria LIKE ?'); params.append('%' + a.categoria + '%')
    if a.ferramenta:
        where.append('ferramenta LIKE ?'); params.append('%' + a.ferramenta + '%')
    sql = 'SELECT * FROM automacoes'
    if where: sql += ' WHERE ' + ' AND '.join(where)
    sql += ' ORDER BY estrela DESC, id LIMIT ?'; params.append(a.limite)
    rows = con.execute(sql, params).fetchall()
    if not rows:
        print('Nada achado 😕 Tenta palavra mais simples, ex: whatsapp, lead, invoice, tiktok.')
        print('Ou lista os nichos: python3 buscar_automacao.py --categorias')
        return
    print(f'🤖 Achei {len(rows)} máquina(s) pronta(s) pra ti:\n')
    for i, r in enumerate(rows, 1):
        star = '⭐ ' if r['estrela'] else ''
        print(f"{i}. {star}{r['titulo']}")
        print(f"   Nicho: {r['categoria']} | Ferramenta: {r['ferramenta']} | Fonte: {r['fonte']}")
        if r['integracoes']: print(f"   Liga: {r['integracoes']}")
        print(f"   Abrir: {r['url']}\n")
    print('Próximo passo método 12: abre a ⭐, audita antes de botar chave, adapta a mais simples, liga pequeno com 10 entradas e mede no placar. 💰')

if __name__ == '__main__':
    sys.exit(main() or 0)
