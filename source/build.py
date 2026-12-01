"""Builds ../index.html from template.html and the files in assets/.
Every image and sound is embedded into the page, so the game stays one self-contained file.

Usage (from the source/ folder):  python3 build.py
"""
import base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = [
    ('IMG_GROUT', 'images/grout.webp', 'image/webp'),
    ('IMG_ARPIT', 'images/arpit.webp', 'image/webp'),
    ('IMG_ARPIT_T', 'images/arpit_t.webp', 'image/webp'),
    ('SND_GROUT', 'audio/s_grout.mp3', 'audio/mpeg'),
    ('SND_ARPIT', 'audio/s_arpit.mp3', 'audio/mpeg'),
    ('SND_HISS', 'audio/s_hiss.mp3', 'audio/mpeg'),
    ('SND_DHOP', 'audio/s_dhop.mp3', 'audio/mpeg'),
    ('SND_TADBAN', 'audio/s_tadban.mp3', 'audio/mpeg'),
    ('IMG_SHERU', 'images/sheru.webp', 'image/webp'),
    ('IMG_GROUT_S', 'images/grout_s.webp', 'image/webp'),
    ('IMG_SRK', 'images/srk_head.webp', 'image/webp'),
    ('SND_HAKLA', 'audio/s_hakla.mp3', 'audio/mpeg'),
    ('IMG_BAT', 'images/bat.webp', 'image/webp'),
    ('SND_BATIN', 'audio/s_batin.mp3', 'audio/mpeg'),
    ('SND_BATSONG', 'audio/s_batsong.mp3', 'audio/mpeg'),
    ('SND_SHONI', 'audio/s_shoni.mp3', 'audio/mpeg'),
    ('SND_GANNA', 'audio/s_ganna.mp3', 'audio/mpeg'),
    ('SND_JUICEPILA', 'audio/s_juicepila.mp3', 'audio/mpeg'),
    ('SND_PUNEET', 'audio/s_puneet.mp3', 'audio/mpeg'),
    ('IMG_PUNEET', 'images/puneet.webp', 'image/webp'),
    ('IMG_PUNS', 'images/puneet_s.webp', 'image/webp'),
    ('IMG_RAVI1', 'images/ravi_1.webp', 'image/webp'),
    ('IMG_RAVI2', 'images/ravi_2.webp', 'image/webp'),
    ('SND_GHEE', 'audio/s_ghee.mp3', 'audio/mpeg'),
    ('SND_RAVI', 'audio/s_ravi.mp3', 'audio/mpeg'),
    ('SND_RKATK', 'audio/s_rkatk.mp3', 'audio/mpeg'),
]

def data_uri(path, mime):
    with open(os.path.join(HERE, 'assets', path), 'rb') as f:
        return f'data:{mime};base64,' + base64.b64encode(f.read()).decode()

with open(os.path.join(HERE, 'template.html'), encoding='utf-8') as f:
    html = f.read()
for key, path, mime in ASSETS:
    html = html.replace('%%' + key + '%%', data_uri(path, mime))
missing = [k for k, _, _ in ASSETS if '%%' + k + '%%' in html]
assert not missing, missing
out = os.path.join(HERE, '..', 'index.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print('Built', os.path.normpath(out), round(len(html) / 1024), 'KB')
