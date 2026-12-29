typedef unsigned char u8;typedef unsigned short u16;
extern u16*const v4;extern u16*const v5;
/* quanti Pokemon di Kanto e Johto mancano nel Pokedex (Mew e Celebi esclusi) */
void conta(u16*a,u16*b){const u8*o=*(u8**)0x3005d90+0x28;int i,n=0,p=0;
 for(i=1;i<=251;i++)if(i!=151&&i!=251&&!(o[(i-1)>>3]>>((i-1)&7)&1)){n++;if(!p)p=i;}
 *a=n;*b=p;}
