# Changelog — ARA 401 Sentinela

## 1.0.0 — 2026-12-14

- Lançamento do Sentinela, o agente de integridade de arquivos da família ARA 400.
- Conjuntos vigiados com salvamento automático no navegador (localStorage).
- Registro de linha de base com SHA-256 (Web Crypto) de arquivos ou pasta inteira, via arrastar e soltar ou seletores.
- Verificação sob demanda com relatório ✅ íntegros / ✏️ alterados / 👻 sumiram / 🆕 novos.
- Exportação do relatório e da linha de base em JSON; importação validada com rejeições explicadas.
- Histórico das últimas 50 verificações e opção de aceitar o estado atual como nova base.
- Acessibilidade (foco visível, aria-labels, aria-live) e layout responsivo sem overflow em 390px.
- Verificação headless com 31 checks (verify.py).
