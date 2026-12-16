from playwright.sync_api import sync_playwright
from pathlib import Path
from shutil import which
from time import monotonic
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'))
 p=b.new_page(viewport={'width':1366,'height':768})
 p.set_default_timeout(4500)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('dist/index.html').resolve().as_uri())
 with p.expect_popup() as popup:p.click('#wall')
 w=popup.value
 p.click('#cupOpen');p.select_option('#size','4');p.click('#seed');p.click('#fight')
 t=monotonic();p.wait_for_selector('.lit')
 hits=0;rev=0
 while monotonic()-t<69 and not p.is_visible('#results'):
  cue=p.evaluate("""()=>{let i=[...document.querySelectorAll('.rack:first-child .pad')].findIndex(x=>x.classList.contains('lit'));return [i,document.querySelector('#cue').innerText.includes('MIRROR')]}""")
  if cue[0]<0:p.wait_for_timeout(40);continue
  k=3-cue[0] if cue[1] else cue[0];rev+=cue[1]
  p.wait_for_timeout(230);p.keyboard.press('asdf'[k]);p.wait_for_timeout(110);p.keyboard.press('jkl;'[k]);hits+=1
 print('elapsed',monotonic()-t,'attempts',hits,'mirrors',rev,'results',p.inner_text('#results'),flush=True)
 assert 'P1 WINS' in p.inner_text('#verdict')
 p.click('#replay');assert 'P3 vs P4' in p.inner_text('#fight')
 w.wait_for_function("document.querySelector('#audience').innerText.includes('P3')")
 assert not errors,errors
 print('Handoff passed')
 b.close()
