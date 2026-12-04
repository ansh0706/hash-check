# hash-check

Ferramenta de linha de comando em Python para calcular e verificar hashes de um ou mais arquivos usando os algoritmos suportados pelo `hashlib`, com opção de exportar os resultados para arquivo.

Funciona em Linux, macOS e Windows.

## Instalação

Não requer dependências externas — utiliza apenas módulos nativos do Python (`argparse`, `hashlib`, `os`, `sys`)

Execute o script diretamente:

```bash
python3 hash_check.py -a sha256 -f arquivo.iso

```

## Uso

Calcular o hash SHA-256 de um arquivo:

```bash
python3 hash_check.py -a sha256 -f imagem.iso

```

Calcular o hash de vários arquivos em blocos de 64 KB, exibir em maiúsculas e salvar em `.sha256`:

```bash
python3 hash_check.py -a sha256 -f arq1.zip arq2.zip -u -g hashes.sha256

```

## Opções

* `-a, --algorithm`: algoritmo suportado pelo `hashlib` (obrigatório)
* `-f, --files`: um ou mais arquivos para calcular o hash, lidos em blocos de 64 KB (obrigatório)
* `-u, --upper`: exibe o hash em letras maiúsculas
* `-g, --generate`: salva os resultados no arquivo indicado
* `-v, --version`: exibe a versão do programa e encerra

### Para que você vai usar na prática

Serve para conferir integridade de arquivos sem alterar o original. Ele apenas lê o conteúdo e gera um código único para provar se o arquivo continua igual.

Você usa para conferir downloads como ISOs, .zip ou instaladores comparando o hash com o valor oficial. Se mudar um bit, o hash muda e mostra que o arquivo veio incompleto, corrompido ou alterado.

Também serve para comparar arquivos ou cópias em outras pastas sem ler tudo na mão, criar uma lista de hashes de referência para checar backups depois de um tempo ou após copiar para outro disco, e validar arquivos dentro de outros scripts antes de mover, compactar ou substituir.
