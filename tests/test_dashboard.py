"""Optional browser smoke test; requires Playwright and Chromium."""
import csv
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]

def main():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':1100},device_scale_factor=1,accept_downloads=True)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto((ROOT/'index.html').as_uri())
        assert page.locator('#enrolments').inner_text()=='240'
        assert page.locator('#collected').inner_text()=='₹43,98,000'
        page.screenshot(path=str(ROOT/'assets/dashboard.png'),full_page=True)
        page.select_option('#centre','Delhi')
        assert page.locator('#enrolments').inner_text()=='51'
        page.select_option('#status','Unpaid')
        assert all('Unpaid' in item for item in page.locator('#records tr').all_inner_texts())
        with page.expect_download() as dl:
            page.click('#export')
        with open(dl.value.path()) as f:
            records=list(csv.DictReader(f))
        assert records and all(r['centre']=='Delhi' and r['payment_status']=='Unpaid' for r in records)
        page.click('#reset')
        page.fill('#search','S0001')
        assert page.locator('#records tr').count()==1
        page.fill('#search','not-found')
        assert 'No matching' in page.locator('#records').inner_text()
        page.click('#reset')
        page.click('#next')
        assert 'Page 2' in page.locator('#pageInfo').inner_text()
        page.set_viewport_size({'width':390,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        browser.close()
    print('Browser smoke test passed: totals, filtering, export, search, pagination, mobile fit.')

if __name__ == "__main__":
    main()
