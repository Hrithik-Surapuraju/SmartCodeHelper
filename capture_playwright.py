from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

shot_dir = Path(r"C:\SmartCodeHelper\screenshots")
shot_dir.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 2200}, device_scale_factor=1)
    page.goto('http://localhost:8506', wait_until='networkidle')
    page.wait_for_timeout(6000)
    page.wait_for_selector('text=Smart Code Helper', timeout=30000)
    page.screenshot(path=str(shot_dir / 'overview-full.png'), full_page=True)

    page.get_by_role('button', name='Load June 2025 demo').click()
    page.wait_for_timeout(2500)
    page.screenshot(path=str(shot_dir / 'demo-loaded-full.png'), full_page=True)

    combo = page.get_by_role('combobox').first
    combo.click()
    page.wait_for_timeout(800)
    page.get_by_text('Convert code between languages', exact=True).last.click()
    page.wait_for_timeout(1500)
    page.screenshot(path=str(shot_dir / 'conversion-full.png'), full_page=True)
    browser.close()

# Create cleaner crops for docs
for src, dst, box in [
    ('overview-full.png', 'overview.png', (0, 0, 1440, 1200)),
    ('overview-full.png', 'hero.png', (300, 110, 1240, 520)),
    ('overview-full.png', 'sidebar.png', (0, 80, 300, 1280)),
    ('demo-loaded-full.png', 'demo-loaded.png', (0, 900, 1440, 2200)),
    ('conversion-full.png', 'conversion-section.png', (0, 900, 1440, 2200)),
]:
    img = Image.open(shot_dir / src)
    img.crop(box).save(shot_dir / dst)