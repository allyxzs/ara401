# 🛡️ ARA 401 Sentinela

**Monitor local de integridade de arquivos — saiba o que mudou, sumiu ou apareceu.**

![Versão](https://img.shields.io/badge/vers%C3%A3o-1.0.0-1f9d6c?style=flat-square)
![Local-first](https://img.shields.io/badge/local--first-100%25-3ddc97?style=flat-square)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-57b6ff?style=flat-square)
![Idioma](https://img.shields.io/badge/idioma-pt--BR-ffc857?style=flat-square)
![CI](https://github.com/allyxzs/ara401/actions/workflows/ci.yml/badge.svg)

O **ARA 401 Sentinela** faz parte da família **ARA 400**: agentes locais, privados e especializados — um número, uma função. A função do 401 é vigiar a integridade dos seus arquivos importantes **sem que nenhum deles saia da sua máquina**. A identidade visual é a de um posto de vigia noturno: radar varrendo a noite, luz de lamparina âmbar e livro de registro em tipografia serifada.

🌐 **Use agora:** https://allyxzs.github.io/ara401/
🎻 **Família completa:** https://allyxzs.github.io/ara400/

![Demonstração do ARA 401 Sentinela](assets/demo.gif)

## Como funciona

1. **Crie um conjunto** vigiado (ex.: “Documentos”, “Fotos da família”, “Projeto final”).
2. **Registre a linha de base**: arraste arquivos ou uma pasta inteira. O Sentinela calcula o **SHA-256** de cada arquivo no seu navegador (Web Crypto) e guarda hash + tamanho no `localStorage`.
3. **Verifique quando quiser**: volte, solte os mesmos arquivos/pasta e veja o relatório — ✅ íntegros, ✏️ alterados, 👻 sumiram, 🆕 novos.
4. **Exporte** o relatório da verificação ou a linha de base em **JSON**; importe a base em outro aparelho com validação e rejeições explicadas.
5. O **histórico** guarda as últimas 50 verificações, e você pode aceitar o estado atual como nova base com um clique.

![Linha de base registrada](assets/print-1-base.png)
![Resultado de uma verificação](assets/print-2-verificacao.png)
![No celular, sem overflow](assets/print-3-mobile.png)

## Recursos

- 🔐 SHA-256 via Web Crypto, calculado localmente — nenhum upload, nenhuma conta, nenhum servidor
- 📁 Arquivos soltos, múltiplos ou pasta inteira (arrastar e soltar ou seletores)
- 🗂️ Vários conjuntos vigiados, com salvamento automático no navegador
- 📊 Relatório de verificação exportável em JSON + histórico
- ⬆️⬇️ Export/import da linha de base com validação (hash, tamanho e formato conferidos)
- ♿ Acessibilidade: foco visível, `aria-labels`, `aria-live` nos avisos, navegação por teclado na zona de soltar
- 📱 Responsivo, sem rolagem horizontal em 390px
- 🧩 Um único `index.html`, zero dependências — funciona abrindo o arquivo direto

## Limites honestos

- O navegador **não monitora em segundo plano**: a verificação é sob demanda, quando você volta e solta os arquivos de novo.
- Arquivos são identificados pelo caminho/nome informado pelo navegador; **renomear** aparece como “sumiu + novo”.
- A linha de base vive no `localStorage` deste navegador — limpar os dados do site apaga os conjuntos. Exporte o JSON para ter cópia.
- Hash igual significa conteúdo igual (SHA-256). O Sentinela **detecta** a mudança, mas não diz quem mudou nem recupera o arquivo — ele é um alarme, não um backup.

## Desenvolvimento

```bash
# verificação headless (32 checks: hash conhecido, detecção de
# alteração/remoção/adição, persistência, import inválido, a11y, mobile)
~/workspace/mazora-run/.venv/bin/python verify.py

# regenerar prints e demo.gif
~/workspace/mazora-run/.venv/bin/python capture.py
```

## Família ARA 400

| Nº | Agente | Função |
|---|---|---|
| 400 | Orquestra | Hub e catálogo da família |
| **401** | **Sentinela** | **Integridade de arquivos (este)** |
| 420 | Studio | Editor visual |
| 421 | Cloud Publisher | Publica ZIP no GitHub |
| 422 | Social Profile Monitor | Monitora perfis sociais |
| 423 | Organizador de Documentos | Organiza documentos |
| 424 | Verificador de Fatos | Consenso e checagem de fatos |
| 426 | Pulse | Saúde de sites e APIs |
| 427 | — | Planejamento pessoal |
| 428 | Social Signals | Sinais sociais |
| 429 | RepoDNA | Identidade e arquitetura de repositórios |
| 432 | Regressa | Plano de testes a partir do git diff |

Feito com 💚 pela [allyxzs](https://github.com/allyxzs) e pela EDITH.
