; Generated from the original Sonic 2 Supersonic.bin.
SuperMusic_Header:
 smpsHeaderStartSong 2
 smpsHeaderVoice SuperMusic_Voices
 smpsHeaderChan 6,3
 smpsHeaderTempo $01,$FA
 smpsHeaderDAC SuperMusic_024B,$00,$00
 smpsHeaderFM SuperMusic_0030,$F4,$13
 smpsHeaderFM SuperMusic_0148,$F4,$0A
 smpsHeaderFM SuperMusic_0091,$F4,$13
 smpsHeaderFM SuperMusic_00E0,$F4,$13
 smpsHeaderFM SuperMusic_01A7,$F4,$13
 smpsHeaderPSG SuperMusic_0209,$D0,$01,$00,$30
 smpsHeaderPSG SuperMusic_0249,$D0,$03,$00,$00
 smpsHeaderPSG SuperMusic_024A,$00,$03,$00,$2B
SuperMusic_0030:
 dc.b $80
SuperMusic_0031:
 dc.b $60
SuperMusic_0032:
 dc.b $80
SuperMusic_0033:
 smpsFMvoice $00
SuperMusic_0035:
 smpsCall SuperMusic_005B
SuperMusic_0038:
 smpsLoop $00,$02,SuperMusic_0035
SuperMusic_003D:
 smpsCall SuperMusic_0079
SuperMusic_0040:
 dc.b $80
SuperMusic_0041:
 dc.b $CE
SuperMusic_0042:
 dc.b $80
SuperMusic_0043:
 dc.b $CD
SuperMusic_0044:
 dc.b $80
SuperMusic_0045:
 dc.b $CE
SuperMusic_0046:
 dc.b $D0
SuperMusic_0047:
 dc.b $12
SuperMusic_0048:
 smpsCall SuperMusic_0079
SuperMusic_004B:
 dc.b $80
SuperMusic_004C:
 dc.b $CE
SuperMusic_004D:
 dc.b $0C
SuperMusic_004E:
 dc.b $80
SuperMusic_004F:
 dc.b $24
SuperMusic_0050:
 smpsLoop $00,$02,SuperMusic_003D
SuperMusic_0055:
 smpsCall SuperMusic_0082
SuperMusic_0058:
 smpsJump SuperMusic_0030
SuperMusic_005B:
 dc.b $80
SuperMusic_005C:
 dc.b $0C
SuperMusic_005D:
 dc.b $C8
SuperMusic_005E:
 dc.b $16
SuperMusic_005F:
 dc.b $80
SuperMusic_0060:
 dc.b $02
SuperMusic_0061:
 dc.b $C8
SuperMusic_0062:
 dc.b $06
SuperMusic_0063:
 dc.b $80
SuperMusic_0064:
 dc.b $C9
SuperMusic_0065:
 dc.b $12
SuperMusic_0066:
 dc.b $CB
SuperMusic_0067:
 dc.b $CD
SuperMusic_0068:
 dc.b $0C
SuperMusic_0069:
 dc.b $CB
SuperMusic_006A:
 dc.b $06
SuperMusic_006B:
 dc.b $80
SuperMusic_006C:
 dc.b $CB
SuperMusic_006D:
 dc.b $80
SuperMusic_006E:
 dc.b $CB
SuperMusic_006F:
 dc.b $80
SuperMusic_0070:
 dc.b $C8
SuperMusic_0071:
 dc.b $80
SuperMusic_0072:
 dc.b $C9
SuperMusic_0073:
 dc.b $12
SuperMusic_0074:
 dc.b $C6
SuperMusic_0075:
 dc.b $18
SuperMusic_0076:
 dc.b $80
SuperMusic_0077:
 dc.b $06
SuperMusic_0078:
 smpsReturn
SuperMusic_0079:
 dc.b $80
SuperMusic_007A:
 dc.b $09
SuperMusic_007B:
 dc.b $D4
SuperMusic_007C:
 dc.b $0F
SuperMusic_007D:
 dc.b $D0
SuperMusic_007E:
 dc.b $06
SuperMusic_007F:
 dc.b $80
SuperMusic_0080:
 dc.b $CB
SuperMusic_0081:
 smpsReturn
SuperMusic_0082:
 dc.b $C9
SuperMusic_0083:
 dc.b $24
SuperMusic_0084:
 dc.b $C6
SuperMusic_0085:
 dc.b $06
SuperMusic_0086:
 dc.b $C9
SuperMusic_0087:
 dc.b $CD
SuperMusic_0088:
 dc.b $24
SuperMusic_0089:
 dc.b $C9
SuperMusic_008A:
 dc.b $06
SuperMusic_008B:
 dc.b $CD
SuperMusic_008C:
 dc.b $D0
SuperMusic_008D:
 dc.b $3C
SuperMusic_008E:
 dc.b $80
SuperMusic_008F:
 dc.b $24
SuperMusic_0090:
 smpsReturn
SuperMusic_0091:
 smpsFMvoice $00
SuperMusic_0093:
 dc.b $C8
SuperMusic_0094:
 dc.b $12
SuperMusic_0095:
 dc.b $C9
SuperMusic_0096:
 dc.b $CA
SuperMusic_0097:
 dc.b $0C
SuperMusic_0098:
 dc.b $C9
SuperMusic_0099:
 dc.b $12
SuperMusic_009A:
 dc.b $CA
SuperMusic_009B:
 dc.b $CB
SuperMusic_009C:
 dc.b $0C
SuperMusic_009D:
 dc.b $CA
SuperMusic_009E:
 dc.b $12
SuperMusic_009F:
 dc.b $CB
SuperMusic_00A0:
 dc.b $CC
SuperMusic_00A1:
 dc.b $0C
SuperMusic_00A2:
 dc.b $CB
SuperMusic_00A3:
 dc.b $12
SuperMusic_00A4:
 dc.b $CC
SuperMusic_00A5:
 dc.b $CD
SuperMusic_00A6:
 dc.b $0C
SuperMusic_00A7:
 smpsFMvoice $02
SuperMusic_00A9:
 smpsDetune $03
SuperMusic_00AB:
 smpsCall SuperMusic_005B
SuperMusic_00AE:
 smpsLoop $00,$02,SuperMusic_00AB
SuperMusic_00B3:
 smpsFMvoice $00
SuperMusic_00B5:
 smpsDetune $00
SuperMusic_00B7:
 dc.b $C8
SuperMusic_00B8:
 dc.b $0C
SuperMusic_00B9:
 dc.b $80
SuperMusic_00BA:
 dc.b $C8
SuperMusic_00BB:
 dc.b $80
SuperMusic_00BC:
 dc.b $C6
SuperMusic_00BD:
 dc.b $80
SuperMusic_00BE:
 dc.b $C6
SuperMusic_00BF:
 dc.b $80
SuperMusic_00C0:
 dc.b $C8
SuperMusic_00C1:
 dc.b $06
SuperMusic_00C2:
 dc.b $80
SuperMusic_00C3:
 dc.b $C8
SuperMusic_00C4:
 dc.b $80
SuperMusic_00C5:
 dc.b $C6
SuperMusic_00C6:
 dc.b $0C
SuperMusic_00C7:
 dc.b $C8
SuperMusic_00C8:
 dc.b $06
SuperMusic_00C9:
 dc.b $80
SuperMusic_00CA:
 dc.b $36
SuperMusic_00CB:
 smpsChangeTransposition $03
SuperMusic_00CD:
 smpsLoop $00,$02,SuperMusic_00B3
SuperMusic_00D2:
 smpsChangeTransposition $FA
SuperMusic_00D4:
 dc.b $C9
SuperMusic_00D5:
 dc.b $18
SuperMusic_00D6:
 dc.b $80
SuperMusic_00D7:
 dc.b $CD
SuperMusic_00D8:
 dc.b $80
SuperMusic_00D9:
 dc.b $D0
SuperMusic_00DA:
 dc.b $D0
SuperMusic_00DB:
 dc.b $D0
SuperMusic_00DC:
 dc.b $D0
SuperMusic_00DD:
 smpsJump SuperMusic_0091
SuperMusic_00E0:
 smpsFMvoice $00
SuperMusic_00E2:
 dc.b $C4
SuperMusic_00E3:
 dc.b $12
SuperMusic_00E4:
 dc.b $C5
SuperMusic_00E5:
 dc.b $C6
SuperMusic_00E6:
 dc.b $0C
SuperMusic_00E7:
 dc.b $C5
SuperMusic_00E8:
 dc.b $12
SuperMusic_00E9:
 dc.b $C6
SuperMusic_00EA:
 dc.b $C7
SuperMusic_00EB:
 dc.b $0C
SuperMusic_00EC:
 dc.b $C6
SuperMusic_00ED:
 dc.b $12
SuperMusic_00EE:
 dc.b $C7
SuperMusic_00EF:
 dc.b $C8
SuperMusic_00F0:
 dc.b $0C
SuperMusic_00F1:
 dc.b $C7
SuperMusic_00F2:
 dc.b $12
SuperMusic_00F3:
 dc.b $C8
SuperMusic_00F4:
 dc.b $C9
SuperMusic_00F5:
 dc.b $0C
SuperMusic_00F6:
 smpsFMvoice $03
SuperMusic_00F8:
 smpsCall SuperMusic_013E
SuperMusic_00FB:
 dc.b $C9
SuperMusic_00FC:
 dc.b $80
SuperMusic_00FD:
 dc.b $C9
SuperMusic_00FE:
 dc.b $80
SuperMusic_00FF:
 dc.b $C9
SuperMusic_0100:
 dc.b $80
SuperMusic_0101:
 dc.b $C9
SuperMusic_0102:
 dc.b $80
SuperMusic_0103:
 smpsCall SuperMusic_013E
SuperMusic_0106:
 dc.b $C6
SuperMusic_0107:
 dc.b $80
SuperMusic_0108:
 dc.b $C6
SuperMusic_0109:
 dc.b $80
SuperMusic_010A:
 dc.b $C6
SuperMusic_010B:
 dc.b $80
SuperMusic_010C:
 dc.b $C6
SuperMusic_010D:
 dc.b $80
SuperMusic_010E:
 smpsLoop $00,$02,SuperMusic_00F8
SuperMusic_0113:
 smpsFMvoice $00
SuperMusic_0115:
 dc.b $C4
SuperMusic_0116:
 dc.b $0C
SuperMusic_0117:
 dc.b $80
SuperMusic_0118:
 dc.b $C4
SuperMusic_0119:
 dc.b $80
SuperMusic_011A:
 dc.b $C2
SuperMusic_011B:
 dc.b $80
SuperMusic_011C:
 dc.b $C2
SuperMusic_011D:
 dc.b $80
SuperMusic_011E:
 dc.b $C4
SuperMusic_011F:
 dc.b $06
SuperMusic_0120:
 dc.b $80
SuperMusic_0121:
 dc.b $C4
SuperMusic_0122:
 dc.b $80
SuperMusic_0123:
 dc.b $C2
SuperMusic_0124:
 dc.b $0C
SuperMusic_0125:
 dc.b $C4
SuperMusic_0126:
 dc.b $06
SuperMusic_0127:
 dc.b $80
SuperMusic_0128:
 dc.b $36
SuperMusic_0129:
 smpsChangeTransposition $04
SuperMusic_012B:
 smpsLoop $00,$02,SuperMusic_0115
SuperMusic_0130:
 smpsChangeTransposition $F8
SuperMusic_0132:
 dc.b $C6
SuperMusic_0133:
 dc.b $18
SuperMusic_0134:
 dc.b $80
SuperMusic_0135:
 dc.b $C9
SuperMusic_0136:
 dc.b $80
SuperMusic_0137:
 dc.b $CD
SuperMusic_0138:
 dc.b $CD
SuperMusic_0139:
 dc.b $CD
SuperMusic_013A:
 dc.b $CD
SuperMusic_013B:
 smpsJump SuperMusic_00E2
SuperMusic_013E:
 dc.b $C8
SuperMusic_013F:
 dc.b $06
SuperMusic_0140:
 dc.b $80
SuperMusic_0141:
 dc.b $C8
SuperMusic_0142:
 dc.b $80
SuperMusic_0143:
 dc.b $C8
SuperMusic_0144:
 dc.b $80
SuperMusic_0145:
 dc.b $C8
SuperMusic_0146:
 dc.b $80
SuperMusic_0147:
 smpsReturn
SuperMusic_0148:
 smpsFMvoice $01
SuperMusic_014A:
 dc.b $A6
SuperMusic_014B:
 dc.b $12
SuperMusic_014C:
 dc.b $A7
SuperMusic_014D:
 dc.b $A8
SuperMusic_014E:
 dc.b $0C
SuperMusic_014F:
 dc.b $A7
SuperMusic_0150:
 dc.b $12
SuperMusic_0151:
 dc.b $A8
SuperMusic_0152:
 dc.b $A9
SuperMusic_0153:
 dc.b $0C
SuperMusic_0154:
 dc.b $A8
SuperMusic_0155:
 dc.b $12
SuperMusic_0156:
 dc.b $A9
SuperMusic_0157:
 dc.b $AA
SuperMusic_0158:
 dc.b $0C
SuperMusic_0159:
 dc.b $A9
SuperMusic_015A:
 dc.b $12
SuperMusic_015B:
 dc.b $AA
SuperMusic_015C:
 dc.b $AB
SuperMusic_015D:
 dc.b $0C
SuperMusic_015E:
 smpsFMvoice $04
SuperMusic_0160:
 smpsCall SuperMusic_0195
SuperMusic_0163:
 dc.b $80
SuperMusic_0164:
 dc.b $06
SuperMusic_0165:
 dc.b $A9
SuperMusic_0166:
 dc.b $0C
SuperMusic_0167:
 smpsCall SuperMusic_0195
SuperMusic_016A:
 dc.b $AA
SuperMusic_016B:
 dc.b $06
SuperMusic_016C:
 dc.b $A9
SuperMusic_016D:
 dc.b $0C
SuperMusic_016E:
 smpsLoop $00,$02,SuperMusic_0160
SuperMusic_0173:
 smpsFMvoice $01
SuperMusic_0175:
 dc.b $80
SuperMusic_0176:
 dc.b $60
SuperMusic_0177:
 dc.b $80
SuperMusic_0178:
 dc.b $3C
SuperMusic_0179:
 dc.b $AF
SuperMusic_017A:
 dc.b $06
SuperMusic_017B:
 dc.b $B0
SuperMusic_017C:
 dc.b $AC
SuperMusic_017D:
 dc.b $0C
SuperMusic_017E:
 dc.b $AB
SuperMusic_017F:
 smpsLoop $00,$02,SuperMusic_0175
SuperMusic_0184:
 dc.b $B6
SuperMusic_0185:
 dc.b $18
SuperMusic_0186:
 dc.b $AA
SuperMusic_0187:
 dc.b $B6
SuperMusic_0188:
 dc.b $AA
SuperMusic_0189:
 dc.b $B6
SuperMusic_018A:
 dc.b $0C
SuperMusic_018B:
 dc.b $AA
SuperMusic_018C:
 dc.b $B6
SuperMusic_018D:
 dc.b $AA
SuperMusic_018E:
 dc.b $B6
SuperMusic_018F:
 dc.b $AA
SuperMusic_0190:
 dc.b $B6
SuperMusic_0191:
 dc.b $AA
SuperMusic_0192:
 smpsJump SuperMusic_014A
SuperMusic_0195:
 dc.b $AC
SuperMusic_0196:
 dc.b $06
SuperMusic_0197:
 dc.b $80
SuperMusic_0198:
 dc.b $AC
SuperMusic_0199:
 dc.b $0C
SuperMusic_019A:
 dc.b $A7
SuperMusic_019B:
 dc.b $06
SuperMusic_019C:
 dc.b $80
SuperMusic_019D:
 dc.b $A7
SuperMusic_019E:
 dc.b $0C
SuperMusic_019F:
 dc.b $AA
SuperMusic_01A0:
 dc.b $06
SuperMusic_01A1:
 dc.b $80
SuperMusic_01A2:
 dc.b $AA
SuperMusic_01A3:
 dc.b $0C
SuperMusic_01A4:
 dc.b $A9
SuperMusic_01A5:
 dc.b $06
SuperMusic_01A6:
 smpsReturn
SuperMusic_01A7:
 smpsFMvoice $03
SuperMusic_01A9:
 smpsPan $40, $00
SuperMusic_01AB:
 dc.b $80
SuperMusic_01AC:
 dc.b $60
SuperMusic_01AD:
 dc.b $80
SuperMusic_01AE:
 smpsCall SuperMusic_01FF
SuperMusic_01B1:
 dc.b $CD
SuperMusic_01B2:
 dc.b $80
SuperMusic_01B3:
 dc.b $CD
SuperMusic_01B4:
 dc.b $80
SuperMusic_01B5:
 dc.b $CD
SuperMusic_01B6:
 dc.b $80
SuperMusic_01B7:
 dc.b $CD
SuperMusic_01B8:
 dc.b $80
SuperMusic_01B9:
 smpsCall SuperMusic_01FF
SuperMusic_01BC:
 dc.b $C9
SuperMusic_01BD:
 dc.b $80
SuperMusic_01BE:
 dc.b $C9
SuperMusic_01BF:
 dc.b $80
SuperMusic_01C0:
 dc.b $C9
SuperMusic_01C1:
 dc.b $80
SuperMusic_01C2:
 dc.b $C9
SuperMusic_01C3:
 dc.b $80
SuperMusic_01C4:
 smpsLoop $00,$02,SuperMusic_01AE
SuperMusic_01C9:
 smpsFMvoice $02
SuperMusic_01CB:
 smpsDetune $03
SuperMusic_01CD:
 smpsPan $80, $00
SuperMusic_01CF:
 smpsCall SuperMusic_0079
SuperMusic_01D2:
 dc.b $80
SuperMusic_01D3:
 dc.b $06
SuperMusic_01D4:
 dc.b $CE
SuperMusic_01D5:
 dc.b $80
SuperMusic_01D6:
 dc.b $CD
SuperMusic_01D7:
 dc.b $80
SuperMusic_01D8:
 dc.b $CE
SuperMusic_01D9:
 dc.b $D0
SuperMusic_01DA:
 dc.b $12
SuperMusic_01DB:
 smpsCall SuperMusic_0079
SuperMusic_01DE:
 dc.b $80
SuperMusic_01DF:
 dc.b $06
SuperMusic_01E0:
 dc.b $CE
SuperMusic_01E1:
 dc.b $0C
SuperMusic_01E2:
 smpsFMvoice $03
SuperMusic_01E4:
 smpsDetune $00
SuperMusic_01E6:
 smpsPan $C0, $00
SuperMusic_01E8:
 dc.b $B2
SuperMusic_01E9:
 dc.b $06
SuperMusic_01EA:
 dc.b $B3
SuperMusic_01EB:
 dc.b $B0
SuperMusic_01EC:
 dc.b $0C
SuperMusic_01ED:
 dc.b $AC
SuperMusic_01EE:
 smpsLoop $00,$02,SuperMusic_01C9
SuperMusic_01F3:
 smpsFMvoice $02
SuperMusic_01F5:
 smpsDetune $02
SuperMusic_01F7:
 smpsCall SuperMusic_0082
SuperMusic_01FA:
 smpsDetune $00
SuperMusic_01FC:
 smpsJump SuperMusic_01A7
SuperMusic_01FF:
 dc.b $CB
SuperMusic_0200:
 dc.b $06
SuperMusic_0201:
 dc.b $80
SuperMusic_0202:
 dc.b $CB
SuperMusic_0203:
 dc.b $80
SuperMusic_0204:
 dc.b $CB
SuperMusic_0205:
 dc.b $80
SuperMusic_0206:
 dc.b $CB
SuperMusic_0207:
 dc.b $80
SuperMusic_0208:
 smpsReturn
SuperMusic_0209:
 dc.b $80
SuperMusic_020A:
 dc.b $60
SuperMusic_020B:
 smpsLoop $00,$0A,SuperMusic_0209
SuperMusic_0210:
 dc.b $80
SuperMusic_0211:
 dc.b $18
SuperMusic_0212:
 smpsCall SuperMusic_023F
SuperMusic_0215:
 dc.b $CB
SuperMusic_0216:
 dc.b $80
SuperMusic_0217:
 dc.b $15
SuperMusic_0218:
 dc.b $D5
SuperMusic_0219:
 dc.b $03
SuperMusic_021A:
 dc.b $D4
SuperMusic_021B:
 dc.b $D3
SuperMusic_021C:
 dc.b $D2
SuperMusic_021D:
 dc.b $D1
SuperMusic_021E:
 dc.b $D0
SuperMusic_021F:
 dc.b $CF
SuperMusic_0220:
 dc.b $CE
SuperMusic_0221:
 smpsCall SuperMusic_023F
SuperMusic_0224:
 dc.b $CA
SuperMusic_0225:
 dc.b $D5
SuperMusic_0226:
 dc.b $D4
SuperMusic_0227:
 dc.b $D2
SuperMusic_0228:
 dc.b $D1
SuperMusic_0229:
 dc.b $D0
SuperMusic_022A:
 dc.b $CF
SuperMusic_022B:
 dc.b $CE
SuperMusic_022C:
 dc.b $D9
SuperMusic_022D:
 dc.b $D8
SuperMusic_022E:
 dc.b $D7
SuperMusic_022F:
 dc.b $D6
SuperMusic_0230:
 dc.b $D5
SuperMusic_0231:
 dc.b $D4
SuperMusic_0232:
 dc.b $D3
SuperMusic_0233:
 dc.b $D2
SuperMusic_0234:
 dc.b $D0
SuperMusic_0235:
 dc.b $CF
SuperMusic_0236:
 dc.b $CE
SuperMusic_0237:
 dc.b $CD
SuperMusic_0238:
 dc.b $CC
SuperMusic_0239:
 dc.b $CB
SuperMusic_023A:
 dc.b $CA
SuperMusic_023B:
 dc.b $C8
SuperMusic_023C:
 smpsJump SuperMusic_0209
SuperMusic_023F:
 dc.b $D2
SuperMusic_0240:
 dc.b $03
SuperMusic_0241:
 dc.b $D1
SuperMusic_0242:
 dc.b $D0
SuperMusic_0243:
 dc.b $CF
SuperMusic_0244:
 dc.b $CE
SuperMusic_0245:
 dc.b $CD
SuperMusic_0246:
 dc.b $CC
SuperMusic_0247:
 dc.b $CB
SuperMusic_0248:
 smpsReturn
SuperMusic_0249:
 smpsStop
SuperMusic_024A:
 smpsStop
SuperMusic_024B:
 dc.b dS2Kick
SuperMusic_024C:
 dc.b $0C
SuperMusic_024D:
 dc.b dS2Snare
SuperMusic_024E:
 dc.b $06
SuperMusic_024F:
 dc.b dS2Kick
SuperMusic_0250:
 dc.b $12
SuperMusic_0251:
 dc.b dS2Snare
SuperMusic_0252:
 dc.b $0C
SuperMusic_0253:
 smpsLoop $00,$03,SuperMusic_024B
SuperMusic_0258:
 dc.b dS2Kick
SuperMusic_0259:
 dc.b $0C
SuperMusic_025A:
 dc.b dS2Snare
SuperMusic_025B:
 dc.b $06
SuperMusic_025C:
 dc.b dS2Kick
SuperMusic_025D:
 dc.b $0C
SuperMusic_025E:
 dc.b dS2Snare
SuperMusic_025F:
 dc.b $06
SuperMusic_0260:
 dc.b $0C
SuperMusic_0261:
 dc.b dS2Kick
SuperMusic_0262:
 dc.b $0C
SuperMusic_0263:
 dc.b dS2Snare
SuperMusic_0264:
 smpsLoop $00,$07,SuperMusic_0261
SuperMusic_0269:
 dc.b dS2Kick
SuperMusic_026A:
 dc.b $06
SuperMusic_026B:
 dc.b dS2Snare
SuperMusic_026C:
 dc.b dS2Snare
SuperMusic_026D:
 dc.b $0C
SuperMusic_026E:
 smpsLoop $01,$05,SuperMusic_0261
SuperMusic_0273:
 smpsJump SuperMusic_024B
SuperMusic_Voices:
 dc.b $3A,$02,$07,$01,$01,$8E,$8E,$8D,$53,$0E,$0E,$0E,$03,$00,$00,$00,$00,$1F,$FF,$1F,$0F,$19,$4E,$15,$80
 dc.b $08,$0A,$70,$30,$00,$1F,$1F,$5F,$5F,$12,$0E,$0A,$0A,$00,$04,$04,$03,$2F,$2F,$2F,$2F,$22,$2E,$13,$80
 dc.b $3A,$01,$07,$01,$01,$8E,$8E,$8D,$53,$0E,$0E,$0E,$03,$00,$00,$00,$00,$1F,$FF,$1F,$0F,$17,$28,$27,$80
 dc.b $2C,$71,$72,$33,$33,$1F,$1F,$1F,$1F,$00,$00,$00,$00,$00,$00,$00,$00,$0F,$0F,$0F,$0F,$1E,$80,$23,$82
 dc.b $3A,$61,$3C,$14,$31,$9C,$DB,$9C,$DA,$04,$09,$04,$03,$03,$01,$03,$00,$1F,$0F,$0F,$AF,$21,$47,$31,$80
