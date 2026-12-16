from playwright.sync_api import sync_playwright
from pathlib import Path
from shutil import which
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'))
 p=b.new_page(viewport={'width':1366,'height':768})
 p.set_default_timeout(3200)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('dist/index.html').resolve().as_uri())
 with p.expect_popup() as pop:p.click('#wall')
 w=pop.value
 p.evaluate("""()=>{
  choose('duel');$('tag1').value='ACE';$('tag2').value='NOVA';start();advance(startTime);
  for(let i=0;i<18;i++){
   if(i)cue(startTime+i*1200);
   answer(0,i===9?(expected+1)%4:expected,shown+320);
   answer(1,i===5?(expected+1)%4:expected,shown+280)
  }
  advance(startTime+60001)
 }""")
 w.wait_for_function("document.querySelector('#status').textContent.includes('WINS')")
 result=w.inner_text('#audience')
 w.reload()
 w.wait_for_function("r=>document.querySelector('#audience').innerText===r",arg=result)
 print('Wall refresh restored',result)
 p.click('#reviewOpen')
 assert 'Last lead change' in p.inner_text('#moment')
 w.wait_for_selector('#wallReview:not([hidden])')
 assert w.inner_text('#wallLead')=='ACE by 6 → NOVA by 23'
 w.reload();w.wait_for_selector('#wallReview:not([hidden])')
 assert w.inner_text('#wallLead')==p.inner_text('#margin')
 assert w.locator('#route .goal').count()==1
 assert p.inner_text('#margin')=='ACE by 6 → NOVA by 23'
 assert 'Cue 13 / 18' in p.inner_text('#stamp'),p.inner_text('#stamp')
 assert 'Hit' in p.inner_text('#breakdown')
 p.click('#prev');assert 'Cue 12 /' in p.inner_text('#stamp')
 w.wait_for_function("document.querySelector('#wallCue').innerText.includes('12 / 18')")
 p.click('#moment');assert 'Cue 13 /' in p.inner_text('#stamp')
 p.focus('#scrub');p.keyboard.press('End')
 assert p.is_disabled('#next')
 assert p.evaluate('trace.at(-1).scores.every((s,i)=>s===players[i].score)')
 p.evaluate('advance(resetAt+1)');assert p.is_visible('#review')
 p.set_viewport_size({'width':360,'height':740})
 assert p.evaluate("$('review').scrollWidth<=$('review').clientWidth")
 p.click('#reviewClose');p.click('#home')
 w.wait_for_selector('#wallReview',state='hidden')
 for m in ['solo','bot','duel']:
  p.evaluate("""m=>{choose(m);start();advance(startTime);answer(0,expected,shown+320);advance(startTime+60001)}""",m)
  p.click('#reviewOpen')
  assert p.is_disabled('#next') and p.is_disabled('#prev')
  assert p.locator('#breakdown div').count()==(1 if m=='solo' else 2)
  p.keyboard.press('Escape');p.click('#home')
 assert not errors,errors
 print('Lead changes, replay navigation, totals, pause, mobile width and all modes passed')
 b.close()
