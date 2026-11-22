BossParticlePoolAddress: equ $06000000
BossCacheFirstBaseAddress: equ $06000004
BossCacheFirstBytesAddress: equ $06000008
BossCacheCapacityAddress: equ $0600000C
BossCacheCountAddress: equ $06000010
BossCacheEndAddress: equ $06000014
BossCacheFirstEndAddress: equ $06000018
EggDecodePoseAddress: equ $0600001C
EggBucketsReadyAddress: equ $06000020
 org 0
EggBankInit:
KReturn: rts
 nop
EggBankOffset: dc.l 0
 include "32x/boss-dissolve-pipeline.asm"
