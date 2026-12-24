# Cidadania em Rede

Site do projeto de extensão **Cidadania em Rede: Combate à Desinformação e Promoção da Participação Cidadã**, do IFSC – Câmpus Lages (projeto PJ488-2026, área de Direitos Humanos e Justiça).

O site reúne ferramentas e materiais gratuitos para reconhecer boatos e golpes nas mensagens do dia a dia. O público principal são estudantes, professores, famílias, pessoas idosas e organizações comunitárias de Lages.

## O que tem no site

| Seção | O que faz |
|---|---|
| Três sinais de alerta | Link suspeito, pedido de dados e pressão para repassar |
| Checklist | 12 perguntas de sim ou não sobre autoria, data, fonte original e contexto. Mostra o resultado na hora |
| Simulador | As oito mensagens inventadas da oficina. A pessoa classifica cada uma (golpe, boato, fora de contexto, tem bons indícios) e vê o que observar e como conferir |
| Caiu em um golpe? | O que fazer depois de um Pix, de passar uma senha, e onde registrar ocorrência |
| Vídeos | Três vídeos curtos sobre fotos antigas, com legenda e texto completo |
| Guia em leitura fácil | O guia rápido em frases curtas, uma ideia por linha |
| Materiais por tema | Cartazes, cards, guia, checklist e fichas para baixar, um a um ou em ZIP |
| Kit do multiplicador | Passo a passo para conduzir a oficina de 60 minutos, dicas de mediação e materiais |
| Glossário | Termos como MED, phishing, deepfake e falso parente |
| O projeto e ODS | Dados do projeto e os ODS 4, 10, 16 e 17 |

Recursos de acessibilidade:
- botões **Ouvir**, que leem a seção em voz alta com a voz do próprio navegador;
- controle de **tamanho da letra**, que fica guardado no navegador da pessoa;
- legendas nos vídeos;
- navegação por teclado, com foco visível e link "Ir para o conteúdo";
- fonte Atkinson Hyperlegible, feita para baixa visão;
- botões **Enviar no WhatsApp**, que abrem o WhatsApp com um texto pronto.

Nada do que a pessoa responde no checklist ou no simulador é enviado ou guardado.

## Estrutura

```
index.html          página única: HTML, CSS e JavaScript juntos, sem dependências externas
fontes/             Archivo e Atkinson Hyperlegible (woff2)
materiais/          arquivos para baixar: PDFs, cards PNG, vídeos MP4, legendas VTT, capas JPG e o ZIP
miniaturas/         prévias JPG dos materiais, usadas na página
ferramentas/        scripts de manutenção (gerar_zip.py)
```

## Como ver o site no computador

Abra o `index.html` no navegador. Para os downloads e as legendas funcionarem como num site publicado, rode um servidor local na raiz do projeto:

```
python -m http.server 8000
```

Depois acesse http://localhost:8000.

## Como publicar

O site é estático: basta copiar a pasta inteira para qualquer hospedagem de arquivos (GitHub Pages, servidor do câmpus etc.). Não há build. O tamanho total é de cerca de 12 MB, quase todo dos vídeos.

O código que menciona `window.claude` só é usado quando a página roda como artifact do Claude. Em qualquer outro servidor ele é ignorado, e os links de download funcionam normalmente.

## Como fazer alterações comuns

**Trocar ou incluir um material.** Coloque o arquivo em `materiais/` e uma prévia JPG em `miniaturas/`. Depois copie um item `<li>` da seção de materiais no `index.html` e ajuste o nome, a descrição e o tamanho do arquivo.

**Atualizar o ZIP.** Sempre que um PDF ou PNG mudar, rode:

```
python ferramentas/gerar_zip.py
```

Depois atualize no `index.html` o tamanho mostrado nos botões do ZIP (procure por `ZIP,`).

**Mudar o texto do botão do WhatsApp.** O texto está codificado no próprio link (`https://wa.me/?text=...`). Para gerar um link novo, codifique o texto com `encodeURIComponent` no navegador ou com `urllib.parse.quote` em Python. Quando o site tiver um endereço público, vale incluir o endereço no fim de cada texto.

**Editar o simulador.** As mensagens estão na lista `M`, no script do fim do `index.html`. Cada mensagem tem remetente (`de`), texto (`t`), link opcional (`lk`), horário (`h`), tipo (`k`: `golpe`, `boato`, `contexto` ou `confiavel`), o que observar (`o`) e como conferir (`a`). Se mudar as mensagens, atualize também as fichas de atividade em PDF e o resumo do resultado no script, que cita os números das mensagens.

**Glossário e ODS.** Os textos estão escritos direto no HTML, nas seções `#glossario` e `#ods`.

## Cuidados com o conteúdo

- Todas as mensagens de exemplo são inventadas. Pessoas, empresas, a cidade de Vila Serena e os endereços terminados em `.exemplo` não existem. Mantenha assim: não use prints reais com nomes ou números de pessoas.
- A linguagem é positiva e não punitiva: o objetivo é verificar, não culpar quem compartilhou.
- Antes de citar um serviço (banco, delegacia, agência de checagem), confira se o endereço ainda está certo. Prazos como o do MED (80 dias) podem mudar.
- Os blocos dos ODS usam as cores oficiais com número e nome. Se forem trocados pelos ícones oficiais da ONU, siga as diretrizes de uso da ONU.

## Pendências conhecidas

- Os PDFs e a narração dos vídeos ainda dizem "IFSC Câmpus Lages", sem o traço usado no site.
- O site não tem e-mail nem telefone de contato da equipe.
- Os endereços do Procon SC, da Agência Lupa e do Estadão Verifica não foram conferidos. Por isso aparecem sem link.

## Equipe

- Coordenação: Prof. Edinilson da Silva Vida (Coordenadoria do Curso Técnico em Desenvolvimento de Sistemas, IFSC – Câmpus Lages)
- Estudantes extensionistas: Luana da Silva Moraes de Souza e Adeline Nayituriki

## Licenças

As fontes Archivo e Atkinson Hyperlegible são distribuídas sob a SIL Open Font License. A licença dos textos, materiais e vídeos do projeto ainda não foi definida: consulte a coordenação antes de reutilizá-los fora dos fins educativos do projeto.
