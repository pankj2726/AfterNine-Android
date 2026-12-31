from playwright.sync_api import sync_playwright
from pathlib import Path
from zipfile import ZipFile
import tempfile
with tempfile.TemporaryDirectory() as root,sync_playwright() as p:
 with ZipFile('out/release.apk') as z:z.extractall(root)
 b=p.chromium.launch(executable_path=__import__('os').getenv('CHROME','/usr/bin/chromium'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844})
 page.on('pageerror',lambda err:print(err))
 page.set_default_timeout(6000)
 page.route('https://**/*',lambda route:route.abort())
 page.goto((Path(root)/'assets/index.html').as_uri())
 page.screenshot(path='out/home.png')
 page.click('text=Live TV')
 assert page.locator('.entry').count()==25
 page.click('#more');assert page.locator('.entry').count()==50
 page.fill('#discover','Plex');assert page.locator('.entry a').first.get_attribute('href').startswith('https://watch.plex.tv/')
 page.get_by_text('Movies',exact=True).first.click()
 page.select_option('select','2160p');assert page.locator('.entry').count()==1
 page.click('.mark');page.click('.item');assert 'webm' in page.locator('video').get_attribute('src')
 page.click('[aria-label=Close]');page.get_by_text('My list',exact=True).click()
 assert 'His Girl Friday' in page.inner_text('main')
 page.get_by_text('World',exact=True).first.click()
 page.get_by_text('Dramas',exact=True).click();page.fill('#discover','Parizaad');assert page.locator('.entry').count()==3
 page.click('.item');assert 'studio.afternine.player' in page.locator('iframe').get_attribute('src')
 page.click('[aria-label=Close]')
 page.get_by_text('Originals',exact=True).click()
 page.click('.save');page.click('.play')
 page.wait_for_function('document.querySelector("video").currentTime>1')
 page.click('[aria-label=Close]');page.reload();page.get_by_text('Originals',exact=True).click();assert 'Resume' in page.inner_text('.play')
 page.get_by_text('My list',exact=True).click();assert page.locator('.card').count()==1
 page.click('.card');page.click('.play');page.wait_for_function('document.querySelector("video").currentTime>=1')
 page.click('footer button');page.wait_for_function('document.querySelector("video").currentTime>0')
 page.click('[aria-label=Close]');page.get_by_text('Explore',exact=True).first.click()
 page.get_by_text('Sci-fi',exact=True).first.click();page.get_by_text('Originals',exact=True).click()
 assert page.inner_text('.card strong >> nth=0')=='Last Local'
 page.evaluate('state.progress={};draw()');assert page.inner_text('h1')=='Red Orbit'
 for i in range(6):
  page.evaluate('play(%d)'%i);page.wait_for_function('document.querySelector("video").currentTime>0')
  assert abs(page.evaluate('document.querySelector("video").duration')-24)<.2
 print('PASS • bookmark, resume, next, genre and continuity ranking, six local videos')
 b.close()
