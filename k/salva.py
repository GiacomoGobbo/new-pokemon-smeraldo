# ================= salvataggio rapido: una sola domanda, testi brevi, meno attese
def _lit(a,old,s):
    assert E.u32(a)==old,(hex(a),hex(E.u32(a)));pw(a,T(s))
_lit(0x80a00f8,0x82c9708,'Vuoi salvare?');_lit(0x80a0258,0x82c9759,'SALVO...');_lit(0x80a02a0,0x82c977d,'Fatto!')
# stessa partita di prima: niente seconda domanda; con una partita diversa l'avviso resta
put(0x80a013e,E.b(0x80a013e,2).hex(),asm('''ldr r0,[pc,#0x20]; ldrb r0,[r0]; cmp r0,#0; beq #0x80a016c; ldr r0,[pc,#0x14]; ldrh r0,[r0]; cmp r0,#0; beq #0x80a016c; cmp r0,#2; beq #0x80a016c''',0x80a013e))
assert E.u8(0x80a0046)==0x3c;E.d[0xa0046]=6

# ordine giusto a velocita' doppia: oggetti, compiti, oggetti, compiti (mai oggetti due volte di fila)
if E.u32(0x8e40148)==0x80a9121:pw(0x8e40148,0x80069c1);pw(0x8e4014c,0x80a9121)
assert (E.u32(0x8e40148),E.u32(0x8e4014c))==(0x80069c1,0x80a9121)
# errore dello Smeraldo originale: se RUGGITO/TURBINE falliscono per il livello, l'ordine della squadra veniva scambiato lo stesso (poi il ricambio non si puo' scegliere)
if E.u16(0x8051334)==0xd022:E.d[0x51334:0x51336]=b'\x70\xd0'
assert E.u16(0x8051334)==0xd070
