# Junta as palavras de narr.json em trechos de fala (para o queixo mexer só quando a voz sai).
# Uso como módulo: trechos(narr, quem=None, ini=0, fim=1e9, desloca=0, junta=0.22)
import json
def trechos(narr_path, quem=None, ini=0.0, fim=1e9, desloca=0.0, junta=0.22):
    ws = json.load(open(narr_path, encoding='utf-8'))
    out = []
    for w in ws:
        if quem and w['quem'] != quem: continue
        if w['fim'] < ini or w['ini'] > fim: continue
        a, b = w['ini'] - desloca, w['fim'] - desloca
        if out and out[-1]['quem'] == w['quem'] and out[-1]['i'] == w['i'] and a - out[-1]['fim'] < junta:
            out[-1]['fim'] = round(b, 3); out[-1]['legenda'] += ' ' + w['w']
        else:
            out.append({'quem': w['quem'], 'i': w['i'], 'ini': round(a, 3), 'fim': round(b, 3), 'legenda': w['w']})
    return out
