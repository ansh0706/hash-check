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

    Conferir se um arquivo baixado veio íntegro: ao baixar uma ISO de sistema, um arquivo .zip ou um instalador, você gera o sha256 do arquivo no seu computador e compara com o código que o site divulgou. Se mudar um único caractere ou bit, o hash muda na hora — indicando download incompleto, corrompido ou adulterado.

    Comparar dois arquivos sem abrir ou ler tudo na mão: se você tem dois arquivos parecidos ou cópias em pastas diferentes, calcular o hash mostra rápido se o conteúdo interno é idêntico ou se houve alguma alteração.

    Criar uma "impressão digital" de arquivos ou backups: você pode gerar uma lista de hashes de arquivos importantes hoje e guardar esse registro. Depois de um tempo, ou após copiar para outro disco, você calcula de novo para saber se algum arquivo mudou sem você perceber.

    Apoio a outros scripts seus: um script de automação, limpeza ou backup pode rodar esse verificador para conferir se um arquivo está intacto antes de mover, compactar ou substituir algo.

    Na prática, é uma ferramenta simples de conferência de integridade — ela não modifica o arquivo original, apenas lê o conteúdo e entrega um código único que prova se aquele arquivo continua exatamente igual.
