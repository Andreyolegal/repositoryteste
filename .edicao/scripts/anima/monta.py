# Monta o vídeo animado a partir de um plano de tomadas (uma imagem por tomada, cortes em quadro inteiro).
# Uso: python3 -I monta.py <plano.json> json|teste|clipes|junta [--4k] [--so nome,nome] [--saida arquivo.mp4] [--paralelo N]
#   json   : escreve o JSON do anima.py de cada tomada (pasta <trabalho>/json[_4k])
#   teste  : quadros de teste de cada tomada (início, meio, fim) numa folha por tomada
#   clipes : renderiza cada tomada (pula as que já existem e estão em dia com o JSON)
#   junta  : junta os clipes em ordem e põe a faixa de voz (sem música: a música é da etapa /som)
import json, os, sys, subprocess, math, shutil, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from falas_de_palavras import trechos

plano_path, modo = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
def opt(nome, padrao=None):
    return args[args.index(nome) + 1] if nome in args else padrao
K4 = '--4k' in args
SO = set(opt('--so', '').split(',')) - {''}
P = json.load(open(plano_path, encoding='utf-8'))
FPS = P.get('fps', 30)
OW, OH = (2160, 3840) if K4 else (1080, 1920)
TRAB = P['trabalho']; JD = os.path.join(TRAB, 'json_4k' if K4 else 'json'); CD = os.path.join(TRAB, 'clipes_4k' if K4 else 'clipes')
os.makedirs(JD, exist_ok=True); os.makedirs(CD, exist_ok=True)
ANIMA = P['anima']

def json_da_tomada(tm):
    dur = (tm['q1'] - tm['q0']) / FPS; t0 = tm['q0'] / FPS
    if 'json' in tm:  # cena já pronta (tempo da cena = tempo global a partir de q0)
        c = json.load(open(tm['json'], encoding='utf-8'))
        if K4:
            c['saida'] = [OW, OH]; c['imagem_x4'] = c.get('imagem_x4_4k', c['imagem_x4'])
        c['duracao'] = round(dur, 4)
        return c
    img = tm['img']; pasta = P['imagens']
    c = {'imagem_x4': os.path.join(pasta, img + ('_x4.png' if K4 else '_x2.png')),
         'profundidade': os.path.join(pasta, img + '_prof.npy'), 'tam_original': tm.get('tam', [768, 1344]),
         'saida': [OW, OH], 'fps': FPS, 'duracao': round(dur, 4), 'tremor': tm.get('tremor', 1.0),
         'baloes': False, 'poeira': tm.get('poeira', False), 'mascaras': {}, 'movimentos': [], 'falas': []}
    for f in tm.get('fala', []):  # quem fala na tela: o queixo mexe só quando a voz dessa pessoa sai
        bx, by = f['boca']; L = f['larg']; nome = f['quem'] + '_queixo'
        c['mascaras'][nome] = {'tipo': 'elipse', 'c': [bx, by + 0.6 * L], 'eixos': [0.95 * L, 0.55 * L], 'pena': 0.7}
        c['movimentos'].append({'tipo': 'queixo', 'mascara': nome, 'quem': f['quem'], 'dx': 0, 'dy': f.get('dy', round(0.07 * L, 2))})
        c['falas'] += trechos(P['narr'], quem=f['quem'], ini=t0 - 0.5, fim=t0 + dur + 0.5, desloca=t0)
    for k, b in enumerate(tm.get('corpo', [])):  # respiração (ou balanço) de um corpo
        nome = b.get('nome', f'corpo{k}')
        m = {'tipo': 'elipse', 'c': b['c'], 'eixos': b['eixos'], 'pena': b.get('pena', 0.4)}
        for ch in ('corte_y', 'prof_min'):
            if ch in b: m[ch] = b[ch]
        c['mascaras'][nome] = m
        c['movimentos'].append({'tipo': b.get('tipo', 'respira'), 'mascara': nome, 'dx': b.get('dx', 0), 'dy': b.get('dy', 1.0),
                                'periodo': b.get('periodo', 3.6), 'fase': b.get('fase', 0.0)})
    c['mascaras'].update(tm.get('mascaras', {})); c['movimentos'] += tm.get('movimentos', [])
    tomadas = tm.get('tomadas') or [{'ini': 0, 'fim': dur}]
    for s in tomadas:
        s.setdefault('de', tm.get('de', [384, 672, 1344])); s.setdefault('ate', tm.get('ate', s['de']))
        s.setdefault('paralaxe', tm.get('paralaxe', 0)); s.setdefault('foco_prof', tm.get('foco', 0.6))
    tomadas[-1]['fim'] = round(dur, 4)
    c['tomadas'] = tomadas
    for ch in ('chuva', 'moeda', 'lagrimas', 'cartoes', 'fonte_cartao'):
        if ch in tm: c[ch] = tm[ch]
    c['quadros_teste'] = [0.0, round(dur / 2, 3), round(max(0, dur - 1 / FPS), 3)] + tm.get('quadros_teste', [])
    return c

def escolhidas():
    return [tm for tm in P['tomadas'] if not SO or tm['nome'] in SO]

def escreve_jsons():
    out = []
    for tm in escolhidas():
        jp = os.path.join(JD, tm['nome'] + '.json'); novo = json.dumps(json_da_tomada(tm), ensure_ascii=False, indent=1)
        if not os.path.exists(jp) or open(jp, encoding='utf-8').read() != novo:
            open(jp, 'w', encoding='utf-8').write(novo)
        out.append((tm, jp))
    return out

def roda(cmd, env=None):
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(' '.join(cmd) + '\n' + r.stdout[-2000:] + r.stderr[-2000:])
    return r

if modo == 'json':
    for tm, jp in escreve_jsons(): print(jp)
elif modo == 'teste':
    td = os.path.join(TRAB, 'teste_4k' if K4 else 'teste'); os.makedirs(td, exist_ok=True)
    env = dict(os.environ, SO_TESTE='1')
    for tm, jp in escreve_jsons():
        base = os.path.join(td, tm['nome'] + '.mp4')
        for f in os.listdir(td):
            if f.startswith(tm['nome'] + '_t') and f.endswith('.jpg'): os.remove(os.path.join(td, f))
        roda(['python3', '-I', ANIMA, jp, base], env)
        qs = sorted(f for f in os.listdir(td) if f.startswith(tm['nome'] + '_t') and f.endswith('.jpg'))
        ins = sum([['-i', os.path.join(td, q)] for q in qs], [])
        fc = ''.join(f'[{i}]scale=270:480[v{i}];' for i in range(len(qs))) + ''.join(f'[v{i}]' for i in range(len(qs))) + f'hstack={len(qs)}'
        roda(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, os.path.join(td, 'folha_' + tm['nome'] + '.jpg')])
        print('folha', tm['nome'], len(qs), 'quadros')
elif modo == 'clipes':
    lista = escreve_jsons(); N = int(opt('--paralelo', '1'))
    def um(par):
        tm, jp = par; mp = os.path.join(CD, tm['nome'] + '.mp4')
        if os.path.exists(mp) and os.path.getmtime(mp) > os.path.getmtime(jp) and os.path.getmtime(mp) > os.path.getmtime(ANIMA):
            return tm['nome'] + ' (já estava)'
        tmp = mp.replace('.mp4', '.tmp.mp4'); roda(['python3', '-I', ANIMA, jp, tmp]); os.replace(tmp, mp)
        n = int(roda(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', mp]).stdout.strip())
        if n != tm['q1'] - tm['q0']: raise RuntimeError(f"{tm['nome']}: {n} quadros, esperava {tm['q1'] - tm['q0']}")
        return f"{tm['nome']} ok ({n} quadros)"
    with cf.ThreadPoolExecutor(N) as ex:
        for r in ex.map(um, lista): print(r, flush=True)
elif modo == 'junta':
    saida = opt('--saida'); assert saida, 'falta --saida'
    assert not os.path.exists(saida), 'a saída já existe: use um nome novo (_v02, _v03)'
    tms = P['tomadas']
    for a, b in zip(tms, tms[1:]): assert a['q1'] == b['q0'], f"buraco entre {a['nome']} e {b['nome']}"
    lst = os.path.join(TRAB, 'lista_4k.txt' if K4 else 'lista.txt')
    open(lst, 'w').write(''.join(f"file '{os.path.join(CD, tm['nome'] + '.mp4')}'\n" for tm in tms))
    total = tms[-1]['q1'] / FPS
    roda(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', P['voz'],
          '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'apad', '-t', f'{total:.4f}',
          '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', saida])
    print('ok', saida, f'{total:.2f}s')
