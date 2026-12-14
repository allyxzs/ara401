"""Verificação headless do ARA 401 Sentinela (Playwright).

Uso: ~/workspace/mazora-run/.venv/bin/python verify.py
"""
import hashlib
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
results = []


def check(name, ok, extra=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f" ({extra})" if extra and not ok else ""))


def main():
    errors = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(CHROME), args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1280, "height": 900})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL)
        ev = lambda expr, arg=None: page.evaluate(f"(a) => {expr}", arg)

        check("sem erros de JS", not errors, "; ".join(errors))
        check("titulo", "ARA 401 Sentinela" in page.title())
        check("radar do posto de vigia ativo", ev("window.__radar") is True)
        check("sem sprite da Lia", ev("document.querySelectorAll('canvas').length") == 1
              and page.locator("#radar").count() == 1)

        esperado_abc = hashlib.sha256(b"abc").hexdigest()
        check("sha256('abc') confere com hashlib",
              ev("window.Sentinela.sha256Texto('abc')") == esperado_abc)
        esperado_vazio = hashlib.sha256(b"").hexdigest()
        check("sha256('') confere com hashlib",
              ev("window.Sentinela.sha256Texto('')") == esperado_vazio)

        base = {"a.txt": {"hash": "a" * 64, "tamanho": 3},
                "b.txt": {"hash": "b" * 64, "tamanho": 5},
                "c.txt": {"hash": "c" * 64, "tamanho": 7}}
        atual = {"a.txt": {"hash": "a" * 64, "tamanho": 3},
                 "b.txt": {"hash": "d" * 64, "tamanho": 9},
                 "d.txt": {"hash": "e" * 64, "tamanho": 1}}
        r = ev("window.Sentinela.comparar(a.base, a.atual)", {"base": base, "atual": atual})
        check("comparar: integro", r["ok"] == ["a.txt"], str(r))
        check("comparar: alterado detectado", r["alterados"] == ["b.txt"], str(r))
        check("comparar: sumido detectado", r["sumiram"] == ["c.txt"], str(r))
        check("comparar: novo detectado", r["novos"] == ["d.txt"], str(r))

        ev("localStorage.clear(); location.reload()")
        page.wait_for_function("() => !!window.Sentinela")
        ev("window.Sentinela.registrar(a)", base)
        check("registrar grava 3 arquivos", ev("Object.keys(window.Sentinela.conjunto().base).length") == 3)
        check("stat arquivos = 3", page.inner_text("#st-arquivos") == "3")
        check("base renderizada na tabela", page.locator("#base-lista tbody tr").count() == 3)
        ev("window.Sentinela.verificar(a)", atual)
        check("resultado visivel", page.locator("#sec-resultado").is_visible())
        check("resumo ok=1", page.inner_text("#r-ok") == "1")
        check("resumo alterados=1", page.inner_text("#r-mudou") == "1")
        check("resumo sumiram=1", page.inner_text("#r-sumiu") == "1")
        check("resumo novos=1", page.inner_text("#r-novo") == "1")
        rel = ev("window.Sentinela.ultimoRelatorio()")
        check("relatorio exportavel estruturado",
              rel["app"] == "ara401-sentinela" and rel["resumo"]["alterados"] == 1)
        check("historico registrou verificacao", ev("window.Sentinela.estado().historico.length") == 1)

        page.reload()
        page.wait_for_function("() => !!window.Sentinela")
        check("persistencia apos reload (base)", ev("Object.keys(window.Sentinela.conjunto().base).length") == 3)
        check("persistencia apos reload (historico)", ev("window.Sentinela.estado().historico.length") == 1)

        valido = {"app": "ara401-sentinela", "base": base}
        check("import valido aceito", ev("window.Sentinela.validarImportacao(a).ok", valido) is True)
        check("import sem app rejeitado",
              ev("window.Sentinela.validarImportacao(a).ok", {"base": base}) is False)
        check("import hash invalido rejeitado",
              ev("window.Sentinela.validarImportacao(a).ok",
                 {"app": "ara401-sentinela", "base": {"x.txt": {"hash": "zz", "tamanho": 1}}}) is False)
        check("import nao-objeto rejeitado",
              ev("window.Sentinela.validarImportacao(a).ok", "texto") is False)
        erros = ev("window.Sentinela.validarImportacao(a).erros",
                   {"app": "ara401-sentinela", "base": {"x.txt": {"hash": "zz", "tamanho": -1}}})
        check("rejeicao lista motivos claros", len(erros) == 2, str(erros))

        ev("window.Sentinela.definirModo('verificar')")
        check("modo verificar aria-pressed",
              page.get_attribute("#modo-verificar", "aria-pressed") == "true")
        check("zona de drop rotulada", bool(page.get_attribute("#zona", "aria-label")))
        check("avisos aria-live", page.get_attribute("#avisos", "aria-live") == "polite")
        check("botoes com rotulo acessivel",
              ev("[...document.querySelectorAll('button')].every(b => (b.textContent.trim() || b.getAttribute('aria-label')))"))

        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(200)
        check("sem overflow horizontal em 390px",
              ev("document.documentElement.scrollWidth <= 390"),
              str(ev("document.documentElement.scrollWidth")))
        b.close()

    print(f"\n{sum(results)}/{len(results)} checks")
    raise SystemExit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
