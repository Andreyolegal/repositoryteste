#!/usr/bin/env python3
"""Estado de cada vídeo do fluxo de edição: .edicao/videos/<slug>/projeto.json

Uso:
  estado.py lista
  estado.py novo <slug> [--exemplo LINK_OU_ARQUIVO] [--tema TEXTO] [--imagem exemplo|propria|ia]
  estado.py <slug> [status]
  estado.py <slug> <bloco> [--json]
  estado.py <slug> --item <id>
  estado.py <slug> --set <caminho.com.pontos> <valor>      (valor em JSON; se não for JSON, vira texto)
  estado.py <slug> --etapa <etapa>=<status>
  estado.py <slug> --pendencia <etapa> "<texto>"
  estado.py <slug> --resolver <id>
  estado.py <slug> --gravar-bloco <bloco> <arquivo.json>    (grava o bloco inteiro e carimba "atualizado")
Várias opções podem ir na mesma chamada: estado.py x --etapa roteiro=concluido --resolver p01

Nos scripts das etapas:  sys.path.insert(0, '<repo>/.edicao/scripts'); import estado
                         estado.gravar_bloco(slug, 'ficha', dados)
Para testes, a pasta dos vídeos pode ser trocada pela variável EDICAO_VIDEOS.
"""
import datetime
import json
import os
import re
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
VIDEOS = Path(os.environ.get('EDICAO_VIDEOS', RAIZ / '.edicao' / 'videos'))
APRENDIZADOS = RAIZ / '.edicao' / 'aprendizados.md'
ETAPAS = ['engenhariareversa', 'roteiro', 'narracao', 'imagens', 'cenas', 'montar', 'som', 'entrega']
BLOCO_DA_ETAPA = {'engenhariareversa': 'ficha', 'roteiro': 'roteiro', 'narracao': 'narracao', 'imagens': 'imagens',
                  'cenas': 'cenas', 'montar': 'cards', 'som': 'som', 'entrega': 'entrega'}
STATUS = ['pendente', 'em_andamento', 'aguardando_aprovacao', 'concluido', 'nao_precisa']
SINAL = {'concluido': '✔', 'nao_precisa': '–', 'pendente': '·', 'em_andamento': '▶', 'aguardando_aprovacao': '?'}
SLUG_OK = re.compile(r'^[a-z0-9][a-z0-9_]*$')


def agora():
    return datetime.datetime.now().isoformat(timespec='seconds')


def arquivo(slug):
    return VIDEOS / slug / 'projeto.json'


def carregar(slug):
    p = arquivo(slug)
    if not p.exists():
        sys.exit(f'O vídeo "{slug}" ainda não tem projeto ({p}). Crie com: estado.py novo {slug}')
    return json.loads(p.read_text(encoding='utf-8'))


def salvar(slug, d):
    p = arquivo(slug)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix='.projeto.', suffix='.tmp')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, p)


def gravar_bloco(slug, nome, dados):
    """Grava um bloco inteiro (usado pelos scripts das etapas) e carimba a data."""
    d = carregar(slug)
    dados = dict(dados) if isinstance(dados, dict) else {'itens': dados}
    dados['atualizado'] = agora()
    d[nome] = dados
    salvar(slug, d)
    return d


def curto(v, n=90):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = s.replace('\n', ' ')
    return s if len(s) <= n else s[:n - 1] + '…'


def proxima(d):
    for e in ETAPAS:
        st = d['etapas'].get(e, 'pendente')
        if st not in ('concluido', 'nao_precisa'):
            return e, st
    return None, None


def caminhos(x, achados):
    """Junta os textos que parecem caminhos absolutos de arquivo."""
    if isinstance(x, dict):
        for v in x.values():
            caminhos(v, achados)
    elif isinstance(x, list):
        for v in x:
            caminhos(v, achados)
    elif isinstance(x, str) and x.startswith('/') and '\n' not in x and len(x) < 400 and ' ' not in x.strip():
        achados.add(x)
    return achados


def alertas(d):
    out = []
    # etapa feita antes da última mudança numa etapa anterior
    for i, e in enumerate(ETAPAS):
        st = d['etapas'].get(e)
        b = d.get(BLOCO_DA_ETAPA[e])
        if st not in ('concluido', 'aguardando_aprovacao') or not isinstance(b, dict) or 'atualizado' not in b:
            continue
        for anterior in ETAPAS[:i]:
            ba = d.get(BLOCO_DA_ETAPA[anterior])
            if isinstance(ba, dict) and ba.get('atualizado', '') > b['atualizado']:
                out.append(f'{e} foi feita antes da última mudança em {anterior}: conferir se precisa refazer')
                break
    # arquivo de trabalho citado no estado que não existe mais
    sumidos = sorted(p for p in caminhos(d, set()) if not os.path.exists(p))
    if sumidos:
        mostra = ', '.join(sumidos[:3]) + (f' (+{len(sumidos) - 3})' if len(sumidos) > 3 else '')
        out.append(f'{len(sumidos)} arquivo(s) de trabalho sumiram (sessão nova?), dá para refazer pelos scripts: {mostra}')
    return out


def aprendizados_anotados():
    if not APRENDIZADOS.exists():
        return 0
    return sum(1 for l in APRENDIZADOS.read_text(encoding='utf-8').splitlines() if l.startswith('- [ ]'))


def status(slug):
    d = carregar(slug)
    o = d.get('origem', {})
    print(f"{slug} · perfil {d.get('perfil', '?')} · criado {d.get('criado', '?')}")
    print(f"origem: {o.get('imagem', '?')} · exemplo: {o.get('exemplo') or '—'} · tema: {o.get('tema') or '—'}")
    print('etapas:')
    for e in ETAPAS:
        st = d['etapas'].get(e, 'pendente')
        b = d.get(BLOCO_DA_ETAPA[e])
        quando = f"  (bloco {BLOCO_DA_ETAPA[e]} de {b['atualizado'][:16].replace('T', ' ')})" if isinstance(b, dict) and b.get('atualizado') else ''
        print(f"  {SINAL.get(st, '!')} {e:<18} {st}{quando}")
    e, st = proxima(d)
    if e is None:
        print('próximo passo: nenhum, o vídeo está concluído')
    elif st == 'aguardando_aprovacao':
        print(f'próximo passo: continuar /{e} (aguardando aprovação)')
    else:
        print(f'próximo passo: /{e}')
    abertas = [p for p in d.get('pendencias', []) if not p.get('resolvida')]
    print(f'pendências ({len(abertas)}):' + ('' if abertas else ' nenhuma'))
    for p in abertas:
        print(f"  {p['id']} [{p['etapa']}] {p['texto']}")
    al = alertas(d)
    print(f'alertas ({len(al)}):' + ('' if al else ' nenhum'))
    for a in al:
        print(f'  ! {a}')
    print(f'aprendizados anotados (todos os vídeos): {aprendizados_anotados()}')


def lista():
    if not VIDEOS.exists():
        print('nenhum vídeo ainda')
        return
    achou = False
    for p in sorted(VIDEOS.glob('*/projeto.json')):
        d = json.loads(p.read_text(encoding='utf-8'))
        e, st = proxima(d)
        abertas = sum(1 for x in d.get('pendencias', []) if not x.get('resolvida'))
        onde = 'concluído' if e is None else f'{e} ({st})'
        print(f"{p.parent.name:<28} {onde:<40} pendências: {abertas}")
        achou = True
    if not achou:
        print('nenhum vídeo ainda')


def novo(args):
    if not args:
        sys.exit('uso: estado.py novo <slug> [--exemplo X] [--tema T] [--imagem exemplo|propria|ia]')
    slug = args[0]
    if not SLUG_OK.match(slug):
        sys.exit('slug inválido: use letras minúsculas, números e _ (ex.: corridas_yago)')
    if arquivo(slug).exists():
        sys.exit(f'o vídeo "{slug}" já existe; nada foi mudado')
    op = {'--exemplo': '', '--tema': '', '--imagem': 'exemplo'}
    i = 1
    while i < len(args):
        if args[i] not in op or i + 1 >= len(args):
            sys.exit(f'opção inválida: {args[i]}')
        op[args[i]] = args[i + 1]
        i += 2
    if op['--imagem'] not in ('exemplo', 'propria', 'ia'):
        sys.exit('--imagem precisa ser exemplo, propria ou ia')
    etapas = {e: 'pendente' for e in ETAPAS}
    etapas['imagens'] = 'pendente' if op['--imagem'] == 'ia' else 'nao_precisa'
    d = {'projeto': slug, 'perfil': 'cidade-neon', 'criado': datetime.date.today().isoformat(),
         'origem': {'exemplo': op['--exemplo'], 'tema': op['--tema'], 'imagem': op['--imagem']},
         'etapas': etapas, 'pendencias': []}
    salvar(slug, d)
    print(f'projeto criado: {arquivo(slug)}')


def resumo_bloco(slug, nome, como_json):
    d = carregar(slug)
    if nome not in d:
        base = ('projeto', 'perfil', 'criado', 'origem', 'etapas', 'pendencias')
        sys.exit(f'o bloco "{nome}" ainda não existe. Blocos gravados: {", ".join(k for k in d if k not in base) or "nenhum"}')
    b = d[nome]
    if como_json or not isinstance(b, dict):
        print(json.dumps(b, ensure_ascii=False, indent=1))
        return
    for k, v in b.items():
        if isinstance(v, list):
            print(f'{k}: {len(v)} itens')
            for it in v[:15]:
                if isinstance(it, dict):
                    ident = it.get('id', '')
                    resto = ' · '.join(f'{kk}={curto(vv, 40)}' for kk, vv in it.items() if kk != 'id')
                    print(f'  {ident} {curto(resto, 140)}')
                else:
                    print(f'  {curto(it, 140)}')
            if len(v) > 15:
                print(f'  … +{len(v) - 15} (use --json ou --item <id>)')
        elif isinstance(v, dict):
            print(f'{k}: {{{", ".join(v.keys())}}}')
        else:
            print(f'{k}: {curto(v, 140)}')


def achar_item(x, ident):
    if isinstance(x, dict):
        if x.get('id') == ident:
            return x
        x = list(x.values())
    if isinstance(x, list):
        for v in x:
            r = achar_item(v, ident)
            if r is not None:
                return r
    return None


def mudar(slug, ops):
    d = carregar(slug)
    i = 0
    while i < len(ops):
        op = ops[i]
        if op == '--item':
            r = achar_item(d, ops[i + 1])
            print(json.dumps(r, ensure_ascii=False, indent=1) if r is not None else f'item {ops[i + 1]} não encontrado')
            i += 2
            continue
        if op == '--set':
            caminho, bruto = ops[i + 1], ops[i + 2]
            try:
                valor = json.loads(bruto)
            except ValueError:
                valor = bruto
            partes = caminho.split('.')
            alvo = d
            for p in partes[:-1]:
                alvo = alvo.setdefault(p, {})
            alvo[partes[-1]] = valor
            if (partes[0] in BLOCO_DA_ETAPA.values() and isinstance(d.get(partes[0]), dict) and len(partes) > 1
                    and partes[-1] != 'atualizado'):
                d[partes[0]]['atualizado'] = agora()
            print(f'{caminho} = {curto(valor)}')
            i += 3
        elif op == '--etapa':
            etapa, _, st = ops[i + 1].partition('=')
            if etapa not in ETAPAS:
                sys.exit(f'etapa desconhecida: {etapa} (etapas: {", ".join(ETAPAS)})')
            if st not in STATUS:
                sys.exit(f'status desconhecido: {st} (status: {", ".join(STATUS)})')
            d['etapas'][etapa] = st
            print(f'{etapa} → {st}')
            i += 2
        elif op == '--pendencia':
            etapa, texto = ops[i + 1], ops[i + 2]
            if etapa not in ETAPAS:
                sys.exit(f'etapa desconhecida: {etapa}')
            n = 1 + max([int(p['id'][1:]) for p in d.get('pendencias', []) if re.match(r'^p\d+$', p.get('id', ''))] or [0])
            p = {'id': f'p{n:02d}', 'etapa': etapa, 'texto': texto, 'criada': agora()}
            d.setdefault('pendencias', []).append(p)
            print(f"pendência {p['id']} anotada")
            i += 3
        elif op == '--resolver':
            alvo = next((p for p in d.get('pendencias', []) if p['id'] == ops[i + 1]), None)
            if alvo is None:
                sys.exit(f'pendência {ops[i + 1]} não encontrada')
            alvo['resolvida'] = agora()
            print(f"pendência {alvo['id']} resolvida")
            i += 2
        elif op == '--gravar-bloco':
            nome, fonte = ops[i + 1], ops[i + 2]
            dados = json.loads(Path(fonte).read_text(encoding='utf-8'))
            dados = dict(dados) if isinstance(dados, dict) else {'itens': dados}
            dados['atualizado'] = agora()
            d[nome] = dados
            print(f'bloco {nome} gravado')
            i += 3
        else:
            sys.exit(f'opção desconhecida: {op}')
    salvar(slug, d)


def main(a):
    if not a or a[0] in ('-h', '--help', 'ajuda'):
        print(__doc__)
        return
    if a[0] == 'lista':
        return lista()
    if a[0] == 'novo':
        return novo(a[1:])
    slug, resto = a[0], a[1:]
    if not resto or resto == ['status']:
        return status(slug)
    if resto[0].startswith('--'):
        try:
            return mudar(slug, resto)
        except IndexError:
            sys.exit('faltou um valor depois da opção. Veja: estado.py ajuda')
    return resumo_bloco(slug, resto[0], '--json' in resto[1:])


if __name__ == '__main__':
    main(sys.argv[1:])
