# BEMTMods

Catálogo comunitário de Mods para o BEMT.

## Publicar um Mod

1. Exporte seu pacote no editor do BEMT e anexe o ZIP ou .bemtmod a uma Release pública no seu GitHub.
2. Calcule o SHA-256 do arquivo com `(Get-FileHash -LiteralPath ".\meu-mod.zip" -Algorithm SHA256).Hash`.
3. Abra [Enviar um Mod](https://github.com/KyrionMT/BEMTMods/issues/new?template=mod-submission.yml), cole o link direto para o arquivo da Release e preencha o SHA-256 e os demais campos.
4. A postagem entra no catálogo comunitário do BEMT como **Mod não verificado**. O download fica disponível assim que a postagem e o arquivo estiverem públicos.

Use uma postagem e um arquivo de Release para cada nova versão. O BEMT confere o SHA-256 antes de salvar o download. Para instalar o arquivo baixado, use **Instalar ZIP** no BEMT e selecione o pacote.

## Marcar o código como revisado

1. Baixe o pacote da postagem. Examine o código, as dependências e os arquivos incluídos, procurando comportamentos perigosos, e calcule o SHA-256 do arquivo exato que você revisou.
2. Na branch `main` deste repositório, edite [verified-mods.json](verified-mods.json). Use o número da postagem como chave e o SHA-256 em minúsculas como valor. Para a postagem 123, por exemplo, adicione a chave `"123"` com o hash que você calculou.
3. Ao atualizar o catálogo, o BEMT mostra **Mod verificado** quando o hash da postagem corresponde ao registro mantido neste repositório. Para retirar o selo, exclua a entrada. Um pacote com hash diferente precisa de uma nova revisão.

O selo registra a revisão daquele arquivo. O BEMT mantém a confirmação de confiança antes de executar código comunitário.

[Ver Releases anteriores](https://github.com/KyrionMT/BEMTMods/releases)
