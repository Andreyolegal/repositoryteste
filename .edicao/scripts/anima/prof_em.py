# Mostra a profundidade (0 = longe, 1 = perto) em pontos da imagem: python3 -I prof_em.py <nome_prof.npy> x,y x,y ...
import sys, numpy as np
d = np.load(sys.argv[1])
for p in sys.argv[2:]:
    x, y = map(int, p.split(',')); v = d[max(0, y - 4):y + 5, max(0, x - 4):x + 5].mean()
    print(f'{p}: {v:.2f}', end='  ')
print()
