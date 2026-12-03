# Prüft die Blätter nach dem Rendern und legt Blatt und Originalseite nebeneinander.
#   python3 tools/layoutpruefung.py                      -> Prüfliste aller Blätter (Überlauf, geteilte Absätze, Überschrift am Spaltenende)
#   python3 tools/layoutpruefung.py p2-4 quelle/X.pdf 4  -> zusätzlich /tmp/vergleich_p2-4.png (links Webseite, rechts Original)
#   python3 tools/layoutpruefung.py p3-7 quelle/ST11_Katalog_1981.pdf 24 rechts
#        -> bei A3-Doppelseiten die linke oder rechte Katalogseite (Querformat wird vorher aufgerichtet)
import asyncio,sys,subprocess,os
from playwright.async_api import async_playwright
from PIL import Image
CHECK="""(()=>{const out=[];document.querySelectorAll('.sheet').forEach(s=>{const pg=s.dataset.page||s.id;
  if(s.dataset.over&&s.dataset.over!=='0')out.push(pg+': läuft über ('+s.dataset.over+' px)');
  if(s.dataset.fig&&+s.dataset.fig<30)out.push(pg+': Bilder nur '+s.dataset.fig+' % – zu viel Inhalt?');
  const c=s.querySelector('.sh-cols');if(!c)return;const cb=c.getBoundingClientRect();
  c.querySelectorAll(':scope>p').forEach(p=>{const xs=new Set([...p.getClientRects()].map(r=>Math.round(r.left/50)));if(xs.size>1)out.push(pg+': Absatz über Spaltenumbruch: „'+p.textContent.trim().slice(0,40)+'…“')});
  c.querySelectorAll(':scope>h3,:scope>h4,:scope>h5').forEach(h=>{const r=h.getBoundingClientRect();if(cb.bottom-r.bottom<40)out.push(pg+': Überschrift am Spaltenende: '+h.textContent.trim())})});return out})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1400,'height':1400})
        await pg.add_init_script("localStorage.setItem('schaltkreissysteme.zlevel','0');localStorage.setItem('schaltkreissysteme.theme','light')")
        await pg.goto('file://'+os.path.abspath('index.html'));await pg.wait_for_timeout(1500)
        r=await pg.evaluate(CHECK);print('\n'.join(r) if r else 'Layout ok')
        if len(sys.argv)>3:
            sid,pdf,n=sys.argv[1],sys.argv[2],sys.argv[3]
            el=await pg.query_selector('#'+sid);await el.screenshot(path='/tmp/_web.png')
            subprocess.run(['pdftoppm','-r','100','-gray','-png','-f',n,'-l',n,'-singlefile',pdf,'/tmp/_orig'],check=True)
            a=Image.open('/tmp/_web.png');o=Image.open('/tmp/_orig.png')
            if len(sys.argv)>4:
                if o.height>o.width:o=o.rotate(90,expand=True)  # Doppelseite liegt quer
                h=o.width//2;o=o.crop((0,0,h,o.height)) if sys.argv[4]=='links' else o.crop((h,0,o.width,o.height))
            elif o.width>o.height:o=o.rotate(90,expand=True)
            o=o.resize((round(o.width*a.height/o.height),a.height))
            c=Image.new('RGB',(a.width+o.width+20,a.height),'white');c.paste(a,(0,0));c.paste(o,(a.width+20,0))
            c.save(f'/tmp/vergleich_{sid}.png');print('Vergleich: /tmp/vergleich_'+sid+'.png')
        await b.close()
asyncio.run(main())
