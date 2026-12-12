# BEMTMods

Catálogo de Mods para o BEMT.

## Publicar um Mod

1. No editor do BEMT, escolha **Exportar → GitHub**.
2. Abra [Publicar Mod](https://github.com/KyrionMT/BEMTMods/issues/new?template=public-mod.yml), complete o título, arraste o único ZIP exportado para **Pacote do Mod** e clique em **Create**.
3. Abra **Mods → Browse** no BEMT e atualize o catálogo. O BEMT lê a descrição, a capa e as outras informações do pacote e mostra a conta que fez o envio.

Qualquer pessoa com uma conta no GitHub pode usar esse formulário. Os Mods válidos ficam disponíveis para baixar assim que o catálogo é atualizado. Para atualizar, abra a Issue original, clique em **Edit** e acrescente o novo ZIP em uma nova linha de **Pacote do Mod**. Não apague os links antigos. Use o mesmo ID do Mod e aumente a versão no editor. Salve a alteração; não precisa criar outra Issue.

Cada versão é espelhada automaticamente em um arquivo próprio de GitHub Releases. O BEMT usa o anexo original para ler a página, e o arquivo da Release para os downloads explícitos. O total exibido pelo BEMT soma as contagens disponíveis de todas as versões. Os anexos antigos que ainda não foram espelhados não têm contagem pública recuperável; até a sincronização terminar, o total pode aparecer como parcial. Não apague ou substitua os arquivos das Releases para preservar os contadores.

A automação roda ao editar, abrir ou reabrir uma Issue, além de uma sincronização periódica. Aguarde a conclusão em [Actions](https://github.com/KyrionMT/BEMTMods/actions) e atualize o catálogo no programa.

O GitHub aceita [anexos ZIP de até 25 MB](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Para leitura automática, cada ZIP do pacote público pode ocupar até 128 MiB depois de extraído. O BEMT também continua lendo as Releases já publicadas.

## Registrar uma revisão de código

1. Baixe o ZIP exato publicado e examine o código e os arquivos que ele instala.
2. No PowerShell, rode `Get-FileHash -Algorithm SHA256 -LiteralPath 'C:\caminho\do\Mod.zip'`.
3. No [catalog.json](catalog.json), adicione os 64 caracteres do hash em minúsculas à lista `reviewedPackages`. Preserve os valores que já existirem.

O BEMT exibe **Código revisado** para o ZIP registrado e **Código não revisado** para os demais. Ambos podem ser baixados. Uma nova versão tem seu próprio hash. Para retirar um selo, remova o hash da lista.

O registro de revisão deve ser editado pelos mantenedores responsáveis por conferir os pacotes.
