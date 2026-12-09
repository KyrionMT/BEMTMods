# BEMTMods

Catálogo de Mods para o BEMT.

## Publicar um Mod

1. No editor do BEMT, escolha **Exportar → GitHub**.
2. Crie uma [Release pública no BEMTMods](https://github.com/KyrionMT/BEMTMods/releases/new) e anexe somente o ZIP exportado. Deixe a opção de pré-lançamento desmarcada.
3. Abra **Mods → Browse** no BEMT. O programa lê a página do Mod dentro do ZIP e mostra qual conta do GitHub anexou o arquivo.

Qualquer pessoa pode baixar um Mod publicado. Para criar uma Release neste repositório, a conta precisa ter permissão de publicação.

## Registrar uma revisão de código

1. Confira os arquivos e o código do ZIP exato publicado na Release.
2. Na seção **Assets**, copie o SHA-256 que aparece ao lado do ZIP.
3. No [`catalog.json`](catalog.json), adicione os 64 caracteres do código, sem `sha256:`, à lista `reviewedPackages` e salve a alteração.

O BEMT exibe **Código revisado** apenas para o ZIP cujo código está na lista. Os demais aparecem como **Código não revisado** e continuam disponíveis para baixar. Quando o ZIP muda, ele precisa de uma nova revisão. Para retirar um selo, remova o código da lista.

O registro de revisão deve ser editado pelos mantenedores responsáveis por conferir os pacotes.
