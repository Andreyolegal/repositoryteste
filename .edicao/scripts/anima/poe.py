# Atualiza uma tomada do plano: python3 -I poe.py <plano.json> <nome> '<json com os campos>'
import json, sys
p = json.load(open(sys.argv[1], encoding='utf-8')); nome = sys.argv[2]; campos = json.loads(sys.argv[3])
for t in p['tomadas']:
    if t['nome'] == nome:
        t.update(campos); break
else: sys.exit('tomada não encontrada: ' + nome)
json.dump(p, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('ok', nome)
