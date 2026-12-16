"""Force the last animation frame to arrive 10 ms after the buzzer."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from shutil import which
import sys
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=which('chromium'))
    p=b.new_page()
    p.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'dist/index.html').resolve().as_uri())
    for lag,expected_hits in [(499,1),(500,0),(501,0)]:
        hits=p.evaluate("""lag=>{
          home(); choose('bot'); start(); advance(startTime);
          shown=startTime+59500;deadline=shown+900;
          bot={lag,mistake:false};
          answer(0,expected,shown+300);
          advance(startTime+60010);
          return players.map(p=>p.hits)
        }""",lag)
        print(lag,hits)
        assert hits==[1,expected_hits],hits
    b.close()
