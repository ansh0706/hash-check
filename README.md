# hash-check

Ferramenta de linha de comando em Python para calcular e verificar hashes de um ou mais arquivos com os algoritmos suportados pelo `hashlib`, com opção de exportar os resultados para arquivo.

Funciona em Linux, macOS e Windows.

## Instalação

Não requer dependências externas — usa apenas módulos nativos do Python (`argparse`, `hashlib`, `os`, `sys`).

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

* `-a, --algorithm` — Algoritmo de hash suportado pelo `hashlib` (obrigatório)
* `-f, --files` — Um ou mais arquivos para calcular o hash, lidos em blocos de 64 KB (obrigatório)
* `-u, --upper` — Exibe o hash em letras maiúsculas
* `-g, --generate` — Salva os resultados no arquivo indicado
* `-v, --version` — Exibe a versão do programa e encerra

## Para que você vai usar na prática

Serve para conferir a integridade de arquivos sem alterar o original. Apenas lê o conteúdo e entrega um código único que prova se o arquivo continua igual.

Você usa para conferir downloads, como ISOs, `.zip` ou instaladores, comparando o hash com o código divulgado. Se mudar um único bit, o hash muda e mostra que o arquivo veio incompleto, corrompido ou adulterado.

Também serve para comparar dois arquivos ou cópias em pastas diferentes sem ler tudo na mão, criar uma lista de hashes de referência para checar backups depois ou após copiar para outro disco, e apoiar outros scripts para validar arquivos antes de mover, compactar ou substituir.
