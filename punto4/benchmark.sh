#!/bin/bash

echo "Compilando programa en C..."
clang -O2 euclides.c -o euclides_c

echo "Compilando programa en Haskell..."
ghc -O2 Euclides.hs -o euclides_hs

echo ""
echo "===== CASO 1 ====="
echo "C:"
time ./euclides_c 987654321 123456789
echo "Haskell:"
time ./euclides_hs 987654321 123456789

echo ""
echo "===== CASO 2 ====="
echo "C:"
time ./euclides_c 1234567891011 987654321011
echo "Haskell:"
time ./euclides_hs 1234567891011 987654321011

echo ""
echo "===== CASO 3 ====="
echo "C:"
time ./euclides_c 999999937 99991
echo "Haskell:"
time ./euclides_hs 999999937 99991
