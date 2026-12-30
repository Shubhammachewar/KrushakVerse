import sys,json
sys.path.insert(0,'PRODUCTION/VOICEOVERS')
import generate_episode as g
def ed(p,R):
    b=open(p,'rb').read(); crlf=b'\r\n' in b; s=b.decode('utf-8').replace('\r\n','\n')
    for a,c in R: assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,c)
    open(p,'wb').write((s.replace('\n','\r\n') if crlf else s).encode('utf-8'))
L='फूल आने का समय सबसे नाज़ुक है—तब'; N=L.replace('सबसे','बहुत')
ed('SCRIPTS/APPROVED/KV-D008-E.md',[(L,N),('] फूल आने का समय सबसे नाज़ुक है—\n','] फूल आने का समय बहुत नाज़ुक है—\n'),('सबसे नाज़ुक समय कौन-सा है?','कौन-सा समय बहुत नाज़ुक है?'),('धान के 3 पड़ाव: सबसे नाज़ुक समय कौन-सा?','धान के 3 पड़ाव: कौन-सा समय बहुत नाज़ुक?')])
ed('SCRIPTS/15-DAY-SCRIPT-BOOK.md',[(L,N)]); ed('PRODUCTION/STORYBOARDS/KV-D008-E-storyboard.md',[(L,N)])
ep=g.parse_episode(g.find_script('KV-D008-E')); it=ep['dialogue'][6]; assert 'बहुत नाज़ुक' in it['text']; print(it['text'])
c=json.loads(g.ROSTER_PATH.read_text(encoding='utf-8'))['characters']['CHR-SAGAR']; a=g.synthesize(g.load_api_key(),it['text'],'bulbul:v4-flash',c['v4_speaker'],c)
D='PRODUCTION/VOICEOVERS/KV-D008-E/'; open(D+'s04-l07-sagar.wav','wb').write(a)
m=json.load(open(D+'manifest.json',encoding='utf-8')); assert m[6]['file']=='s04-l07-sagar.wav'; m[6].update(text=it['text'],bytes=len(a),model='bulbul:v4-flash',status='OK'); open(D+'manifest.json','w',encoding='utf-8').write(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
