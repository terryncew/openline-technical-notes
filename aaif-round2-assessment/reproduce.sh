#!/bin/sh
set -eu
cd "$(dirname "$0")"
[ -f bitgrit-aaif-round2-evidence.tar.gz ] || curl -fLsS https://aaif-direct.bitgrit.net/round2/bitgrit-aaif-round2-evidence.tar.gz -o bitgrit-aaif-round2-evidence.tar.gz
[ -f MANIFEST.sha256 ] || curl -fLsS https://aaif-direct.bitgrit.net/round2/MANIFEST.sha256 -o MANIFEST.sha256
printf '%s  %s\n' '5e3eefeb5aec8748511c83d9098236992e5bb7b176aa6ac04b3902df7c82bb89' 'bitgrit-aaif-round2-evidence.tar.gz' 'd51735f423650d0a9d22270e611b7e57d5645e90a6214bf325eca680801bd94c' 'MANIFEST.sha256' | sha256sum -c -
if [ ! -d bureau-src ]; then
 git clone https://github.com/terryncew/openline-bureau.git bureau-src
 git -C bureau-src checkout --detach 378aa99687cf98018f6042a715a0e19a19ad097c
fi
[ "$(git -C bureau-src rev-parse HEAD)" = '378aa99687cf98018f6042a715a0e19a19ad097c' ]
printf '%s  %s\n' 'be2e687a3d5a1f28d4003c7828e25eb7db5b0c3ef0910a1c89efedf519561de9' 'bureau-src/bureau/conformance.py' | sha256sum -c -
mkdir -p round2
tar -xzf bitgrit-aaif-round2-evidence.tar.gz -C round2 --no-same-owner
python3 -B qualify.py > result-normal.json
python3 -B -O qualify.py > result-opt.json
cmp result-normal.json result-opt.json
python3 -B independent_reader.py > direct-normal.json
python3 -B -O independent_reader.py > direct-opt.json
cmp direct-normal.json direct-opt.json
printf '%s  %s\n' 'b7516f021e9847737fd4ae87986175941f61eece8803505fdf48ceac31b87c23' 'result-normal.json' 'd2c8ff7835cd765fdc98eae3672e37ac6910f48655735196a881b65f4538c083' 'direct-normal.json' | sha256sum -c -
printf 'PASS: 11 bounded case assessments, dual-mode parity, direct reader agreement\n'
