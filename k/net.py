# ================= gioco in compagnia (Internet, tramite lo script amici.lua per mGBA)
import sys as _s;_s.path.insert(0,'../net')
import sy
NF='SendBlock GetMultiplayerId SetCloseLinkCallback SetLinkStandbyCallback OpenLink HandleLinkConnection DoesLinkPlayerCountMatchSaved GetObjectEventScriptPointerByLocalIdAndMap DoesObjectCollideWithObjectAt DoCB1_Overworld TrySetLinkBattleTowerEnemyPartyLevel BtlController_EmitDrawTrainerPic GetFrontierTrainerName GetLinkPlayerCount PlayerBufferRunCommand LinkPartnerBufferRunCommand BuildNormalStartMenu StartMenuExitCallback BattleSetup_StartWildBattle CB2_PreInitMultiBattle InitLinkBattleVsScreen HandleEndTurn_BattleWon DrawMainBattleBackground LoadChosenBattleElement IsMultiBattle HandleEndTurn_BattleLost HandleEndTurn_FinishBattle GetFrontierTrainerFrontSpriteId GetFrontierOpponentClass BattleSetup_StartTrainerBattle HasEnoughMonsForDoubleBattle CreateRegionMapPlayerIcon FreeRegionMapIconResources MapGridSetMetatileIdAt SetCutGrassMetatile'.split()
FNS='''CB2_Overworld CB2_InitBattle CB2_InitBattleInternal CB2_ReturnToFieldContinueScriptPlayMapMusic BattleMainCB2 PlayerBufferRunCommand LinkOpponentBufferRunCommand LinkPartnerBufferRunCommand CB2_EndTrainerBattle SpriteCB_PlayerIconMapZoomed SpriteCB_PlayerIconMapFull'''.split()
CALL='''CB2_EndTrainerBattle:v: CreateNPCTrainerParty:c:void*,u16,u8 InTrainerHillChallenge:c: CurrentBattlePyramidLocation:c: AddMoney:v:void*,u32 GetTrainerMoneyToGive:i:u16 CreateTask:c:void*,u8 DestroyTask:v:u8 IsBattleTransitionDone:c: BattleTransition_StartOnField:v:u8 GetTrainerBattleTransition:c: ScriptContext_Stop:v: GetMonsStateToDoubles:c: GetSetPokedexFlag:c:u16,u8 SpeciesToNationalPokedexNum:h:u16 m4aSongNumStop:v:u16 ResetTasks:v: ResetSpriteData:v: FreeAllWindowBuffers:v: FreeBattleResources:v: FreeBattleSpritesData:v: FreeMonSpritesGfx:v: SetMainCallback2:v:u32 RemoveObjectEvent:v:void* SpawnSpecialObjectEventParameterized:i:u8,u8,u8,s16,s16,u8 ObjectEventTurn:v:void*,u8 ObjectEventClearHeldMovementIfFinished:c:void* ObjectEventSetGraphicsId:v:void*,u8 MoveObjectEventToMapCoords:v:void*,s16,s16 ObjectEventSetHeldMovement:c:void*,u8 ObjectEventIsMovementOverridden:c:void* GetPlayerRunMovementAction:c:u32 GetRideWaterCurrentMovementAction:c:u32 GetJump2MovementAction:c:u32 GetWalkNormalMovementAction:c:u32 GetFaceDirectionMovementAction:c:u32 ScriptContext_SetupScript:v:u32 LockPlayerFieldControls:v: ArePlayerFieldControlsLocked:c: SetPlayerAvatarTransitionFlags:v:u16 UpdatePlayerAvatarTransitionState:v: DoPlayerAvatarTransition:v: GetMonData:i:void*,u32,void* SetMonData:v:void*,u32,const+void* GetCurrentMapWildMonHeaderId:h: Random:h: SavePlayerParty:v: LoadPlayerParty:v: HealPlayerParty:v: ReducePlayerPartyToSelectedMons:v: ZeroEnemyPartyMons:v: SetMultiPartnerMenuParty:v:u8 CreateMon:v:void*,u16,u8,u8,u8,u32,u8,u32 PlayBattleBGM:v: CleanupOverworldWindowsAndTilemaps:v: GetSpeciesName:v:void*,u16 PatchObjectPalette:v:u16,u8 UpdateSpritePaletteWithWeather:v:u8 RemoveExtraStartMenuWindows:v: HideStartMenu:v: FlagGet:c:u16 DoSafariBattle:v: DoStandardWildBattle:v: DoNamingScreen:v:u8,void*,u16,u16,u32,u32 LoadSpriteSheet:h:const+void* LoadSpritePalette:c:const+void* CreateSprite:c:const+void*,s16,s16,u8 DestroySprite:v:void* FreeSpriteTilesByTag:v:u16 FreeSpritePaletteByTag:v:u16 MapGridGetMetatileIdAt:i:int,int'''.split()
VARS='gObjectEvents gPlayerAvatar gMain gLinkCallback gBlockReceivedStatus gBlockRecvBuffer gReceivedRemoteLinkPlayers gLinkStatus gPreBattleCallback1 gBattleStruct gBattleOutcome gSpecialVar_Result gSpecialVar_0x8004 gStringVar1 gPlayerPartyCount gPlayerParty gEnemyParty gLinkPlayers gTrainerBattleOpponent_A gTrainerBattleOpponent_B gSelectedOrderFromParty gBattleTypeFlags gWirelessCommType gLinkType gActiveBattler gSprites gPlttBufferUnfaded gPlttBufferFaded sCurrentSpecialObjectPaletteTag sNumStartMenuActions sStartMenuCursorPos sCurrentStartMenuActions gStringVar2 gMultiPartnerParty gBattleBufferA gPaletteFade gBattleControllerExecFlags gTasks gBattlescriptCurrInstr gCurrentActionFuncId gBattlerControllerFuncs gNoOfApproachingTrainers sNoOfPossibleTrainerRetScripts sShouldCheckTrainerBScript gWhichTrainerToFaceAfterBattle'.split()
fa={};MSTOP=0x82e1188
def fad(n):
    if n=='m4aSongNumStop':return MSTOP
    if n=='GetSetPokedexFlag':return 0x80c0428      # controllata a mano: la ricerca automatica e' incerta
    if n not in fa:
        a,d,s1,s2=sy.find({'GetMonData':'GetMonData3'}.get(n,n));assert s1-s2>=14 and (sy.start(a) or sy.h(a)>>11==9 or sy.h(a)>>8 in(0,1,6)),(n,hex(a),s1,s2,hex(sy.h(a)));fa[n]=a
    return fa[n]
def tramp(a):
    """copia l'inizio della funzione (con le costanti sistemate) e torna all'originale"""
    n=4 if a%4==0 else 5;il=[];q=bytes(E.b(a,2*n));i=0
    al(4)
    s='';x=a
    for k in range(n):
        h=E.u16(a+2*k);p=a+2*k
        if h>>11==9:s+='ldr r%d,=%#x\n'%(h>>8&7,E.u32((p+4&~3)+(h&255)*4))
        else:
            assert h>>12!=13 and h>>11 not in(0x1c,0x1e,0x1f) and h>>8 not in(0x44,0x47) ,(hex(a),k,hex(h));s+='.hword %#x\n'%h
    s+='push {r0,r1}\nldr r0,=%#x\nstr r0,[sp,#4]\npop {r0,pc}\n.ltorg'%((a+2*n)|1)
    s=''.join(l+'\n' for l in s.split('\n'));open('tr.s','w').write('.syntax unified\n.thumb\n'+s);kb.al(4)
    subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-nostdlib','-Wl,-Ttext=%#x'%kb.cur,'-Wl,-e,0','tr.s','-o','tr.elf'],stderr=subprocess.DEVNULL);subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','tr.elf','tr.bin']);return add(open('tr.bin','rb').read())
hdr=''.join('#define %s %#xu\n'%(v,sy.RAM[v]) for v in VARS)+''.join('#define %s_a %#xu\n'%(f,fad(f)) for f in FNS)+'#define WILD %#xu\n#define SE_LOW 27\n#define CMD_STANDBY 53\n#define FINE_LOTTA 0x82db9e3u\n'%nw
CT={'v':'void','i':'int','c':'u8','h':'u16'}
for q in CALL:
    n,r,a=q.split(':');hdr+='#define %s ((%s(*)(%s))%#xu)\n'%(n,CT[r],(a or 'void').replace('+',' '),fad(n)|1)
sig=dict(SendBlock='int,(u32,const void*,u16)',GetMultiplayerId='u8,(void)',SetCloseLinkCallback='void,(void)',SetLinkStandbyCallback='void,(void)',OpenLink='void,(void)',HandleLinkConnection='u8,(void)',DoesLinkPlayerCountMatchSaved='u8,(void)',GetObjectEventScriptPointerByLocalIdAndMap='int,(u8,u8,u8)',DoesObjectCollideWithObjectAt='u8,(void*,s16,s16)',DoCB1_Overworld='void,(u16,u16)',TrySetLinkBattleTowerEnemyPartyLevel='void,(void)',BtlController_EmitDrawTrainerPic='void,(u8)',GetFrontierTrainerName='void,(u8*,u16)',PlayerBufferRunCommand='void,(void)',LinkPartnerBufferRunCommand='void,(void)',BuildNormalStartMenu='void,(void)',StartMenuExitCallback='int,(void)',CB2_PreInitMultiBattle='void,(void)',InitLinkBattleVsScreen='void,(u8)',HandleEndTurn_BattleWon='void,(void)',DrawMainBattleBackground='void,(void)',LoadChosenBattleElement='u8,(u8)',HandleEndTurn_BattleLost='void,(void)',HandleEndTurn_FinishBattle='void,(void)',GetFrontierTrainerFrontSpriteId='u8,(u16)',GetFrontierOpponentClass='u8,(u16)',BattleSetup_StartTrainerBattle='void,(void)',CreateRegionMapPlayerIcon='void,(u16,u16)',FreeRegionMapIconResources='void,(void)',MapGridSetMetatileIdAt='void,(int,int,u16)',SetCutGrassMetatile='void,(s16,s16)')
# tabelle: allenatori (quella allungata con Kanto), specie ed esperienza
_f=lambda b,k=0:[i for i in range(0,len(E.d)-len(b),4) if E.d[i:i+len(b)]==b][k]
_sp=bytes(E.d).find(bytes([45,49,49,45,65,65,12,3,45,64]))-28+0x8000000;_ex=bytes(E.d).find(W(0,1,8,27,64,125,216,343,512))+0x8000000
assert len(E.refs(_sp))>20 and E.refs(_ex) and E.u8(_sp+28*25+9)==82 and E.u32(_ex+400)==1000000,(hex(_sp),hex(_ex),len(E.refs(_sp)),E.refs(_ex))
hdr+='#define TRAINERS %#xu\n#define SPECIE %#xu\n#define EXPT %#xu\n#define MOLT 0x4a\n#define AZ_PROVA 11\n#define AZ_FINITA 12\n#define RIVPOS %#xu\n'%(NT,_sp,_ex,RIVPOS)
assert bytes(E.b(0x82db9e3,5))==b'\x57\x12\x40\x00\x3e',E.b(0x82db9e3,5).hex()
for n in NF:
    if n in('BuildNormalStartMenu','StartMenuExitCallback','GetLinkPlayerCount','BattleSetup_StartWildBattle','IsMultiBattle','HasEnoughMonsForDoubleBattle'):continue
    r,a=sig[n].split(',',1);hdr+='#define o_%s ((%s(*)%s)%#xu)\n'%(n,r,a,tramp(fad(n))|1)
# gli script stanno a indirizzi fissati prima: piccole celle con un salto (goto)
CEL={n:add(b'\x05'+bytes(4)+b'\x02',4) for n in('S_AMICO','S_RICH','S_VIA','S_STACCA','S_ONLINE','S_INTER')}
hdr+=''.join('#define %s %#xu\n'%t for t in CEL.items());open('net_sym.h','w').write(hdr)
al(16);bn=kb.cur;lg=subprocess.check_output(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-print-libgcc-file-name'],text=True).strip()
subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-O2','-fno-tree-loop-distribute-patterns','-fno-strict-aliasing','-ffreestanding','-fno-builtin','-nostdlib','-Wl,-Ttext=%#x'%bn,'-Wl,-e,n_nome','-Wl,--no-warn-rwx-segments','net.c','-o','net.elf',lg])
subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','-j','.rodata','net.elf','net.bin']);assert add(open('net.bin','rb').read())==bn
SN={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['arm-none-eabi-nm','net.elf'],text=True).splitlines() if len(l.split())==3}
for n in NF:
    a=fad(n);t=SN['h_'+n]|1
    b=(b'' if a%4==0 else b'\xc0\x46')+H(0x4b00,0x4718)+W(t);E.d[a&0x1ffffff:(a&0x1ffffff)+len(b)]=b
N_=lambda f:op(0x23,('w',SN[f]|1));R_=0x800d
def seq(v,s,var=R_):return [op(0x21,('h',var),('h',v)),op(6,('b',1),('w',s))]
def attendi(f,ok,ko):
    """ripete f finche' non risponde 1 (ok) o 2 (ko)"""
    a=add(bytes(64),1);il=raw([N_(f)]+seq(1,ok)+seq(2,ko)+[op(0x28,('h',1)),op(5,('w',a))]);b=b'\x05'+W(il);E.d[a&0x1ffffff:(a&0x1ffffff)+5]=b;return a
FI=[op(0x6b),op(2)]
def M_(t):return msg(P(t))
def fermo(t):return [op(0x0f,('b',0),('w',TV(P(t)))),op(0x67,('w',0)) if 0 else op(9,('b',4))]
# dopo la lotta
gio=raw([op(0x68),op(0xb7)]+FI)
presa=raw([N_('n_preda')]+M_('$1 è stremato! Ora prova a catturarlo!')+[op(5,('w',gio))])
vinto=raw(seq(3,presa,0x8004)+M_('Avete vinto! Che squadra!' if 0 else 'Hai vinto!')+FI)
perso=raw(M_('Hai perso... Ma è stata una bella lotta!')+FI);pari=raw(M_('È finita in parità!')+FI);fuga=raw(M_('La caccia è finita con una fuga.')+FI);inter=raw(M_('Il collegamento si è interrotto. La lotta è annullata.')+FI)
viab=raw([op(0x97,('b',1)),N_('n_via'),op(0x27),N_('n_fine')]+seq(1,vinto)+seq(2,perso)+seq(3,pari)+seq(5,fuga)+[op(5,('w',inter))])
solo_=raw([op(0xb7)]+FI)
via=raw([op(0x69),N_('n_tipo')]+seq(1,solo_)+[op(5,('w',viab))])
nop=raw(M_('La sfida è stata annullata.')+FI)
# Regigigas si sveglia solo con i tre Regi in squadra; finche' le loro porte sono chiuse la parete resta quella originale
O_=0x823932e;q_=b'\x69\x2b'+H(0x864)+b'\x06\x00'+W(O_)+b'\x2b'+H(0x39)+b'\x06\x01'+W(O_)+b'\x0f\x00'
i_=bytes(E.d).find(q_);assert i_>0 and bytes(E.d).find(q_,i_+1)<0;i_+=len(q_)-2;RGS=i_+0x8000000
sve=raw([op(0x0f,('b',0),('w',E.u32(RGS+2))),op(5,('w',RGS+6))])
regi_t='Dal muro proviene un respiro lento e profondo... Nella pietra sono incise tre sagome: una di roccia, una di ghiaccio e una di acciaio. Forse il colosso si sveglierà solo davanti a REGIROCK, REGICE e REGISTEEL, tutti e tre in squadra.'
manca=raw(M_(regi_t)+FI);torna=raw(M_(regi_t+' Un boato lontano! Chi era stato sconfitto è tornato nella sua grotta!')+FI)
no_=raw([op(0x2b,('h',0xe4)),op(6,('b',0),('w',O_))]+seq(2,torna)+[op(5,('w',manca))])
w_=raw([N_('n_regi')]+seq(1,sve)+[op(5,('w',no_))])
E.d[i_:i_+6]=b'\x05'+W(w_)+b'\x00'
# chi propone
pronto=raw([N_('n_prepara'),op(5,('w',via))])
rif2=raw(M_('Non tutti hanno accettato.')+FI)
inv=raw([op(0x67,('w',T('In attesa degli altri due...'))),op(0x66) if 0 else op(0x28,('h',1)),N_('n_invita'),op(5,('w',attendi('n_inviti',pronto,rif2)))])
seg=raw([N_('n_segui')]+M_('Ora segui $1! Premi B quando vuoi fermarti.')+FI)
guida=raw(M_('$1 ti segue!')+FI)
sis=raw([op(0x68)]+seq(4,seg,0x8004)+seq(5,guida,0x8004)+seq(6,inv,0x8004)+seq(7,inv,0x8004)+[op(5,('w',pronto))])
sino=raw(M_('$1 non può, adesso.')+FI)
capo=raw(M_('Sei il capogruppo! Chi accetta ti segue. Cerca i POKéMON nell\'erba alta: lotterete insieme.')+FI);pochi3=raw(M_('Per il 2 contro 1 servono almeno tre giocatori nella lobby.')+FI);due=raw(M_('Per questa lotta ti servono almeno due POKéMON!')+FI);pochi=raw(M_('Per il 2 contro 2 servono quattro giocatori collegati.')+FI)
chiedi=raw([N_('n_chiedi')]+seq(7,capo)+seq(4,pochi)+seq(5,pochi3)+seq(6,due)+[op(0x67,('w',T('Aspettiamo la risposta...\nPremi B per annullare.'))),op(0x28,('h',30)),op(5,('w',attendi('n_attesa',sis,sino)))])
lasc=raw([op(0x68)]+FI)
men=[op(0x6a),op(0x5a),N_('n_nome'),op(0x0f,('b',0),('w',TV('$1: ciao!\nChe cosa facciamo?'))),op(0x66),op(0x6f,('b',8 if 0 else 11),('b',0),('b',180),('b',0))]
for i in range(8):men+=seq(i,raw([op(0x68),op(0x16,('h',0x8004),('h',i)),op(5,('w',chiedi))]))
amico=raw(men+[op(5,('w',lasc))])
# chi riceve la proposta
dom_=['ti sfida 1 contro 1!\nAccetti?','ti sfida in una lotta in\ndoppio! Accetti?','vuole lottare in squadra con te\ncontro due allenatori! Accetti?','ti invita a cacciare insieme nell\'erba\nalta. Accetti?','vuole accodarsi a te.\nAccetti?','ti chiede di seguirlo o seguirla.\nAccetti?','vuole fare squadra con te in un\n2 contro 2! Accetti?','vuole fare squadra con te in un\n2 contro 1! Accetti?','ti sfida in un 2 contro 2!\nAccetti?','ti sfida in un 2 contro 1: tu da solo\ncontro due! Accetti?']
rno=raw(FI)
aspv=attendi('n_armato',via,nop)
seg2=raw([N_('n_segui')]+M_('Ora segui $1! Premi B quando vuoi fermarti.')+FI)
segc=raw([N_('n_segui'),op(0x67,('w',TV(P('Ora segui $1!')))),op(0x66),op(0x28,('h',50)),op(0x68)]+FI)   # caccia: si chiude da solo
rsi=raw(seq(3,segc,0x8004)+seq(4,guida,0x8004)+seq(5,seg2,0x8004)+[N_('n_zero'),op(5,('w',aspv))])
rr=raw([N_('n_rispondi')]+seq(2,rno)+seq(3,due)+[op(5,('w',rsi))])
rich=[op(0x69),N_('n_nomer')]
for i,t in enumerate(dom_):
    if t:rich+=seq(i,raw([op(0x2f,('h',21)),op(0x0f,('b',0),('w',TV('$1 '+t.replace('\n','|',0)) if 0 else TV(P('$1 '+t.replace('\n',' '))))),op(9,('b',5)),op(5,('w',rr))]))
rich=raw(rich+FI)
tor=raw([op(0x68),N_('n_casa')]+[op(2)])
dsi=raw(dom('Vuoi tornare dove eri prima di accodarti?',tor)+FI)
stac=raw([N_('n_stacca')]+seq(1,dsi)+FI)
stacca=raw([op(0x69)]+dom('Vuoi smettere di seguire?',stac)+FI)
# voce ONLINE
def attesa(t):return [op(0x67,('w',TV(t))),op(0x66)]
nohost=raw(M_('Per giocare online apri la versione per browser del gioco!')+FI)
e1=raw(M_('Non trovo nessuna lobby con questo codice.')+FI);e2=raw(M_('La lobby è piena: massimo quattro giocatori.')+FI);e3=raw(M_('Collegamento non riuscito. Controlla Internet e riprova.')+FI)
err=raw([N_('n_errore')]+seq(1,e1)+seq(2,e2)+[op(5,('w',e3))])
creata=raw(M_('Lobby creata! Il codice è $1. Dillo ai tuoi amici! Lo ritrovi sempre nella voce ONLINE.')+FI)
entrata=raw(M_('Sei nella lobby $1! Cerca il tuo amico sulla mappa e parlagli.')+FI)
crea=raw([op(0x68),N_('n_crea')]+attesa('Creo la lobby...\nUn momento.')+[op(5,('w',attendi('n_stato',creata,err)))])
ent2=raw(attesa('Cerco la lobby...\nUn momento.')+[op(5,('w',attendi('n_stato',entrata,err)))])
corto=raw(M_('Il codice è formato da sei lettere.')+FI);via0=raw(FI)
entr=raw([op(0x68),op(0x97,('b',1)),N_('n_tasti'),op(0x27),N_('n_codice')]+seq(1,ent2)+seq(2,via0)+[op(5,('w',corto))])
lasciata=raw(M_('Hai lasciato la lobby.')+FI)
lascia=raw([op(0x68),N_('n_lascia'),op(5,('w',lasciata))])
dentro=raw(attesa('Lobby $1.\nGiocatori: $2 su 4.')+[op(0x6f,('b',14),('b',0),('b',182),('b',0))]+seq(1,lascia)+[op(5,('w',lasc))])
fuori=raw(attesa('Vuoi giocare online\ncon i tuoi amici?')+[op(0x6f,('b',13),('b',0),('b',181),('b',0))]+seq(0,crea)+seq(1,entr)+[op(5,('w',lasc))])
onl=raw([op(0x69),N_('n_online')]+seq(2,dentro)+seq(1,fuori)+[op(5,('w',nohost))])
MENU=add(E.b(0x850d284,13*8)+W(T('ONLINE'),fad('StartMenuExitCallback')|1),4);repoint(0x850d284,MENU,st=8)
NST=add(E.b(0x8588618,20)+W(add(b'\x00\x06'+E.b(E.u32(0x8588618+4)+2,6)+W(T('Codice della lobby?')),4)),4);repoint(0x8588618,NST)
_d=bytes(E.d[0x580000:0x5a0000]);_k=[0x8580000+i for i in range(0,len(_d)-20,4) for p in [struct.unpack_from('<5I',_d,i)] if p[0]==p[1]==p[4]!=p[2]==p[3] and all(0x80e2000<x<0x80e5000 for x in p)]
assert len(_k)==1,_k
repoint(_k[0],add(E.b(_k[0],20)+W(E.u32(_k[0])),4))
for n,a in(('S_AMICO',amico),('S_RICH',rich),('S_VIA',via),('S_STACCA',stacca),('S_ONLINE',onl),('S_INTER',inter)):pw(CEL[n]+1,a) if 0 else E.d.__setitem__(slice((CEL[n]&0x1ffffff)+1,(CEL[n]&0x1ffffff)+5),W(a))
print('compagnia: codice',hex(bn),len(open('net.bin','rb').read()),'memoria',subprocess.check_output(['arm-none-eabi-size','net.elf'],text=True).split('\n')[1])
