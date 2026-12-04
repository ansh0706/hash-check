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
