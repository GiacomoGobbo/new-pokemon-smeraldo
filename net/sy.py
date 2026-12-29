# trova le funzioni nella ROM italiana confrontando la disposizione delle funzioni vicine
import re,bisect,struct
import os;_u=os.environ.get('SMERALDO','.')+'/k/uni.gba';R=open(_u,'rb').read() if os.path.exists(_u) else b''
ORG=open(__import__('os').environ.get('SMERALDO','.')+'/rom/Pokemon - Versione Smeraldo (Italy).gba','rb').read()
L=[]
for l in open(__import__('os').environ.get('SMERALDO','.')+'/sym/pokeemerald.sym'):
    a,t,s,n=l.split(None,3);L.append((int(a,16),t,int(s,16),n.strip()))
FN=sorted([(a&~1,s,n) for a,t,s,n in L if 0x8000000<=a<0x81e0000 and s>=8]);AD=[x[0] for x in FN];BY={}
for a,s,n in FN:BY.setdefault(n,(a,s))
RAM={n:a for a,t,s,n in L if 0x2000000<=a<0x4000000}
h=lambda o:struct.unpack_from('<H',ORG,o-0x8000000)[0]
def start(a):
    v=h(a)
    return 2 if v>>8==0xb5 else 1 if v>>8==0xb4 else 0
def find(n,full=False):
    a,s=BY[n];i=bisect.bisect(AD,a)-1;W=FN[max(0,i-22):i+23];best=[]
    for d in range(-0x600,0x601,2):
        sc=sum(start(x+d) for x,_,_ in W if 0x8000000<x+d<0x81e0000)
        best.append((sc,d))
    # il delta cambia lungo la rom: pesa di piu' i vicini
    best.sort(reverse=True);return a+best[0][1],best[0][1],best[0][0],best[1][0]
if __name__=='__main__':
    for n,k in(('FlagGet',0x809d7a4),('FlagSet',0x809d754),('LoadPalette',0x80a194c),('PlaySE',0x82e10bc),('ScriptContext_SetupScript',0x8098f0c)):
        if n in BY:print(n,hex(k),[hex(v) if j<2 else v for j,v in enumerate(find(n))])
    for n in'''DoCB1_Overworld ProcessPlayerFieldInput PlayerStep ScriptContext_SetupScript ArePlayerFieldControlsLocked LockPlayerFieldControls GetObjectEventScriptPointerByLocalIdAndMap SpawnSpecialObjectEventParameterized SpawnSpecialObjectEvent RemoveObjectEvent GetObjectEventIdByLocalIdAndMap ObjectEventSetHeldMovement ObjectEventClearHeldMovementIfFinished ObjectEventIsMovementOverridden ObjectEventForceSetHeldMovement MoveObjectEventToMapCoords ObjectEventTurn ObjectEventSetGraphicsId SendBlock GetBlockReceivedStatus ResetBlockReceivedFlags ResetBlockReceivedFlag IsLinkTaskFinished GetLinkPlayerCount GetLinkPlayerCount_2 GetMultiplayerId IsLinkMaster BitmaskAllOtherLinkPlayers IsLinkConnectionEstablished SetCloseLinkCallback SetLinkStandbyCallback TryReceiveLinkBattleData Task_HandleSendLinkBuffersData CB2_InitBattle CB2_HandleStartBattle CB2_HandleStartMultiPartnerBattle HandleLinkConnection LinkMain2 CB2_ReturnToField CB2_ReturnToFieldContinueScriptPlayMapMusic CB2_ReturnToFieldContinueScript CleanupOverworldWindowsAndTilemaps BattleTransition_StartOnField SavePlayerParty LoadPlayerParty HealPlayerParty GetWalkNormalMovementAction CreateTask FillLinkPlayer InitLocalLinkPlayer CB2_InitEndLinkBattle CB2_InitAskRecordBattle EndLinkBattleInSteps StringCopy IsWirelessAdapterConnected SetMainCallback2 CreateTask_EnterCableClubSeat CB2_ReturnFromCableClubBattle Task_StartWirelessCableClubBattle AllocateMultiplayerBattle LinkRfu_CreateConnectionTask VBlankIntr CheckForObjectEventAtLocation GetFrontOfPlayer'''.split():
        if n in BY:r=find(n);print('%-42s US %x s%4x -> %x (%+x) %d/%d %04x'%(n,BY[n][0],BY[n][1],r[0],r[1],r[2],r[3],h(r[0])))
        else:print('??',n)
