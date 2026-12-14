"""Capturas reais do ARA 401 Sentinela: 3 prints + demo.gif (4 frames).

Uso: ~/workspace/mazora-run/.venv/bin/python capture.py
"""
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
ASSETS = ROOT / "assets"
FRAMES = ROOT.parent / "capturas"
ASSETS.mkdir(exist_ok=True)
FRAMES.mkdir(exist_ok=True)

SEED = """
async () => {
  localStorage.clear();
  const S = window.Sentinela;
  const mk = async (texto) => ({hash: await S.sha256Texto(texto), tamanho: texto.length});
  const base = {
    "documentos/contrato.pdf": await mk("contrato versao final assinado"),
    "documentos/planilha-orcamento.xlsx": await mk("orcamento 2026 revisado"),
    "fotos/familia-praia.jpg": await mk("foto da praia em familia"),
    "codigo/projeto-final.zip": await mk("codigo fonte do projeto final"),
    "notas/diario.txt": await mk("querido diario, hoje foi um bom dia"),
  };
  S.registrar(base);
  return base;
}
"""

VERIFICAR = """
async () => {
  const S = window.Sentinela;
  const mk = async (texto) => ({hash: await S.sha256Texto(texto), tamanho: texto.length});
  const atual = {
    "documentos/contrato.pdf": await mk("contrato versao final assinado"),
    "documentos/planilha-orcamento.xlsx": await mk("orcamento 2026 ALTERADO sem aviso"),
    "codigo/projeto-final.zip": await mk("codigo fonte do projeto final"),
    "notas/diario.txt": await mk("querido diario, hoje foi um bom dia"),
    "documentos/recibo-novo.pdf": await mk("recibo que apareceu do nada"),
  };
  S.definirModo("verificar");
  S.verificar(atual);
}
"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(CHROME), args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1280, "height": 900})
        page.goto(URL)
        page.evaluate(SEED)
        page.wait_for_timeout(300)
        page.screenshot(path=str(ASSETS / "print-1-base.png"))
        page.screenshot(path=str(FRAMES / "frame1.png"))

        page.evaluate(VERIFICAR)
        page.wait_for_timeout(300)
        page.locator("#sec-resultado").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        page.screenshot(path=str(ASSETS / "print-2-verificacao.png"))
        page.screenshot(path=str(FRAMES / "frame2.png"))

        page.locator("#t-historico").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        page.screenshot(path=str(FRAMES / "frame3.png"))

        page.set_viewport_size({"width": 390, "height": 844})
        page.evaluate("window.scrollTo(0,0)")
        page.wait_for_timeout(300)
        page.screenshot(path=str(ASSETS / "print-3-mobile.png"))
        page.screenshot(path=str(FRAMES / "frame4.png"))
        b.close()

    frames = []
    for i in range(1, 5):
        img = Image.open(FRAMES / f"frame{i}.png").convert("RGB")
        img.thumbnail((960, 960))
        frames.append(img)
    largura = max(f.width for f in frames)
    altura = max(f.height for f in frames)
    normalizados = []
    for f in frames:
        fundo = Image.new("RGB", (largura, altura), (13, 21, 18))
        fundo.paste(f, ((largura - f.width) // 2, 0))
        normalizados.append(fundo)
    normalizados[0].save(ASSETS / "demo.gif", save_all=True,
                         append_images=normalizados[1:], duration=1400, loop=0)
    print("prints + demo.gif gerados em", ASSETS)


if __name__ == "__main__":
    main()
