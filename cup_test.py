from playwright.sync_api import sync_playwright
from pathlib import Path
from shutil import which
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'))
 p=b.new_page(viewport={'width':1366,'height':768})
 p.set_default_timeout(3600)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(sys.argv[1] if len(sys.argv)>1 else Path('dist/index.html').resolve().as_uri())
 with p.expect_popup() as popup:p.click('#wall')
 w=popup.value
 w.on('pageerror',lambda e:errors.append(str(e)))
 for n in [8,4]:
  p.click('#cupOpen')
  p.select_option('#size',str(n))
  inputs=p.locator('#seeds input')
  inputs.nth(0).fill('ACE')
  inputs.nth(1).fill('ace')
  p.click('#seed')
  assert 'different' in p.inner_text('#cupError')
  inputs.nth(1).fill('NOVA')
  p.click('#seed')
  w.wait_for_selector('#wallTree .current')
  assert p.locator('#tree .match').count()==n-1
  p.click('#fight')
  p.keyboard.press('Escape')
  assert p.evaluate('cup.scores.length')==0
  for i in range(-1,n-1):
   p.click('#fight')
   p.evaluate("""tie=>{advance(startTime);answer(0,expected,shown+300);answer(1,expected,shown+(tie?300:600));advance(startTime+60000)}""",i==-1)
   assert p.evaluate('cup.scores.length')==i+1
   p.click('#replay')
   if i==0:
    p.reload()
    p.click('#cupOpen')
    assert p.evaluate('cup.scores.length')==1
  w.wait_for_function("document.querySelector('#status').textContent==='CUP CHAMPION'",timeout=3200)
  assert w.inner_text('#audience')=='ACE'
  assert not p.is_visible('#fight')
  p.click('#endCup')
  assert p.evaluate('cup===null')
  print(n,'players passed, including cancel, draw, reload and spectator champion')
 p.set_viewport_size({'width':360,'height':740})
 p.click('#cupOpen')
 p.select_option('#size','8')
 p.click('#seed')
 assert p.evaluate("document.querySelector('#cupBox').scrollWidth<=document.querySelector('#cupBox').clientWidth")
 assert not errors,errors
 print('Mobile bracket fits')
 b.close()
