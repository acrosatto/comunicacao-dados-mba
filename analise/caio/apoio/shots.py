import subprocess, pathlib, sys
from PIL import Image
import tempfile
S = pathlib.Path(tempfile.gettempdir()) / 'capturas_slides'  # fora do repositório: perfis do Edge e imagens
S.mkdir(exist_ok=True)
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').replace('.passo { opacity: 0;', '.passo { opacity: 1;')
ims = []
for k in range(1, 9):
    h = S / f'prev{k}.html'; h.write_text(src.replace('escala(); mostra();', f'i = {k - 1}; escala(); mostra();'), encoding='utf-8')
    out = S / f'sl{k}.png'
    import time
    for t in range(4):
      if out.exists(): break
      subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless', '--disable-gpu', f'--user-data-dir={S / ("edge" + str(k))}', '--window-size=1280,720', f'--screenshot={out}', h.as_uri()], capture_output=True, timeout=60); time.sleep(2)
    ims.append(Image.open(out))
w = Image.new('RGB', (2560, 2880 + 0), 'gray')
for k, im in enumerate(ims): w.paste(im, ((k % 2) * 1280, (k // 2) * 720))
w.save(S / 'slides.png'); print('capturas em', S)
