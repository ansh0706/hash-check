#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import hashlib
import os
import sys

# Nome e versão do programa
#==========================
nome_prog = "hash_check"
ver = "1.0"

# Tamanho do bloco para leitura de arquivos
#==========================================
tam_bloco = 65536

# Calcula o hash de um arquivo no algoritmo escolhido
#====================================================
def calc_hash(arq, algo_nome, maiusc):
	if not os.path.isfile(arq):
		print(f"[{nome_prog}] Erro: arquivo '{arq}' não encontrado.")
		return None

	try:
		h = hashlib.new(algo_nome)
		with open(arq, "rb") as f:
			while True:
				bloco = f.read(tam_bloco)
				if not bloco:
					break
				h.update(bloco)

		res = h.hexdigest()
		return res.upper() if maiusc else res
	except Exception as e:
		print(f"[{nome_prog}] Erro ao ler '{arq}': {e}")
		return None

# Salva a linha de hash e nome do arquivo no destino
#===================================================
def salvar_hash(arq_saida, hash_val, arq_alvo):
	try:
		with open(arq_saida, "a", encoding="utf-8") as f:
			f.write(f"{hash_val}  {arq_alvo}\n")
	except Exception as e:
		print(f"[{nome_prog}] Erro ao salvar em '{arq_saida}': {e}")


# Fluxo principal via linha de comando
#=====================================
def main():
	if ("-v" in sys.argv or "--version" in sys.argv) and len(sys.argv) <= 2:
		print(f"{nome_prog} v{ver}")
		sys.exit(0)

	algos = sorted(hashlib.algorithms_guaranteed)

	parser = argparse.ArgumentParser(prog=nome_prog)
	parser.add_argument("-v", "--version", action="store_true", help="Mostra a versão e sai")
	parser.add_argument("-a", "--algorithm", required=True, choices=algos, help="Algoritmo de hash")
	parser.add_argument("-f", "--files", required=True, nargs="+", help="Arquivos para verificar")
	parser.add_argument("-u", "--upper", action="store_true", help="Exibe o hash em maiúsculas")
	parser.add_argument("-g", "--generate", metavar="ARQ", help="Salva os hashes em um arquivo")

	args = parser.parse_args()
	algo = args.algorithm.lower()

	for arq in args.files:
		print(f"Verificando {arq}...", end="\r")
		res = calc_hash(arq, algo, args.upper)
		if res is not None:
			print(f"{res}  {arq}")
			if args.generate:
				salvar_hash(args.generate, res, arq)

# Inicializando Programa
# ======================
if __name__ == "__main__":
	main()
