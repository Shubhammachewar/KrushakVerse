import sys,json; sys.path.insert(0,'C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS')
import generate_episode as g
from dtw import rd,feat,segs
from concurrent.futures import ThreadPoolExecutor
R=json.loads(g.ROSTER_PATH.read_text(encoding='utf-8'))['characters']; k=g.load_api_key(); c=R['CHR-CHACHA-JI']
def f(i): open(f'tk{i}.wav','wb').write(g.synthesize(k,'बिलकुल नहीं! धूप चमकेगी!','bulbul:v4-flash',c['v4_speaker'],c))
list(ThreadPoolExecutor(3).map(f,range(6)))
for i in range(6): print(i,segs(feat(rd(f'tk{i}.wav'))[1],-33,5))
