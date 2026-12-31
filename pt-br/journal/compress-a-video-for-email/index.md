---
lang: pt-br
layout: journal
slug: compress-a-video-for-email
ref: /journal/compress-a-video-for-email/
permalink: /pt-br/journal/compress-a-video-for-email/
translated_from: 2026-12-20
last_updated: 2026-12-23
date: 2026-12-23
title: "Como comprimir vídeo para e-mail: limites de tamanho e cálculo da taxa de bits"
seo:
  title: "Comprimir vídeo para email: limites e taxa de bits"
  description: "Como comprimir vídeo para email: o Gmail aceita 25 MB; o app Outlook e o Mail do iCloud, 20 MB. Veja a margem segura e a taxa de bits que cabe."
  keywords:
    - "comprimir vídeo para email"
    - "comprimir video para enviar email"
    - "comprimir video para email gratis"
    - "comprimir video iphone para enviar por email"
    - "comprimir video mp4 para enviar por email"
    - "como enviar um vídeo grande por email pelo celular"
    - "como enviar video grande por email outlook"
lede: "Todo provedor de e-mail limita o tamanho dos anexos, e um vídeo chega a esse limite depressa. Um limite de 25 MB não aceita um arquivo de 25 MB, porque o anexo é codificado para viajar e cresce cerca de um terço. Uma conta simples transforma o tamanho que cabe em taxa de bits."
quick_answer: "Para comprimir um vídeo para e-mail, reduza o arquivo a cerca de três quartos do limite do provedor: 18 MB no Gmail pessoal, que aceita 25 MB de anexos, e 15 MB no app Outlook (contas como Outlook.com) ou no Mail do iCloud, que aceitam 20 MB. Em contas Exchange de trabalho, o limite padrão é de 10 MB. A margem existe porque o anexo viaja em Base64, o que aumenta a mensagem em cerca de 33%. A taxa de bits total, em kbps, é o alvo em MB × 8.000 dividido pela duração em segundos. Se a taxa ficar baixa demais, envie um link."
excerpt: "Vídeo por e-mail: limites de anexo do Gmail, do Outlook, do Exchange e do Mail do iCloud, por que o Base64 pede uma margem e a taxa de bits que cabe em cada duração."
faq:
  - q: "Qual é o tamanho máximo de vídeo que dá para enviar pelo Gmail?"
    a: "Contas pessoais do Gmail enviam até 25 MB de anexos por mensagem, somados; contas escolares e de trabalho seguem o limite definido pelo administrador do Google Workspace. Acima do limite, o Gmail tira o anexo e o adiciona como link do Google Drive. Como o anexo é codificado em Base64 para viajar, mire num vídeo de cerca de 18 MB se ele precisar chegar como anexo de verdade."
  - q: "Por que meu vídeo volta se ele está abaixo do limite de anexo?"
    a: "Há três motivos comuns. O anexo é codificado em Base64 antes de viajar, e a documentação do Microsoft Exchange diz que isso aumenta a mensagem em cerca de 33%, então um arquivo perto do limite pode passar dele depois de codificado. Alguns limites contam a mensagem inteira, não só o anexo; a Microsoft diz que os 20 MB do Outlook incluem o e-mail. E o servidor de quem recebe tem o próprio limite, que pode ser menor que o seu, como os 10 MB padrão do Exchange."
  - q: "Como calcular a taxa de bits para um tamanho de arquivo?"
    a: "Multiplique o tamanho alvo em megabytes por 8.000 para ter quilobits, divida pela duração do vídeo em segundos para ter a taxa de bits total em kbps e subtraia a taxa de bits do áudio. O que sobra é a taxa do vídeo. Para um alvo de 18 MB e um vídeo de 90 segundos: 18 × 8.000 = 144.000 quilobits, dividido por 90 dá 1.600 kbps, menos 128 kbps de áudio, sobram cerca de 1.470 kbps para a imagem."
  - q: "Devo usar H.264 ou HEVC num vídeo para mandar por e-mail?"
    a: "H.264 em MP4, a menos que você saiba que a outra pessoa usa um aparelho Apple recente. A Apple diz que o HEVC comprime melhor que o H.264, então um arquivo HEVC fica melhor no mesmo tamanho, mas você não controla onde o anexo será aberto, e o H.264 é o formato que quase tudo reproduz. Se quem recebe usa um iPhone, iPad ou Mac atual, o HEVC dá mais qualidade no mesmo tamanho."
  - q: "E se o vídeo for longo demais para ficar pequeno o bastante?"
    a: "Envie um link. O Mail Drop, no app Mail da Apple e no Mail do iCloud, manda arquivos de até 5 GB como um link de download que vence em 30 dias, e o Mail oferece essa opção quando a mensagem passa do limite do provedor. O Gmail troca sozinho um anexo grande demais por um link do Google Drive. Um vídeo de cinco minutos espremido em 15 MB deixa cerca de 270 kbps para a imagem, um quarto do que o YouTube recomenda até para envios em 360p."
  - q: "O MediaKit comprime um vídeo até um tamanho específico?"
    a: "Sim. “Comprimir vídeo” tem o modo “Tamanho alvo”, que aceita um número em KB, MB ou GB. O MediaKit divide o alvo pela duração do vídeo, tira a taxa de bits de áudio que você escolheu, reserva 3%, codifica e mede o arquivo gerado; se errou, codifica de novo com a taxa corrigida. Se ainda assim não couber, ele para com um erro em vez de devolver um arquivo grande demais. Tudo roda no próprio aparelho, no iPhone, no iPad e no Mac, e “Comprimir vídeo” é uma das cinco ferramentas que continuam grátis depois dos 3 primeiros dias."
mentioned_apps:
  - mediakit
read_time: "8 min de leitura"
---

A 8 Mbps, a taxa que o YouTube recomenda para envios em 1080p, um minuto de vídeo ocupa 60 MB. É mais que o dobro do que o Gmail anexa. Para o vídeo caber no e-mail, escolha um alvo abaixo do limite do seu provedor, calcule a taxa de bits que cabe nele e recodifique o vídeo com essa taxa. O iPhone e o Mac já ajudam sem instalar nada, e o nosso app [MediaKit](/pt-br/apps/mediakit/) faz a conta no próprio aparelho, sem enviar o vídeo a lugar nenhum.

## Qual é o tamanho máximo de vídeo por e-mail?

| Serviço | Limite | O que conta | Acima do limite |
|---|---|---|---|
| Gmail, conta pessoal | 25 MB | Todos os anexos da mensagem somados | O Gmail troca o anexo por um link do Google Drive |
| App Outlook, contas de internet como Outlook.com | 20 MB | Os anexos mais o próprio e-mail | A Microsoft sugere compactar ou compartilhar um link da nuvem |
| Exchange, contas de trabalho | 10 MB por padrão | A mensagem inteira; o administrador pode mudar | Idem |
| Mail do iCloud | 20 MB | Mensagens enviadas e recebidas | Até 5 GB com o Mail Drop ativado |
| Mail Drop (app Mail da Apple, Mail do iCloud) | 5 GB | A mensagem com os anexos; cada link vence em 30 dias | O Mail Drop não consegue enviar |

Os limites são os das páginas de ajuda de cada provedor, lidas em 23 de dezembro de 2026: [Ajuda do Gmail](https://support.google.com/mail/answer/6584?hl=pt-BR), [Suporte da Microsoft](https://support.microsoft.com/pt-br/office/enviar-arquivos-grandes-com-o-outlook-8c698842-b462-4a4c-8d53-5c5dd04f77ef), [limites do Mail do iCloud](https://support.apple.com/pt-br/102198) e [limites do Mail Drop](https://support.apple.com/pt-br/108329). Contas escolares e de trabalho podem ter limites menores, definidos pelo administrador, e o servidor de quem recebe aplica o próprio. A [documentação do Exchange](https://learn.microsoft.com/pt-br/exchange/mail-flow/message-size-limits) diz que a mensagem precisa respeitar os limites de quem envia e de quem recebe, então o menor limite do caminho decide.

## Por que um limite de 25 MB não aceita um arquivo de 25 MB?

E-mail é um formato de texto. Antes de viajar como anexo, o vídeo é codificado em Base64: cada três bytes do arquivo viram quatro caracteres de texto, em linhas de até 76 caracteres ([RFC 2045, seção 6.8](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"} (em inglês)). A mensagem que atravessa a rede fica cerca de um terço maior que o arquivo no seu disco.

O limite pode ser medido antes ou depois dessa codificação, e as páginas de ajuda para o público raramente dizem qual é o caso. A documentação do Exchange diz: o Base64 acrescenta cerca de 33%, então um limite de mensagem de 64 MB permite na prática cerca de 48 MB. E a página do Outlook avisa que os 20 MB incluem o e-mail, não só o anexo.

Por isso, a regra prática é mirar em três quartos do limite informado:

| Limite informado | Mire num arquivo de cerca de |
|---|---|
| 25 MB (Gmail) | 18 MB |
| 20 MB (Outlook, Mail do iCloud) | 15 MB |
| 10 MB (padrão do Exchange) | 7,5 MB |

Errar para menos custa um pouco de qualidade de imagem. Errar para mais significa um e-mail devolvido, ou um link onde você queria um anexo.

## Como calcular a taxa de bits que cabe?

O tamanho do arquivo é a taxa de bits multiplicada pela duração. Faça a conta ao contrário:

1. **Converta o alvo em quilobits.** Megabytes × 8.000, contando 1 MB como 1.000.000 de bytes.
2. **Divida pela duração em segundos.** O resultado é a taxa de bits total em kbps.
3. **Subtraia o áudio.** 128 kbps é comum para estéreo; 64 kbps bastam para fala.
4. **O resto é a taxa do vídeo.** Reserve alguns por cento para o próprio contêiner.

Em uma linha: taxa do vídeo (kbps) = alvo em MB × 8.000 ÷ duração em segundos − taxa do áudio (kbps).

Um vídeo de 90 segundos para o Gmail: 18 MB × 8.000 = 144.000 quilobits. Dividido por 90 segundos, dá 1.600 kbps. Tirando 128 kbps de áudio, sobram cerca de 1.470 kbps para a imagem.

A mesma conta para durações comuns, já descontados os 128 kbps de áudio:

| Duração | Arquivo de 7,5 MB | Arquivo de 15 MB | Arquivo de 18 MB |
|---|---|---|---|
| 30 segundos | 1.870 kbps | 3.870 kbps | 4.670 kbps |
| 1 minuto | 870 kbps | 1.870 kbps | 2.270 kbps |
| 2 minutos | 370 kbps | 870 kbps | 1.070 kbps |
| 5 minutos | 70 kbps | 270 kbps | 350 kbps |

Os valores estão arredondados para baixo.

## Que resolução e codec escolher?

Uma taxa de bits é folgada ou apertada conforme o quadro que precisa preencher. Para comparar, as [configurações de envio recomendadas pelo YouTube](https://support.google.com/youtube/answer/1722171?hl=pt-BR) para taxa de quadros padrão pedem 8 Mbps em 1080p, 5 Mbps em 720p, 2,5 Mbps em 480p e 1 Mbps em 360p. São números altos, porque o YouTube recodifica tudo o que recebe, mas mostram como a necessidade cai com o tamanho do quadro: 1080p tem 2,25 vezes os pixels de 720p.

Uma regra aproximada: se a taxa disponível para o vídeo fica bem abaixo da metade do número do YouTube para a resolução dele, desça um degrau de resolução. Assim, um vídeo de um minuto em 18 MB (2.270 kbps) fica melhor em 720p que em 1080p, e em 7,5 MB (870 kbps) o lugar dele é 480p ou menos. Três outros ajustes mudam o resultado:

- **Taxa de bits do áudio.** Num vídeo de alguém falando, usar 64 kbps em vez de 128 kbps libera a diferença para a imagem. Num vídeo de cinco minutos em 15 MB, isso dá quase um quarto a mais de taxa de vídeo.
- **Taxa de quadros.** Um vídeo a 60 quadros por segundo distribui os bits pelo dobro de quadros de um a 30. Os números do YouTube para 48 a 60 quadros são cerca de 50% maiores que os de 24 a 30.
- **Codec.** A Apple diz que o [HEVC comprime melhor que o H.264](https://support.apple.com/pt-br/116944), e aparelhos Apple recentes o reproduzem. Mas você não controla onde o anexo será aberto, e o H.264 em MP4 toca em quase tudo. A mesma página informa que, ao compartilhar com um aparelho que não aceita o formato novo, a mídia *pode* ser enviada automaticamente em H.264; para um arquivo que você já comprimiu, é mais simples escolher H.264 desde o início.

## Como diminuir o vídeo no iPhone e no Mac sem instalar nada?

Comece cortando o que sobra. No app Fotos do iPhone, abra o vídeo, toque no botão Editar, arraste as extremidades do visor abaixo do vídeo e toque em OK; depois escolha “Salvar Vídeo como Novo Clipe” para manter o original ([guia da Apple](https://support.apple.com/pt-br/guide/iphone/iph1d1344a2d/ios)). Para os próximos vídeos, você pode [baixar a resolução de gravação](https://support.apple.com/pt-br/116944) em Ajustes > Câmera > Gravar Vídeo.

No Mac, o QuickTime Player exporta em 1080p, 720p ou 480p pelo menu Arquivo > Exportar Como, sempre em .mov, nunca em MP4 ([manual da Apple](https://support.apple.com/pt-br/guide/quicktime-player/qtp20e395859/mac)). Você não escolhe o tamanho em megabytes, então confira o arquivo depois.

## Quando é melhor enviar um link?

Na linha de cinco minutos da tabela, a compressão deixa de ajudar: 270 kbps são cerca de um quarto do que o YouTube sugere para 360p. Quando a taxa cai tanto, um link serve melhor que um anexo.

- O **Mail Drop** envia arquivos de até 5 GB como um link de download que vence em 30 dias. Funciona no app Mail do iPhone, do iPad e do Mac e em iCloud.com/mail, e o Mail oferece essa opção quando a mensagem passa do limite do seu provedor.
- O **Gmail** troca sozinho um anexo acima de 25 MB por um link do Google Drive.
- O **Outlook** orienta a compactar o arquivo ou compartilhá-lo por um serviço de nuvem.

Com o link, quem recebe baixa o original com toda a qualidade, e uma cópia fica num servidor enquanto o link existir.

## Como comprimir vídeo para e-mail no MediaKit?

O [MediaKit](/pt-br/apps/mediakit/) é nosso app e faz a conta acima no próprio iPhone, iPad ou Mac, sem enviar o vídeo a um servidor. “Comprimir vídeo” é uma das cinco ferramentas que continuam grátis depois dos 3 primeiros dias, um arquivo por vez.

1. **Abra o vídeo.** No Mac, arraste-o para a janela. No iPhone ou iPad, adicione-o pelo app Fotos ou Arquivos, ou envie-o pelo menu de compartilhamento de outro app.
2. **Escolha “Comprimir vídeo”** e, em **Modo**, **Tamanho alvo**.
3. **Digite o alvo** da tabela dos três quartos, por exemplo 18, com a unidade em MB. O MediaKit conta 1 MB como 1.000.000 de bytes.
4. **Abra Avançado.** Defina **Resolução máx.** com base na tabela de taxas, deixe o **Codec** em H.264 para e-mail e escolha **64 kbps (voz)** em **Taxa de bits do áudio** se o vídeo for quase só fala.
5. **Toque em Executar e confira o tamanho** do resultado antes de anexar.

No modo Tamanho alvo, o MediaKit faz os passos 1 a 4 da conta sozinho: divide o alvo pela duração, tira a taxa de bits de áudio escolhida, reserva 3%, codifica e mede o arquivo gerado; se errou, codifica de novo com a taxa corrigida. O resultado nunca passa do alvo: se não couber, ele para com um erro. Um vídeo em 4K ou 1440p começa com a resolução máxima em 1080p; para um alvo pequeno, escolha uma menor. O MediaKit não abre nem grava WebM.

Para o caso do WhatsApp, veja como [comprimir um vídeo para o WhatsApp](/pt-br/journal/comprimir-video-para-whatsapp/); se o problema for o formato, há o guia de [converter MOV para MP4](/pt-br/journal/converter-mov-para-mp4/). Quem já usa o HandBrake encontra as diferenças no [comparativo com o HandBrake](/pt-br/alternatives/handbrake/), e o [comparativo com o Compress Videos & Resize Video](/pt-br/alternatives/compress-videos-resize-video/) faz o mesmo para o iPhone.
