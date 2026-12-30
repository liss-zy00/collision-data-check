#!/bin/bash
# Fetch every LAMDA data file into dados/dat
B=https://home.strw.leidenuniv.nl/~moldata; mkdir -p dados/pag dados/dat
curl -sL "$B/" -o dados/lamda.html
grep -oE 'href="[A-Z][^"/:]*\.html"' dados/lamda.html | cut -d'"' -f2 | sort -u | xargs -P 6 -I{} curl -sL -o "dados/pag/{}" "$B/{}"
cat dados/pag/*.html | grep -oE 'datafiles/[^"]*\.dat' | sort -u | xargs -P 6 -I{} sh -c 'curl -sL -o "dados/dat/$(basename {})" "'$B'/{}"'
