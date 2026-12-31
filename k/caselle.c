/* Il gioco cambia alcune caselle della mappa coi numeri di Hoenn: a Kanto (gruppi da 34 in su) vanno usati quelli di Rosso Fuoco */
#define KANTO (SB1()[4]>=34)
/* schermo del PC acceso e spento: solo se li' c'e' davvero un PC */
void h_MapGridSetMetatileIdAt(int x,int y,u16 t){
 if(KANTO){int n=t&0x3ff,c,on=n==5||n==0x27f||n==0x27e;
  if((t&0xc00)&&(on||n==4||n==0x25a||n==0x259)){c=MapGridGetMetatileIdAt(x,y);
   if(c==0x62||c==0x63)t=(t&0xfc00)|(on?0x63:0x62);else if(c==0x28f||c==0x28a)t=(t&0xfc00)|(on?0x28a:0x28f);}}
 o_MapGridSetMetatileIdAt(x,y,t);}
/* erba tagliata: prima, dopo (tabella di Rosso Fuoco) */
static const u16 erba[]={0x00d,0x001,0x00a,0x013,0x00b,0x00e,0x00c,0x00f,0x352,0x33e,0x300,0x310,0x301,0x311,0x302,0x312,0x284,0x281};
void h_SetCutGrassMetatile(s16 x,s16 y){int i,c;
 if(!KANTO){o_SetCutGrassMetatile(x,y);return;}
 c=MapGridGetMetatileIdAt(x,y);for(i=0;i<18;i+=2)if(erba[i]==c)o_MapGridSetMetatileIdAt(x,y,erba[i+1]);}
