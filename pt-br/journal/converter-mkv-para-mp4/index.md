---
lang: pt-br
layout: journal
slug: converter-mkv-para-mp4
permalink: /pt-br/journal/converter-mkv-para-mp4/
local_only: true
last_updated: 2026-12-23
date: 2026-12-23
title: "Como converter MKV para MP4 sem perder qualidade (e quando é preciso recodificar)"
seo:
  title: "Converter MKV para MP4 sem perder qualidade, grátis"
  description: "Como converter MKV para MP4 sem perder qualidade: o remux copia vídeo e áudio quando os codecs combinam. Veja no VLC, de graça, e no iPhone e no Mac."
  keywords:
    - "converter mkv para mp4"
    - "converter mkv para mp4 sem perder qualidade"
    - "converter mkv para mp4 arquivo grande"
    - "converter mkv para mp4 online grátis"
    - "converter mkv para mp4 gratis"
    - "converter mkv para mp4 online"
    - "converter mkv para mp4 sem limite"
lede: "O MKV é só a embalagem do vídeo, então passar para MP4 muitas vezes é trocar de embalagem sem mexer na imagem. Quando os codecs de dentro não cabem no MP4, é preciso recodificar, e aí pode haver perda."
quick_answer: "Para converter MKV para MP4 sem perder qualidade, faça um remux: o vídeo e o áudio são copiados para o MP4 sem recodificação, desde que os codecs sejam compatíveis. De graça, no computador, o VLC faz isso quando você marca no perfil as opções que mantêm as trilhas originais de vídeo e de áudio. O HandBrake também é gratuito, mas sempre recodifica o vídeo. No iPhone, no iPad e no Mac, o MediaKit faz o remux e descarta, com aviso, áudio DTS, E-AC-3 ou MP3."
excerpt: "Converter MKV para MP4: o que é remux, quando há perda de qualidade e o que fazem o VLC, o FFmpeg, o HandBrake, os conversores online e o MediaKit."
faq:
  - q: "Como converter MKV para MP4 sem perder qualidade?"
    a: "Faça um remux, que copia o vídeo e o áudio para um contêiner novo sem codificar de novo. Isso funciona quando os codecs são compatíveis com o MP4. No VLC, edite o perfil e marque “Manter a trilha de vídeo original” e “Manter a trilha original de áudio”. No MediaKit, a opção se chama “Manter o original (remux)”; áudio DTS, E-AC-3 ou MP3 é descartado, com um aviso."
  - q: "Como converter MKV para MP4 de graça?"
    a: "O VLC, o FFmpeg e o HandBrake são gratuitos no computador; os dois primeiros podem copiar o vídeo sem recodificar, e o HandBrake sempre recodifica. No MediaKit, “Converter”, que faz o remux, é grátis só nos 3 primeiros dias. “Comprimir vídeo” continua grátis depois disso e gera um MP4 a partir do MKV, mas recodifica."
  - q: "Dá para converter um arquivo MKV grande online?"
    a: "O conversor online precisa receber o arquivo inteiro num servidor antes de começar; confira na página do serviço o limite de tamanho. Para um arquivo grande, um remux no próprio computador ou aparelho evita o envio e é bem mais rápido que recodificar."
  - q: "Por que meu MKV não abre no iPhone ou no Mac?"
    a: "Apps da Apple como Fotos e QuickTime Player abrem muitos formatos, mas os mais antigos ou especializados podem não funcionar. A Apple cita o .mkv entre as extensões para as quais vale procurar outro app compatível. O VLC, gratuito, reproduz MKV."
  - q: "O QuickTime converte MKV para MP4?"
    a: "Não. Segundo o manual da Apple, o QuickTime Player exporta filmes em .mov e não como vídeos MP4."
mentioned_apps:
  - mediakit
read_time: "5 min de leitura"
---

Dá para converter MKV para MP4 sem perder qualidade quando os codecs de dentro do arquivo são aceitos pelo MP4. Nesse caso, o programa só copia o vídeo e o áudio para o novo contêiner, uma operação chamada remux. No computador, o VLC faz isso de graça. Quando os codecs não são compatíveis, é preciso recodificar, e a imagem pode perder um pouco.

## O que é um arquivo MKV?

O projeto Matroska, que mantém o formato, explica que ele [não é um formato de compressão de vídeo ou de áudio](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (em inglês). É um contêiner, como o MP4, capaz de guardar várias faixas de vídeo, áudio e legendas num só arquivo. Por isso, um MKV e um MP4 podem ter exatamente a mesma imagem e o mesmo som em embalagens diferentes.

## Por que o MKV não abre no iPhone ou no Mac?

Segundo a [Apple](https://support.apple.com/pt-br/102644), apps como Fotos, iMovie, Safari, Keynote e QuickTime Player funcionam com muitos formatos, mas os mais antigos ou especializados podem não funcionar. A página sugere procurar outro app compatível pela extensão, como .avi, .wmv ou .mkv. No Mac, para confirmar o formato, selecione o arquivo no Finder e pressione Command + I; o tipo pode aparecer como “Matroska Video File”.

## Remux ou recodificação: qual é a diferença?

A documentação do VLC define o [remux](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (em inglês) como levar as faixas já codificadas para outro contêiner. Ele é muito mais rápido que a recodificação, porque não há nada para codificar, e o tamanho do arquivo quase não muda. A condição é que os codecs originais sejam compatíveis com o contêiner novo.

A recodificação gera uma compressão nova. Serve quando o remux não é possível ou quando você quer um arquivo menor, mas pode custar qualidade.

## Como converter MKV para MP4 com o VLC?

O [VLC](https://www.videolan.org/vlc/index.pt_BR.html) é gratuito e de código aberto. Os passos abaixo seguem a [documentação do VLC 3.0](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (em inglês), com os nomes da [tradução brasileira do programa](https://github.com/videolan/vlc/blob/3.0.x/po/pt_BR.po):

1. Abra Mídia > “Converter / Salvar...”.
2. Clique em “Adicionar...” e escolha o MKV.
3. Em Perfil, escolha um perfil de MP4 e abra “Editar o perfil selecionado”.
4. Para não recodificar, marque “Manter a trilha de vídeo original” e “Manter a trilha original de áudio”.
5. Em “Arquivo destino”, indique o nome, com .mp4 no final, e o local. Clique em Iniciar.

No Mac, o comando se chama “Converter / Criar Transmissão...” e a janela é outra, mas as duas opções do passo 4 têm o mesmo nome.

Sem elas, o VLC recodifica com os codecs do perfil, o que pode ser bem mais lento. Assista ao MP4 antes de apagar o original: o [wiki da VideoLAN](https://wiki.videolan.org/Transcode/){: hreflang="en"} (em inglês), que avisa estar desatualizado, diz que uma combinação incompatível de codec e contêiner pode falhar sem mostrar erro.

## E o FFmpeg?

Quem se vira bem com o Terminal resolve com um comando do FFmpeg, programa de código aberto para Mac, Windows e Linux:

`ffmpeg -i entrada.mkv -c copy saida.mp4`

A [documentação do FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (em inglês) diz que essa cópia é muito rápida e não perde qualidade, mas pode não funcionar em alguns casos. Sem outras instruções, o comando leva uma faixa de vídeo e a faixa de áudio com mais canais; as legendas ficam de fora do MP4.

## E o HandBrake?

O [HandBrake](https://handbrake.fr/docs/en/latest/introduction/about.html){: hreflang="en"} (em inglês) é gratuito, de código aberto e roda no Mac, no Windows e no Linux. Ele [abre MKV](https://handbrake.fr/docs/en/latest/technical/source-formats.html){: hreflang="en"} (em inglês) e cria arquivos MP4, MKV ou WebM, mas sempre converte o vídeo, sem opção de copiá-lo. É uma boa escolha para reduzir o tamanho, não para manter a imagem intacta. As diferenças para o nosso app estão no [comparativo com o HandBrake](/pt-br/alternatives/handbrake/).

## Como saber os codecs do meu MKV?

Reproduza o arquivo no VLC e abra Ferramentas > “Informações sobre o Codificador”: ali aparecem o codec do vídeo e o do áudio. Essa informação ajuda a escolher o programa: se o áudio for DTS, E-AC-3 ou MP3, por exemplo, o MediaKit descarta a faixa, e vale usar outro caminho.

## Como converter MKV para MP4 no iPhone, no iPad e no Mac com o MediaKit?

O [MediaKit](/pt-br/apps/mediakit/) é nosso app, e o arquivo não sai do aparelho. Ele abre MKV direto, porque desempacota o arquivo por conta própria.

1. Abra o MKV. No Mac, use “Abrir com” no Finder ou arraste o arquivo para a janela; no iPhone ou iPad, escolha-o no app Arquivos.
2. Escolha a ferramenta “Converter”.
3. Em **Contêiner**, deixe mp4.
4. Em **Codec**, mantenha “Manter o original (remux)”.
5. Toque em Executar.

As outras opções de Codec, como H.264 e HEVC, recodificam. Áudio DTS, E-AC-3 ou MP3 dentro do MKV é descartado, com um aviso. Se a única faixa de áudio for de um desses formatos, o MP4 sai sem som. Guarde o MKV até conferir o áudio e as legendas no arquivo novo.

“Converter” é grátis nos 3 primeiros dias, um arquivo por vez; depois faz parte do Pro, por {P_MONTHLY@mediakit}/mês, {P_YEARLY@mediakit}/ano ou {P_LIFETIME@mediakit} em pagamento único, preços da App Store do Brasil. “Comprimir vídeo” continua grátis, mas recodifica. Para comprimir até um tamanho certo, veja como [comprimir vídeo para e-mail](/pt-br/journal/compress-a-video-for-email/).

## Conversor online grátis vale a pena?

Um conversor online recebe o arquivo no servidor dele, converte e devolve. Com um MKV grande, você precisa enviar tudo antes de começar, dentro do limite de tamanho do serviço, e o conteúdo sai do seu aparelho. Para vídeos pessoais ou grandes, um remux local evita o envio. O [comparativo com o CloudConvert](/pt-br/alternatives/cloudconvert/) mostra essa diferença em detalhe.

## Qual método escolher?

| O que você precisa | Caminho |
|---|---|
| Só assistir | VLC, sem converter nada |
| MP4 sem perda no computador, de graça | VLC, mantendo as trilhas originais, ou FFmpeg |
| MP4 sem perda no iPhone, iPad ou Mac | MediaKit, “Converter” com “Manter o original (remux)” |
| Arquivo menor no computador, de graça | HandBrake |
| Arquivo menor no iPhone ou iPad | MediaKit, “Comprimir vídeo” |

Se o seu arquivo é um .mov do iPhone, o caminho é outro: veja como [converter MOV para MP4](/pt-br/journal/converter-mov-para-mp4/).

## Fontes

Consultadas em 23 de dezembro de 2026:

- Matroska: [What is Matroska?](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (em inglês)
- Apple: [arquivo de mídia que não abre](https://support.apple.com/pt-br/102644) e [exportar no QuickTime Player](https://support.apple.com/pt-br/guide/quicktime-player/qtp20e395859/mac)
- VideoLAN: [site do VLC](https://www.videolan.org/vlc/index.pt_BR.html), [remux](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (em inglês), [conversão no VLC 3.0](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (em inglês), [wiki sobre transcodificação](https://wiki.videolan.org/Transcode/){: hreflang="en"} (em inglês) e [tradução brasileira da interface](https://github.com/videolan/vlc/blob/3.0.x/po/pt_BR.po)
- FFmpeg: [documentação do comando ffmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (em inglês)
- HandBrake: [sobre o programa](https://handbrake.fr/docs/en/latest/introduction/about.html){: hreflang="en"} (em inglês) e [formatos de entrada](https://handbrake.fr/docs/en/latest/technical/source-formats.html){: hreflang="en"} (em inglês)
