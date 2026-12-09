# BEMTMods

Catálogo de Mods para o BEMT.

## Publicar um Mod

1. No editor do BEMT, escolha **Exportar → GitHub**.
2. Abra [Publicar Mod](https://github.com/KyrionMT/BEMTMods/issues/new?template=public-mod.yml), complete o título, arraste o único ZIP exportado para **Pacote do Mod** e clique em **Create**.
3. Abra **Mods → Browse** no BEMT e atualize o catálogo. O BEMT lê a descrição, a capa e as outras informações do pacote e mostra a conta que fez o envio.

Qualquer pessoa com uma conta no GitHub pode usar esse formulário. Os Mods válidos ficam disponíveis para baixar assim que o catálogo é atualizado. Para postar uma nova versão, envie o novo ZIP pelo mesmo formulário e mantenha as publicações das versões anteriores abertas enquanto quiser oferecê-las.

O GitHub aceita [anexos ZIP de até 25 MB](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Para leitura automática, cada ZIP do pacote público pode ocupar até 128 MiB depois de extraído. O BEMT também continua lendo as Releases já publicadas.

## Registrar uma revisão de código

1. Baixe o ZIP exato publicado e examine o código e os arquivos que ele instala.
2. No PowerShell, rode `Get-FileHash -Algorithm SHA256 -LiteralPath 'C:\caminho\do\Mod.zip'`.
3. No [catalog.json](catalog.json), adicione os 64 caracteres do hash em minúsculas à lista `reviewedPackages`. Preserve os valores que já existirem.

O BEMT exibe **Código revisado** para o ZIP registrado e **Código não revisado** para os demais. Ambos podem ser baixados. Uma nova versão tem seu próprio hash. Para retirar um selo, remova o hash da lista.

O registro de revisão deve ser editado pelos mantenedores responsáveis por conferir os pacotes.
