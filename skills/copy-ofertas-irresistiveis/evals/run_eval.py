#!/usr/bin/env python3
"""Rubrica determinística para peças de copy da skill copy-ofertas-irresistiveis.

Uso:
    python3 evals/run_eval.py <arquivo.md> [--json]
    python3 evals/run_eval.py --suite

Não chama modelo. Mede o que é medível no texto: estrutura, prova, especificidade,
voz, completude da oferta, integridade de claims e clareza.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, asdict, field
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LIMIAR = 70

LISTA_NEGRA = [
    "incrível", "incriveis", "incríveis", "revolucionário", "revolucionario",
    "transformador", "poderoso", "definitivo", "imperdível", "imperdivel",
    "surpreendente", "extraordinário", "extraordinario", "game changer",
    "disruptivo", "solução completa", "segredo revelado", "potencializar",
    "alavancar", "sinergia", "empoderar", "ecossistema", "mindset",
    "basicamente", "simplesmente", "literalmente", "vale ressaltar",
    "é importante destacar", "grupo seleto", "próximo nível", "excelência",
    "realização pessoal", "ambiente acolhedor", "mínimos detalhes",
]

CLAIMS_PROIBIDOS = [
    r"\bcura\b", r"\bcurar\b", r"renda garantida", r"lucro garantido",
    r"sem risco", r"retorno garantido", r"funciona para todos",
    r"emprego garantido", r"aprovado por todos", r"resultado garantido",
]

PROVAS = {
    "numero_especifico": r"\d+[.,]?\d*\s?(%|kg|min|minutos|h\b|horas|dias|semanas?|meses|mês|anos?|R\$)",
    "caso": r"\bcaso\b|história de|acompanh\w+ \d+",
    "depoimento": r"depoimento|cliente disse|relato de|contou que",
    "demonstracao": r"demonstr|na prática|veja como|mostro como|print",
    "garantia": r"garantia|devolvemos|reembolso",
    "mecanismo": r"mecanismo|roteiro|protocolo|passo \d|método",
    "track_record": r"alunos|clientes|atendimentos|consultas|desde \d{4}|\d+ (pessoas|profissionais)",
    "fonte_independente": r"estudo|pesquisa|segundo a|fonte:|dados d[eo]",
    "autoridade": r"especialista|doutor|professor|credenciad|registro",
    "razao": r"porque|por isso|o motivo|a razão",
    "admissao_danosa": r"não é para|não funciona para|é verdade para|não serve",
}

ESTRUTURA = {
    "titulo": r"(?m)^# .+",
    "lead": r"(?m)^(?!##)(?!#).{40,}",
    "mecanismo": r"(?i)mecanismo|roteiro|método|sistema|protocolo|passo",
    "entregaveis": r"(?i)o que você recebe|o que está incluso|entregáveis|incluso",
    "prova_bloco": r"(?i)## .*(prova|caso|resultado|o que muda|números|dados)|depoimento",
    "garantia": r"(?i)garantia|devolvemos|reembolso",
    "preco": r"R\$\s?\d",
    "cta": r"(?i)clique|comece|garanta|acesse|inscreva|quero o",
    "ps": r"(?m)^P\.?\s?S\.",
}


@dataclass
class Resultado:
    arquivo: str
    score: int = 0
    checks: dict = field(default_factory=dict)
    metricas: dict = field(default_factory=dict)
    falhas: list = field(default_factory=list)

    def ok(self) -> bool:
        return self.score >= LIMIAR


def extrair_copy(texto: str) -> str:
    """Usa apenas o Bloco B (a peça) quando existir; remove blockquotes e regras."""
    m = re.search(r"(?m)^##\s+Bloco B.*$", texto)
    if m:
        texto = texto[m.end():]
    linhas = [l for l in texto.splitlines() if not l.lstrip().startswith(">")]
    texto = "\n".join(linhas)
    texto = re.sub(r"(?m)^---+\s*$", "", texto)
    return texto.strip()


def frases(texto: str) -> list[str]:
    limpo = re.sub(r"(?m)^\s*(?:[-*•]|\d+[.)])\s+", "", texto)
    limpo = re.sub(r"(?m)^#+\s*", "", limpo)
    partes = re.split(r"(?<=[.!?])\s+", limpo)
    return [p.strip() for p in partes if len(re.findall(r"[\wÀ-ÿ]", p)) > 2]


def palavras(texto: str) -> list[str]:
    return re.findall(r"[\wÀ-ÿ'’-]+", texto)


def numero_de_itens(texto: str) -> int:
    sem_marcadores = re.sub(r"(?m)^\s*\d+[.)]\s", "", texto)
    return len(re.findall(r"\b\d+(?:[.,]\d+)?\s?(?:%|kg|min|minutos|h\b|horas|dias|semanas?|meses|mês|anos?|R\$|x\b|×)?", sem_marcadores))


def avaliar(caminho: Path) -> Resultado:
    bruto = caminho.read_text(encoding="utf-8")
    texto = extrair_copy(bruto)
    minus = texto.lower()
    fr = frases(texto)
    pl = palavras(texto)
    res = Resultado(arquivo=str(caminho))

    # --- Estrutura (25)
    est = {k: bool(re.search(p, texto)) for k, p in ESTRUTURA.items()}
    est_score = round(25 * sum(est.values()) / len(est))
    res.checks["estrutura"] = {"pontos": est_score, "de": 25, "detalhe": est}

    # --- Prova (15)
    tipos = {k: bool(re.search(p, minus)) for k, p in PROVAS.items()}
    n_tipos = sum(tipos.values())
    prova_score = round(15 * min(n_tipos, 5) / 5)
    res.checks["prova"] = {"pontos": prova_score, "de": 15,
                           "detalhe": {"tipos": n_tipos, "quais": [k for k, v in tipos.items() if v]}}

    # --- Especificidade (10)
    nums = numero_de_itens(texto)
    esp_score = 10 if nums >= 10 else round(10 * nums / 10)
    res.checks["especificidade"] = {"pontos": esp_score, "de": 10, "detalhe": {"numeros": nums}}

    # --- Voz (20)
    med = sum(len(palavras(f)) for f in fr) / max(len(fr), 1)
    maximo = max((len(palavras(f)) for f in fr), default=0)
    negras = sorted({b for b in LISTA_NEGRA if b in minus})
    voz = 20
    if med > 20:
        voz -= 8
    if maximo > 38:
        voz -= 4
    if negras:
        voz -= min(12, 4 * len(negras))
    voz = max(0, voz)
    res.checks["voz"] = {"pontos": voz, "de": 20,
                         "detalhe": {"media_palavras_frase": round(med, 1),
                                     "maior_frase": maximo, "lista_negra": negras}}

    # --- Oferta (15)
    comp = {
        "resultado": bool(re.search(r"\d", texto)) and bool(re.search(r"(?i)resultado|consulta|clientes|kg|%", texto)),
        "mecanismo": bool(re.search(r"(?i)mecanismo|roteiro|método|protocolo", texto)),
        "entregaveis": bool(re.search(r"(?i)o que você recebe|incluso|entregáveis", texto)),
        "bonus": bool(re.search(r"(?i)bônus|bonus", texto)),
        "garantia": bool(re.search(r"(?i)garantia|devolvemos", texto)),
        "preco": bool(re.search(r"R\$\s?\d", texto)),
        "escassez": bool(re.search(r"(?i)até \d|sai do pacote|vagas|expira|prazo|últim[oa]s", texto)),
    }
    of_score = round(15 * sum(comp.values()) / len(comp))
    res.checks["oferta"] = {"pontos": of_score, "de": 15, "detalhe": comp}

    # --- Integridade (10)
    achados = [c for c in CLAIMS_PROIBIDOS if re.search(c, minus)]
    integ = 10 if not achados else 0
    res.checks["integridade"] = {"pontos": integ, "de": 10, "detalhe": {"claims_proibidos": achados}}

    # --- Clareza (5): parágrafos longos e "você"
    paras = [p for p in re.split(r"\n\s*\n", texto) if p.strip() and not p.strip().startswith("#")]
    maior_par = max((len(palavras(p)) for p in paras), default=0)
    voce = minus.count("você") + minus.count("sua ") + minus.count("seu ")
    clareza = 5
    if maior_par > 90:
        clareza -= 3
    if len(pl) > 150 and voce < len(pl) / 150:
        clareza -= 2
    clareza = max(0, clareza)
    res.checks["clareza"] = {"pontos": clareza, "de": 5,
                             "detalhe": {"maior_paragrafo_palavras": maior_par, "marcas_2a_pessoa": voce}}

    res.score = sum(c["pontos"] for c in res.checks.values())
    res.metricas = {"palavras": len(pl), "frases": len(fr), "paragrafos": len(paras)}
    res.falhas = [f"{k}: {c['pontos']}/{c['de']}" for k, c in res.checks.items()
                  if c["pontos"] < c["de"]]
    return res


def imprimir(res: Resultado) -> None:
    print(f"\n{Path(res.arquivo).name}  —  {res.score}/100  "
          f"({'APROVADO' if res.ok() else 'REPROVADO'} ≥{LIMIAR})")
    print(f"  palavras={res.metricas['palavras']}  frases={res.metricas['frases']}")
    for nome, c in res.checks.items():
        barra = "OK " if c["pontos"] == c["de"] else "-- "
        print(f"  {barra}{nome:<15} {c['pontos']:>2}/{c['de']:<2}  {c['detalhe']}")
    if res.falhas:
        print("  falhas: " + "; ".join(res.falhas))


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2

    if args[0] == "--suite":
        alvos = [BASE / "examples" / "exemplo-ouro.md",
                 BASE / "evals" / "baseline-fraco.md"]
        res = [avaliar(p) for p in alvos]
        for r in res:
            imprimir(r)
        forte, fraco = res
        separa = forte.ok() and not fraco.ok() and forte.score - fraco.score >= 25
        print(f"\nSeparação: forte={forte.score} fraco={fraco.score} "
              f"delta={forte.score - fraco.score} — {'OK' if separa else 'FALHOU'}")
        return 0 if separa else 1

    caminho = Path(args[0])
    if not caminho.exists():
        print(f"arquivo não encontrado: {caminho}")
        return 2
    r = avaliar(caminho)
    if "--json" in args:
        print(json.dumps(asdict(r), ensure_ascii=False, indent=2))
    else:
        imprimir(r)
    return 0 if r.ok() else 1


if __name__ == "__main__":
    raise SystemExit(main())
