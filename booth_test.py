from playwright.sync_api import sync_playwright
from pathlib import Path
from shutil import which
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'))
 c=b.new_context(viewport={'width':1366,'height':768})
 p=c.new_page()
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(3500)
 p.goto(sys.argv[1] if len(sys.argv)>1 else Path('dist/index.html').resolve().as_uri())
 with p.expect_popup() as popup:p.click('#wall')
 w=popup.value
 w.wait_for_selector('#boardTitle')
 p.evaluate("""() => {
  for (const m of ['solo','duel','bot']) for (const l of ['elite','rookie','pro']){
   const id='mr4-'+m+'-'+l+'-'+new Date().toDateString();
   localStorage.setItem(id,JSON.stringify([{name:m+l,score:100,splits:[]}]))
  }
 }""")
 for m in ['bot' ,'duel','solo']:
  p.click('[data-mode='+m+']')
  for l in ['elite','rookie','pro']:
   p.click('[data-level='+l+']')
   w.wait_for_function("v=>document.querySelector('#boardTitle').textContent===v",arg='Today / '+l+' / '+('Echo' if m=='bot' else m),timeout=3000)
   w.wait_for_function("v=>document.querySelector('#board b')?.textContent===v",arg=m+l,timeout=3000)
  p.click('#learn')
  p.keyboard.press('a')
  assert 'Try S' in p.inner_text('#hint')
  for k in (('sfs' if m=='duel' else 'sks')):p.keyboard.press(k)
  assert p.is_visible('#trainStart')
  p.click('#learnClose')
 print('All 9 spectator boards and 3 keyboard lessons passed')
 p.evaluate("localStorage.clear()")
 p.set_viewport_size({'width':390,'height':844})
 p.click('#learn')
 p.click('#tryKeys button:nth-child(2)')
 for k in [4,2]:p.click(f'#tryKeys button:nth-child({k})')
 assert p.is_visible('#trainStart')
 assert p.evaluate('localStorage.length')==0
 p.click('#trainStart')
 p.wait_for_selector('#active .lit',timeout=5000)
 p.keyboard.press('Escape')
 assert p.is_visible('#menu')
 assert not errors,errors
 print('Mobile layout, lane clicks, no practice writes, start and exit passed')
 b.close()
