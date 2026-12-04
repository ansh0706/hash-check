# hash-check

Ferramenta de linha de comando em Python para calcular e verificar hashes de um ou mais arquivos usando os algoritmos suportados pelo `hashlib`, com opção de exportar os resultados para arquivo.

Funciona em Linux, macOS e Windows.

## Instalação

Não requer dependências externas — utiliza apenas módulos nativos do Python (`argparse`, `hashlib`, `os`, `sys`)

Execute o script diretamente:

```bash
python3 hash_check.py -a sha256 -f arquivo.iso

```

## Recursos

* Cálculo de hash em blocos (`64 KB`), adequado para arquivos grandes sem estourar a memória
* Suporte a múltiplos arquivos em uma única execução (`-f` / `--files`)
* Compatibilidade com os algoritmos garantidos do `hashlib` (`-a` / `--algorithm`)
* Exibição do hash em letras maiúsculas (`-u` / `--upper`)
* Exportação dos hashes gerados para arquivo de saída (`-g` / `--generate`)



## Uso

Calcular o hash SHA-256 de um arquivo:

```bash
python3 hash_check.py -a sha256 -f imagem.iso

```

Verificar vários arquivos em maiúsculas e salvar a lista em um arquivo `.sha256`:

```bash
python3 hash_check.py -a sha256 -f arq1.zip arq2.zip -u -g hashes.sha256

```

### Opções

* `-a, --algorithm` — Algoritmo de hash suportado pelo `hashlib` (obrigatório)
* `-f, --files` — Um ou mais arquivos para calcular o hash (obrigatório)
* `-u, --upper` — Exibe o hash em letras maiúsculas
* `-g, --generate` — Salva os resultados no arquivo indicado
* `-v, --version` — Exibe a versão do programa e sai

### Para que você vai usar na prática

Serve para conferir integridade de arquivos sem alterar o original. Ele apenas lê o conteúdo e gera um código único para provar se o arquivo continua igual.

Você usa para conferir downloads como ISOs, .zip ou instaladores comparando o hash com o valor oficial. Se mudar um bit, o hash muda e mostra que o arquivo veio incompleto, corrompido ou alterado.

Também serve para comparar arquivos ou cópias em outras pastas sem ler tudo na mão, criar uma lista de hashes de referência para checar backups depois de um tempo ou após copiar para outro disco, e validar arquivos dentro de outros scripts antes de mover, compactar ou substituir.
